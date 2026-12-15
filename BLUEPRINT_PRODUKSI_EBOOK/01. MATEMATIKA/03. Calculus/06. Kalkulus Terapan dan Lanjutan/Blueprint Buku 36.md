<h1>Pengantar Persamaan Diferensial Orde Tinggi</h1>

<p><strong>Catatan:</strong> Batas: persamaan diferensial biasa (PDB) linear orde tinggi dan penerapan dasarnya; pengantar orde satu menjadi milik Buku 35, sistem menjadi milik Buku 37, metode deret pangkat lanjut, transformasi Laplace penuh, serta persamaan diferensial parsial menjadi milik cabang Persamaan Diferensial.</p>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> Buku ini melanjutkan persamaan diferensial ke orde tinggi. Rangkaiannya meliputi struktur solusi dan pengurangan orde, persamaan karakteristik berakar real, berulang, dan kompleks, orde tiga ke atas, metode koefisien tak tentu untuk gaya polinomial, eksponen, dan trigonometri, metode hapus, bentuk Euler-Cauchy, getaran bebas dan teredam, osilasi terdorong serta resonansi, rangkaian seri RLC, kestabilan dan perilaku jangka panjang, aplikasi mekanis dan lentur balok orde empat, kesalahan umum, latihan terpadu, latihan aplikasi, peta keputusan, jembatan ke sistem PDB, serta studi kasus getaran teredam terdorong.</p>

<ul>
  <li>Bab 1: Pengantar PDB Orde Tinggi dan Teknik Pengurangan Orde (5 subbab)</li>
  <li>Bab 2: Persamaan Karakteristik: Akar Real dan Akar Berulang (5 subbab)</li>
  <li>Bab 3: Akar Kompleks Orde Dua: Solusi Berosilasi (5 subbab)</li>
  <li>Bab 4: Karakteristik Orde Tiga ke Atas dan Osilasi yang Dibangkitkannya (5 subbab)</li>
  <li>Bab 5: Metode Koefisien Tak Tentu: Gaya Polinomial (5 subbab)</li>
  <li>Bab 6: Metode Koefisien Tak Tentu: Gaya Eksponen dan Trigonometri (5 subbab)</li>
  <li>Bab 7: Metode Hapus dan Pengurangan Orde Lanjutan (5 subbab)</li>
  <li>Bab 8: PDB Linear Koefisien Variabel: Bentuk Euler-Cauchy (5 subbab)</li>
  <li>Bab 9: Getaran Bebas Tanpa Redaman: Model Pegas-Massa (5 subbab)</li>
  <li>Bab 10: Getaran Teredam: Akar Kompleks Berpenyusut (5 subbab)</li>
  <li>Bab 11: Osilasi Terdorong dan Resonansi (5 subbab)</li>
  <li>Bab 12: Rangkaian RLC dan Analoginya dengan Pegas-Massa (6 subbab)</li>
  <li>Bab 13: Kestabilan dan Perilaku Jangka Panjang Solusi (6 subbab)</li>
  <li>Bab 14: Aplikasi Teknik: Sistem Mekanis dan Struktural (6 subbab)</li>
  <li>Bab 15: Kesalahan Umum PDB Orde Tinggi (6 subbab)</li>
  <li>Bab 16: Latihan Terpadu Persamaan Karakteristik dan Solusi Khusus (6 subbab)</li>
  <li>Bab 17: Latihan Aplikasi Fisika dan Teknik (5 subbab)</li>
  <li>Bab 18: Tinjauan Terpadu PDB Orde Tinggi (6 subbab)</li>
  <li>Bab 19: Jembatan ke Sistem PDB: Fase dan Kestabilan Bersama (5 subbab)</li>
  <li>Bab 20: Studi Kasus: Menganalisis dan Menafsirkan Solusi Orde Tinggi (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Pengantar PDB Orde Tinggi dan Teknik Pengurangan Orde</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan diferensial biasa (PDB) linear orde dua dan orde tinggi. Persamaan tak linear orde tinggi hanya disinggung sebagai batas cakupan dan tidak diselesaikan secara analitik penuh.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan struktur solusi PDB linear orde tinggi, prinsip superposisi pada persamaan homogen, serta teknik pengurangan orde (reduction of order) ketika satu solusi tak nol telah diketahui.</p>

  <details>
  <summary><h3>A. Struktur solusi persamaan linear orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menjelaskan mengapa solusi umum PDB linear tak homogen orde dua berbentuk jumlah solusi homogen berparameter dua dan satu solusi khusus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku PDB linear orde dua $y'' + p(t)y' + q(t)y = g(t)$</li>
    <li>Dekomposisi solusi umum $y(t) = y_h(t) + y_p(t)$</li>
    <li>Peran dua konstanta sebarang $c_1, c_2$ pada integrasi orde dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PDB linear orde dua dalam bentuk standar ditulis $y'' + p(t)y' + q(t)y = g(t)$ dengan $p, q, g$ kontinu pada selang terbuka $I$. Jika $g(t) \equiv 0$, persamaan disebut homogen; jika $g(t) \not\equiv 0$, disebut tak homogen. Solusi umum adalah $y(t) = c_1 y_1(t) + c_2 y_2(t) + y_p(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan persamaan dalam bentuk standar $y'' + p(t)y' + q(t)y = g(t)$ dengan membagi koefisien $y''$.<br>2. Selesaikan persamaan homogen terkait $y'' + p(t)y' + q(t)y = 0$ untuk memperoleh $y_h = c_1 y_1 + c_2 y_2$ dengan $W(y_1, y_2) \neq 0$.<br>3. Cari satu fungsi $y_p(t)$ yang memenuhi persamaan tak homogen.<br>4. Gabungkan menjadi $y(t) = y_h(t) + y_p(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + y = 3$, persamaan homogen $y'' + y = 0$ memiliki $y_h(t) = c_1 \cos t + c_2 \sin t$ dan satu solusi khusus konstan adalah $y_p(t) = 3$ (karena $0 + 3 = 3$), sehingga $y(t) = c_1 \cos t + c_2 \sin t + 3$.<br><strong>Latihan:</strong> Tuliskan bentuk solusi umum dari $y'' + 4y = 8$.<br><strong>Kunci:</strong> $y(t) = c_1 \cos(2t) + c_2 \sin(2t) + 2$ (karena $y_h = c_1 \cos 2t + c_2 \sin 2t$ dan $4(2) = 8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada PDB linear orde dua pada selang kontinuitas koefisien; metode penyelesaian eksplisit $y_h$ dan $y_p$ dibahas di Bab 2 hingga Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep PDB orde satu dari Buku 35 ke orde dua; menjadi fondasi bagi prinsip superposisi di Subbab 1B. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira solusi khusus $y_p$ memuat konstanta integrasi tambahan, atau menjumlahkan dua solusi khusus tanpa menyertakan $y_h$.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan homogen dan prinsip superposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip superposisi dan uji Wronskian untuk memastikan dua solusi homogen membentuk himpunan fundamental.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator diferensial linear $L[y] = y'' + p(t)y' + q(t)y$</li>
    <li>Prinsip superposisi $L[c_1 y_1 + c_2 y_2] = c_1 L[y_1] + c_2 L[y_2] = 0$</li>
    <li>Determinan Wronskian $W(y_1, y_2)(t) = y_1 y_2' - y_1' y_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y_1$ dan $y_2$ adalah solusi $L[y] = 0$ pada selang $I$, maka kombinasi linear $y = c_1 y_1 + c_2 y_2$ juga merupakan solusi untuk setiap konstanta $c_1, c_2 \in \mathbb{R}$. Keduanya bebas linear jika dan hanya jika Wronskian $W(y_1, y_2)(t_0) \neq 0$ di suatu $t_0 \in I$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan $y_1$ dan $y_2$ ke $L[y] = 0$ untuk memverifikasi keduanya solusi.<br>2. Hitung $W(y_1, y_2)(t) = y_1(t)y_2'(t) - y_1'(t)y_2(t)$.<br>3. Jika $W \neq 0$, maka $\{y_1, y_2\}$ adalah himpunan fundamental dan $y_h = c_1 y_1 + c_2 y_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' - y = 0$, ambil $y_1 = e^t$ dan $y_2 = e^{-t}$. Wronskiannya $W = e^t(-e^{-t}) - e^t(e^{-t}) = -2 \neq 0$, sehingga keduanya bebas linear dan $y_h = c_1 e^t + c_2 e^{-t}$.<br><strong>Latihan:</strong> Hitung Wronskian dari $y_1 = e^{2t}$ dan $y_2 = e^{-3t}$ pada $t = 0$.<br><strong>Kunci:</strong> $W(0) = 1(-3) - 2(1) = -5 \neq 0$, sehingga bebas linear.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip superposisi homogen hanya berlaku untuk persamaan linear dengan ruas kanan nol; tidak berlaku untuk persamaan tak linear seperti $y'' + y^2 = 0$.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan struktur solusi dari Subbab 1A dan menjadi dasar penentuan solusi kedua di Subbab 1C. Sumber: Trench, <em>Elementary Differential Equations</em>, §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan superposisi homogen pada persamaan tak homogen $L[y] = g(t)$, padahal $L[y_1 + y_2] = 2g(t) \neq g(t)$.</p>

  </details>

  <details>
  <summary><h3>C. Pengurangan orde dengan satu solusi diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi kedua $y_2(t) = u(t)y_1(t)$ pada PDB linear orde dua ketika satu solusi tak nol $y_1(t)$ diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y_2(t) = u(t)y_1(t)$</li>
    <li>Eliminasi suku $u(t)$ karena $L[y_1] = 0$</li>
    <li>Reduksi menjadi PDB linear orde satu dalam $w = u'$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan $y'' + p(t)y' + q(t)y = 0$ dan satu solusi $y_1(t) \neq 0$ pada $I$. Dengan memisalkan $y_2(t) = u(t)y_1(t)$, koefisien $u(t)$ lenyap sehingga tersisa persamaan orde satu untuk $w(t) = u'(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan $y = u(t)y_1(t)$, hitung $y' = u'y_1 + uy_1'$ dan $y'' = u''y_1 + 2u'y_1' + uy_1''$.<br>2. Substitusikan ke $y'' + p y' + q y = 0$; suku $u(y_1'' + py_1' + qy_1)$ bernilai nol.<br>3. Tetapkan $w = u'$, selesaikan $y_1 w' + (2y_1' + p y_1)w = 0$ sebagai PDB terpisah.<br>4. Integralkan $u(t) = \int w(t)\,dt$ (pilih konstanta integrasi $1$ dan $0$) untuk memperoleh $y_2 = u y_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $t^2 y'' - 3t y' + 4y = 0$ ($t > 0$) dengan $y_1 = t^2$, substitusi $y = u t^2$ memberi $t^2(t^2 u'' + 4t u' + 2u) - 3t(t^2 u' + 2tu) + 4t^2 u = 0 \Rightarrow t^4 u'' + t^3 u' = 0 \Rightarrow \frac{w'}{w} = -\frac{1}{t} \Rightarrow w = \frac{1}{t} \Rightarrow u = \ln t$, jadi $y_2 = t^2 \ln t$.<br><strong>Latihan:</strong> Gunakan $y = u e^t$ untuk mencari solusi kedua dari $y'' - 2y' + y = 0$ dengan $y_1 = e^t$.<br><strong>Kunci:</strong> Substitusi menghasilkan $e^t u'' = 0 \Rightarrow u'' = 0 \Rightarrow u(t) = t$, sehingga $y_2(t) = t e^t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada selang tempat $y_1(t) \neq 0$ dan koefisien persamaan dalam bentuk standar kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik PDB orde satu dari Buku 35; diringkas menjadi rumus integral langsung pada Subbab 1D. Sumber: Paul's Online Math Notes, <em>Reduction of Order</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi koefisien $y''$ terlebih dahulu sebelum mengidentifikasi $p(t)$, atau memasukkan konstanta sebarang yang menghasilkan kelipatan $y_1$.</p>

  </details>

  <details>
  <summary><h3>D. Rumus solusi kedua secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus integral Abel/pengurangan orde secara langsung dan memverifikasi hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus integral $y_2(t) = y_1(t)\int \frac{e^{-\int p(t)\,dt}}{[y_1(t)]^2}\,dt$</li>
    <li>Keterkaitan dengan rumus Abel $W(t) = C e^{-\int p(t)\,dt}$</li>
    <li>Verifikasi Wronskian tak nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $y_1 w' + (2y_1' + py_1)w = 0$, pemisahan variabel memberikan $w(t) = \frac{e^{-\int p(t)\,dt}}{y_1(t)^2}$, sehingga $y_2(t)$ dapat dihitung langsung tanpa mengulang substitusi turunan kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah persamaan ke bentuk standar $y'' + p(t)y' + q(t)y = 0$.<br>2. Hitung faktor eksponensial $E(t) = \exp\left(-\int p(t)\,dt\right)$.<br>3. Hitung $y_2(t) = y_1(t)\int \frac{E(t)}{[y_1(t)]^2}\,dt$ dengan mengambil konstanta integrasi nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 4y' + 4y = 0$ dengan $y_1 = e^{-2t}$, diperoleh $p(t) = 4$, $E(t) = e^{-4t}$, sehingga $y_2 = e^{-2t}\int \frac{e^{-4t}}{e^{-4t}}\,dt = t e^{-2t}$.<br><strong>Latihan:</strong> Dengan $p(t) = \frac{1}{t}$ dan $y_1(t) = t$ pada $t > 0$, hitung $y_2(t)$ menggunakan rumus integral ringkas.<br><strong>Kunci:</strong> $E(t) = e^{-\ln t} = \frac{1}{t}$, sehingga $y_2(t) = t \int \frac{1/t}{t^2}\,dt = t\left(-\frac{1}{2t^2}\right) = -\frac{1}{2t}$ (atau $y_2 = t^{-1}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini khusus untuk PDB linear homogen orde dua; persamaan orde tiga ke atas memerlukan matriks Wronskian dan dibahas terpisah di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Ringkasan langsung dari derivasi Subbab 1C; dipakai untuk memahami kasus akar berulang di Bab 2. Sumber: Trench, <em>Elementary Differential Equations</em>, §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koefisien asli di depan $y'$ sebagai $p(t)$ tanpa membagi koefisien di depan $y''$, serta salah tanda minus pada $-\int p(t)\,dt$.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun solusi umum orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi umum lengkap dan menentukan konstanta $c_1, c_2$ dari masalah nilai awal (MNA) orde dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan $y(t) = c_1 y_1(t) + c_2 y_2(t) + y_p(t)$</li>
    <li>Sistem dua persamaan linear untuk $c_1, c_2$ dari $y(t_0)$ dan $y'(t_0)$</li>
    <li>Pemeriksaan akhir terhadap PDB dan syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal orde dua terdiri atas PDB linear orde dua beserta dua syarat pada titik yang sama $t_0$: $y(t_0) = y_0$ dan $y'(t_0) = v_0$. Keberadaan dan ketunggalan solusi dijamin bila $p, q, g$ kontinu di sekitar $t_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk $y(t) = c_1 y_1(t) + c_2 y_2(t) + y_p(t)$ dan turunkan untuk memperoleh $y'(t)$.<br>2. Substitusikan $t = t_0$ ke $y(t_0) = y_0$ dan $y'(t_0) = v_0$.<br>3. Selesaikan sistem linear $2\times 2$ untuk $c_1, c_2$ (determinannya adalah $W(y_1, y_2)(t_0) \neq 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diberikan $y(t) = c_1 e^t + c_2 e^{-t} + 2$ dengan $y(0) = 4, y'(0) = 0$. Diperoleh $c_1 + c_2 + 2 = 4 \Rightarrow c_1 + c_2 = 2$ dan $c_1 - c_2 = 0$, sehingga $c_1 = c_2 = 1$ dan $y(t) = e^t + e^{-t} + 2$.<br><strong>Latihan:</strong> Tentukan $c_1, c_2$ untuk $y(t) = c_1 \cos t + c_2 \sin t + 1$ jika $y(0) = 3$ dan $y'(0) = -2$.<br><strong>Kunci:</strong> $c_1 + 1 = 3 \Rightarrow c_1 = 2$ dan $c_2 = -2$, sehingga $y(t) = 2\cos t - 2\sin t + 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat batas di dua titik berbeda ($y(a)$ dan $y(b)$) bukan masalah nilai awal dan dapat tidak memiliki solusi tunggal; fokus di sini adalah MNA pada satu titik $t_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fondasi Bab 1 dan mengantar ke metode koefisien konstan di Bab 2. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal $y(t_0), y'(t_0)$ hanya pada $y_h(t)$ sebelum menambahkan $y_p(t)$, yang menghasilkan nilai $c_1, c_2$ keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan Karakteristik: Akar Real dan Akar Berulang</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada PDB linear homogen orde dua berkoefisien konstanta dengan diskriminan $\Delta \ge 0$. Kasus $\Delta < 0$ (akar kompleks) dibahas penuh pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan karakteristik untuk $ay'' + by' + cy = 0$ serta menganalisis solusi eksponensial untuk akar real berbeda dan akar real berulang.</p>

  <details>
  <summary><h3>A. Menurunkan persamaan karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan kuadrat karakteristik $ar^2 + br + c = 0$ dari ansatz $y(t) = e^{rt}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz eksponensial $y = e^{rt}$</li>
    <li>Faktorisasi $e^{rt}(ar^2 + br + c) = 0$</li>
    <li>Klasifikasi diskriminan $\Delta = b^2 - 4ac$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $ay'' + by' + cy = 0$ ($a \neq 0$, $a,b,c \in \mathbb{R}$), substitusi $y = e^{rt}$, $y' = r e^{rt}$, $y'' = r^2 e^{rt}$ menghasilkan $e^{rt}(ar^2 + br + c) = 0$. Karena $e^{rt} > 0$, haruslah $ar^2 + br + c = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan koefisien $a, b, c$ konstan dan ruas kanan nol.<br>2. Ganti $y'' \to r^2$, $y' \to r$, $y \to 1$ untuk memperoleh $ar^2 + br + c = 0$.<br>3. Hitung $\Delta = b^2 - 4ac$ untuk menentukan jenis akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $2y'' - 5y' + 2y = 0$, persamaan karakteristiknya $2r^2 - 5r + 2 = (2r-1)(r-2) = 0$, sehingga $r_1 = \frac{1}{2}$ dan $r_2 = 2$.<br><strong>Latihan:</strong> Tuliskan persamaan karakteristik dan diskriminan dari $3y'' + 6y' + 3y = 0$.<br><strong>Kunci:</strong> $3r^2 + 6r + 3 = 0$ (atau $r^2 + 2r + 1 = 0$) dengan $\Delta = 6^2 - 4(3)(3) = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini tidak berlaku jika koefisien bergantung pada $t$ (misalnya $t y'' + y = 0$).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur solusi Bab 1 dengan penyelesaian eksplisit Bab 2B–2C. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis koefisien $y$ sebagai $r$ (misalnya $y'' + 4y = 0$ ditulis $r^2 + 4r = 0$), padahal $y$ berkorespondensi dengan $r^0 = 1$.</p>

  </details>

  <details>
  <summary><h3>B. Akar real berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi umum $y(t) = c_1 e^{r_1 t} + c_2 e^{r_2 t}$ saat $\Delta > 0$ dan membuktikan kebebasan linearnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua akar real $r_1 \neq r_2$</li>
    <li>Solusi umum $y(t) = c_1 e^{r_1 t} + c_2 e^{r_2 t}$</li>
    <li>Verifikasi $W(e^{r_1 t}, e^{r_2 t}) = (r_2 - r_1)e^{(r_1+r_2)t} \neq 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\Delta = b^2 - 4ac > 0$, persamaan karakteristik memiliki dua akar real berbeda $r_1, r_2 = \frac{-b \pm \sqrt{\Delta}}{2a}$, menghasilkan dua solusi bebas linear $e^{r_1 t}$ dan $e^{r_2 t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan $ar^2 + br + c = 0$ dengan pemfaktoran atau rumus kuadrat.<br>2. Pastikan $r_1 \neq r_2$.<br>3. Tulis $y(t) = c_1 e^{r_1 t} + c_2 e^{r_2 t}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' - y' - 6y = 0$, $r^2 - r - 6 = (r-3)(r+2) = 0 \Rightarrow r_1 = 3, r_2 = -2$, sehingga $y(t) = c_1 e^{3t} + c_2 e^{-2t}$.<br><strong>Latihan:</strong> Tentukan solusi umum $y'' + 5y' + 6y = 0$.<br><strong>Kunci:</strong> $r^2 + 5r + 6 = (r+2)(r+3) = 0$, sehingga $y(t) = c_1 e^{-2t} + c_2 e^{-3t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup $\Delta > 0$; kasus $\Delta = 0$ ditangani di Subbab 2C dan $\Delta < 0$ di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan persamaan karakteristik Subbab 2A dan berlanjut ke akar berulang di Subbab 2C. Sumber: Paul's Online Math Notes, <em>Real Roots</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda akar saat memfaktorkan $(r - r_1)(r - r_2) = 0$, misalnya menulis $e^{2t}$ untuk faktor $(r + 2)$.</p>

  </details>

  <details>
  <summary><h3>C. Akar real berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan solusi $y(t) = (c_1 + c_2 t)e^{rt}$ ketika $\Delta = 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar kembar $r = -\frac{b}{2a}$</li>
    <li>Bukti via pengurangan orde bahwa $y_2 = t e^{rt}$</li>
    <li>Wronskian $W(e^{rt}, t e^{rt}) = e^{2rt} \neq 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $\Delta = 0$, akar tunggal $r = -\frac{b}{2a}$ hanya memberi satu solusi $y_1 = e^{rt}$. Rumus pengurangan orde (Subbab 1D) dengan $p(t) = \frac{b}{a} = -2r$ memberi $y_2 = e^{rt}\int \frac{e^{2rt}}{e^{2rt}}\,dt = t e^{rt}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi $\Delta = b^2 - 4ac = 0$ sehingga diperoleh akar ganda $r = -\frac{b}{2a}$.<br>2. Tetapkan $y_1 = e^{rt}$ dan $y_2 = t e^{rt}$.<br>3. Tulis $y(t) = (c_1 + c_2 t)e^{rt}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' - 6y' + 9y = 0$, $(r-3)^2 = 0 \Rightarrow r = 3$ (ganda), sehingga $y(t) = (c_1 + c_2 t)e^{3t}$.<br><strong>Latihan:</strong> Tentukan solusi umum $4y'' + 4y' + y = 0$.<br><strong>Kunci:</strong> $4r^2 + 4r + 1 = (2r+1)^2 = 0 \Rightarrow r = -\frac{1}{2}$, sehingga $y(t) = (c_1 + c_2 t)e^{-t/2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor pengali $t$ berlaku untuk akar berulang rangkap dua pada orde dua; multiplisitas $k \ge 3$ dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus pengurangan orde Subbab 1D pada kasus $\Delta = 0$. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Characteristic Equation</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $y(t) = c_1 e^{rt} + c_2 e^{rt} = (c_1 + c_2)e^{rt}$, yang hanya memiliki satu konstanta bebas dan bukan solusi umum.</p>

  </details>

  <details>
  <summary><h3>D. Membaca perilaku solusi dari tanda akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perilaku jangka panjang ($t \to \infty$) solusi homogen berakar real hanya dari tanda $r_1, r_2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluruhan menuju nol jika $r_1, r_2 < 0$</li>
    <li>Pertumbuhan tak terbatas jika ada $r_i > 0$</li>
    <li>Perilaku $t e^{rt} \to 0$ saat $r < 0$ (aturan L'Hôpital)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $r < 0$, $\lim_{t \to \infty} e^{rt} = 0$ dan $\lim_{t \to \infty} t e^{rt} = \lim_{t \to \infty} \frac{t}{e^{-rt}} = 0$. Jika salah satu akar positif dan koefisiennya tak nol, $|y(t)| \to \infty$. Jika $r_1 = 0, r_2 < 0$, maka $y(t) \to c_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tanda setiap akar real $r_1, r_2$.<br>2. Jika semua $r_i < 0$, simpulkan $y(t) \to 0$ saat $t \to \infty$.<br>3. Jika ada $r_i > 0$ dengan $c_i \neq 0$, simpulkan solusi tak terbatas ($|y| \to \infty$).<br>4. Jika $r_1 = 0$ dan $r_2 < 0$, simpulkan $y(t) \to c_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Solusi $y(t) = 3e^{-2t} - 5t e^{-2t}$ memiliki $r = -2 < 0$, sehingga $\lim_{t \to \infty} y(t) = 0$. Sebaliknya $y(t) = e^{-4t} + 0{,}1 e^{t}$ membesar tak terbatas karena suku $0{,}1 e^t$.<br><strong>Latihan:</strong> Tentukan $\lim_{t \to \infty} y(t)$ untuk $y'' + 3y' = 0$ dengan $y(0) = 5, y'(0) = -3$.<br><strong>Kunci:</strong> $r(r+3)=0 \Rightarrow y = c_1 + c_2 e^{-3t}$; dari syarat awal $c_2 = 1, c_1 = 4$, sehingga $\lim_{t\to\infty} y(t) = 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kestabilan penuh beserta sistem dan koefisien tak tetap dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil Subbab 2B–2C dan menjadi pengantar bagi Bab 13 (Kestabilan). Sumber: Trench, <em>Elementary Differential Equations</em>, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suku $t e^{-2t}$ tumbuh menuju $\infty$ karena ada faktor $t$, padahal peluruhan eksponensial $e^{-2t}$ mendominasi polinomial $t$.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan syarat awal pada akar real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah nilai awal lengkap untuk kasus akar real berbeda maupun berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensiasi $y(t)$ termasuk aturan hasil kali pada $t e^{rt}$</li>
    <li>Penyelesaian sistem $2\times 2$ untuk $c_1, c_2$</li>
    <li>Verifikasi ulang pada PDB dan kedua syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus akar berulang $y(t) = (c_1 + c_2 t)e^{rt}$, turunannya adalah $y'(t) = [c_2 + r(c_1 + c_2 t)]e^{rt}$. Pada $t = 0$, diperoleh sistem cepat $y(0) = c_1$ dan $y'(0) = r c_1 + c_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari akar karakteristik dan tulis $y_h(t)$.<br>2. Hitung $y_h'(t)$ dengan cermat.<br>3. Substitusikan $t = t_0$ untuk membentuk dua persamaan linear bagi $c_1, c_2$.<br>4. Selesaikan untuk $c_1, c_2$ dan uji kembali pada $y(t_0)$ serta $y'(t_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' - 4y' + 4y = 0$, $y(0) = 2$, $y'(0) = 1$. Akar ganda $r = 2 \Rightarrow y(t) = (c_1 + c_2 t)e^{2t}$, $y'(t) = (c_2 + 2c_1 + 2c_2 t)e^{2t}$. Maka $c_1 = 2$ dan $c_2 + 4 = 1 \Rightarrow c_2 = -3$, jadi $y(t) = (2 - 3t)e^{2t}$.<br><strong>Latihan:</strong> Selesaikan $y'' - y = 0$ dengan $y(0) = 4$ dan $y'(0) = 2$.<br><strong>Kunci:</strong> $r = \pm 1 \Rightarrow c_1 + c_2 = 4$ dan $c_1 - c_2 = 2$, diperoleh $c_1 = 3, c_2 = 1$, jadi $y(t) = 3e^t + e^{-t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup persamaan homogen; penerapan syarat awal pada persamaan tak homogen dibahas di Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan sintesis MNA akar real sebelum masuk ke akar kompleks di Bab 3. Sumber: Paul's Online Math Notes, <em>Repeated Roots</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menerapkan aturan hasil kali saat menurunkan $t e^{rt}$, atau menyamakan $y'(0) = c_2$ langsung padahal suku $r c_1$ ikut muncul.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Akar Kompleks Orde Dua: Solusi Berosilasi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini memfokuskan diri pada solusi real berbentuk osilasi dari persamaan karakteristik berdiskriminan negatif ($\Delta < 0$) pada orde dua.</p>

<p><strong>Catatan:</strong> Bab ini mengubah pasangan akar kompleks konjugat menjadi solusi real menggunakan rumus Euler, menganalisis frekuensi dan redaman, serta menyusun bentuk amplitudo-fase.</p>

  <details>
  <summary><h3>A. Akar kompleks dan bentuk eksponensial kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi real $y(t) = e^{\alpha t}(c_1 \cos \beta t + c_2 \sin \beta t)$ dari pasangan akar kompleks $r = \alpha \pm i\beta$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar konjugat $r = \alpha \pm i\beta$ dengan $\beta > 0$</li>
    <li>Rumus Euler $e^{i\beta t} = \cos \beta t + i \sin \beta t$</li>
    <li>Pengambilan bagian real dan imajiner sebagai solusi real</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\Delta = b^2 - 4ac < 0$, akar karakteristiknya $r_{1,2} = \alpha \pm i\beta$ dengan $\alpha = -\frac{b}{2a}$ dan $\beta = \frac{\sqrt{4ac - b^2}}{2a} > 0$. Dengan rumus Euler $e^{(\alpha + i\beta)t} = e^{\alpha t}(\cos \beta t + i\sin \beta t)$, kombinasi linear menghasilkan solusi real $y(t) = e^{\alpha t}(c_1 \cos \beta t + c_2 \sin \beta t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\alpha = -\frac{b}{2a}$ dan $\beta = \frac{\sqrt{4ac - b^2}}{2a}$.<br>2. Bentuk solusi real $y_1 = e^{\alpha t}\cos(\beta t)$ dan $y_2 = e^{\alpha t}\sin(\beta t)$.<br>3. Tulis solusi umum real $y(t) = e^{\alpha t}(c_1 \cos \beta t + c_2 \sin \beta t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 2y' + 5y = 0$, $r = \frac{-2 \pm \sqrt{4 - 20}}{2} = -1 \pm 2i$, sehingga $\alpha = -1, \beta = 2$ dan $y(t) = e^{-t}(c_1 \cos 2t + c_2 \sin 2t)$.<br><strong>Latihan:</strong> Tentukan solusi umum real dari $y'' - 4y' + 13y = 0$.<br><strong>Kunci:</strong> $r = 2 \pm 3i$, sehingga $y(t) = e^{2t}(c_1 \cos 3t + c_2 \sin 3t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada solusi bernilai real untuk koefisien real; analisis fungsi kompleks murni tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 untuk kasus $\Delta < 0$ dan menjadi dasar model getaran di Bab 9–10. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan satuan imajiner $i$ tetap tertulis di dalam solusi akhir real, atau memasukkan tanda minus pada $\beta$ ke dalam $\sin(-\beta t)$ secara keliru.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi dan laju peluruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran bagian real $\alpha$ (laju peluruhan/pertumbuhan) dan bagian imajiner $\beta$ (frekuensi sudut osilasi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor amplop $e^{\alpha t}$</li>
    <li>Frekuensi sudut $\beta$, periode $T = \frac{2\pi}{\beta}$, dan frekuensi $f = \frac{\beta}{2\pi}$</li>
    <li>Tiga rezim perilaku: $\alpha < 0$, $\alpha = 0$, $\alpha > 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y(t) = e^{\alpha t}(c_1 \cos \beta t + c_2 \sin \beta t)$, konstanta $\alpha$ mengendalikan amplop amplitudo ($\alpha < 0$ meluruh, $\alpha = 0$ konstan, $\alpha > 0$ membesar), sedangkan $\beta$ menentukan cepatnya osilasi dengan kuasi-periode $T = \frac{2\pi}{\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi $\alpha$ dan $\beta$ dari akar $\alpha \pm i\beta$.<br>2. Hitung periode osilasi $T = \frac{2\pi}{\beta}$.<br>3. Evaluasi faktor peluruhan per satu periode $e^{\alpha T}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $r = -0{,}5 \pm 4i$, kuasi-periode $T = \frac{2\pi}{4} = \frac{\pi}{2} \approx 1{,}571$ detik, dan dalam satu periode amplitudo menyusut dengan faktor $e^{-0{,}5(\pi/2)} = e^{-\pi/4} \approx 0{,}456$.<br><strong>Latihan:</strong> Tentukan periode dan jenis perilaku amplitudo dari $y'' + 6y' + 25y = 0$.<br><strong>Kunci:</strong> $r = -3 \pm 4i$, sehingga $\alpha = -3 < 0$ (meluruh eksponensial) dan kuasi-periode $T = \frac{2\pi}{4} = \frac{\pi}{2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membaca karakteristik peluruhan dan osilasi dari akar konstan; efek gaya luar periodik dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 3A dengan interpretasi fisis getaran teredam di Bab 10. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Damped Oscillators</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran $\alpha$ dan $\beta$, atau mengira $\alpha$ adalah frekuensi karena berada di suku eksponensial.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk amplitudo dan fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah $c_1 \cos(\beta t) + c_2 \sin(\beta t)$ menjadi bentuk amplitudo-fase tunggal $R \cos(\beta t - \delta)$ beserta kuadran fase $\delta$ yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo gabungan $R = \sqrt{c_1^2 + c_2^2}$</li>
    <li>Sudut fase $\delta$ dengan $\cos \delta = \frac{c_1}{R}$ dan $\sin \delta = \frac{c_2}{R}$</li>
    <li>Penentuan kuadran $\delta$ secara tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas trigonometri $\cos(\beta t - \delta) = \cos \delta \cos \beta t + \sin \delta \sin \beta t$ memungkinkan penulisan $c_1 \cos \beta t + c_2 \sin \beta t = R \cos(\beta t - \delta)$ dengan $R = \sqrt{c_1^2 + c_2^2} > 0$, $\cos \delta = \frac{c_1}{R}$, dan $\sin \delta = \frac{c_2}{R}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R = \sqrt{c_1^2 + c_2^2}$.<br>2. Tentukan kuadran titik $(c_1, c_2)$ (bukan sekadar $\arctan(c_2/c_1)$).<br>3. Hitung $\delta = \operatorname{atan2}(c_2, c_1) \in (-\pi, \pi]$ atau $[0, 2\pi)$.<br>4. Tulis $y(t) = R e^{\alpha t} \cos(\beta t - \delta)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ubah $y(t) = -\cos(2t) + \sqrt{3}\sin(2t)$ ke bentuk amplitudo-fase. Diperoleh $R = \sqrt{(-1)^2 + (\sqrt{3})^2} = 2$. Karena $c_1 = -1 < 0$ dan $c_2 = \sqrt{3} > 0$, $(c_1, c_2)$ di kuadran II, sehingga $\delta = \frac{2\pi}{3}$ dan $y(t) = 2\cos\left(2t - \frac{2\pi}{3}\right)$.<br><strong>Latihan:</strong> Ubah $y(t) = 3\cos(5t) - 4\sin(5t)$ ke bentuk $R\cos(5t - \delta)$.<br><strong>Kunci:</strong> $R = 5$, $(3, -4)$ di kuadran IV, $\delta = -\arctan(4/3) \approx -0{,}9273$ rad, jadi $y(t) = 5\cos(5t + 0{,}9273)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk kombinasi $\cos(\beta t)$ dan $\sin(\beta t)$ berfrekuensi sama $\beta$; kombinasi dua frekuensi berbeda tidak dapat disatukan menjadi satu kosinus.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penulisan solusi getaran bebas di Bab 9 dan tanggapan tetap di Bab 11. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Sinusoidal Functions & Amplitude-Phase</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\delta = \arctan(c_2/c_1)$ tanpa memeriksa tanda $c_1$, sehingga meleset $\pi$ radian saat $c_1 < 0$.</p>

  </details>

  <details>
  <summary><h3>D. Syarat awal pada solusi berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $c_1, c_2$ dari $y(t_0), y'(t_0)$ pada solusi berosilasi teredam maupun tak teredam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensiasi $e^{\alpha t}(c_1 \cos \beta t + c_2 \sin \beta t)$</li>
    <li>Rumus cepat di $t = 0$: $c_1 = y(0)$ dan $c_2 = \frac{y'(0) - \alpha c_1}{\beta}$</li>
    <li>Konversi opsional ke bentuk $R\cos(\beta t - \delta)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan pertama $y(t) = e^{\alpha t}(c_1 \cos \beta t + c_2 \sin \beta t)$ adalah $y'(t) = e^{\alpha t}[(\alpha c_1 + \beta c_2)\cos \beta t + (\alpha c_2 - \beta c_1)\sin \beta t]$. Evaluasi di $t = 0$ memberi $c_1 = y(0)$ dan $\alpha c_1 + \beta c_2 = y'(0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan $\alpha$ dan $\beta$, tulis $y(t)$.<br>2. Hitung $y'(t)$ dengan aturan hasil kali.<br>3. Substitusikan $y(t_0)$ dan $y'(t_0)$ untuk mencari $c_1, c_2$.<br>4. Verifikasi nilai $y(t_0)$ dan $y'(t_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' + 2y' + 10y = 0$, $y(0) = 2$, $y'(0) = 4$. Akar $r = -1 \pm 3i$ ($\alpha = -1, \beta = 3$). Diperoleh $c_1 = 2$ dan $-1(2) + 3c_2 = 4 \Rightarrow c_2 = 2$, sehingga $y(t) = e^{-t}(2\cos 3t + 2\sin 3t)$.<br><strong>Latihan:</strong> Selesaikan $y'' + 9y = 0$ dengan $y(0) = -1$ dan $y'(0) = 6$.<br><strong>Kunci:</strong> $\alpha = 0, \beta = 3 \Rightarrow c_1 = -1, c_2 = 6/3 = 2$, jadi $y(t) = -\cos(3t) + 2\sin(3t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk masalah nilai awal pada satu titik $t_0$; masalah syarat batas dua titik tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik Subbab 3A dan 3C pada masalah nilai awal. Sumber: Paul's Online Math Notes, <em>Complex Roots</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku $\alpha c_1$ saat menurunkan $e^{\alpha t}\cos(\beta t)$ di $t=0$, sehingga keliru menulis $c_2 = y'(0)/\beta$ padahal $\alpha \neq 0$.</p>

  </details>

  <details>
  <summary><h3>E. Membaca grafik solusi berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca amplitudo awal, periode/kuasi-periode, kurva amplop $\pm R e^{\alpha t}$, dan pergeseran fase langsung dari grafik atau rumus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva amplop atas $+R e^{\alpha t}$ dan bawah $-R e^{\alpha t}$</li>
    <li>Titik potong sumbu waktu berjarak $\frac{\pi}{\beta}$</li>
    <li>Puncak lokal dan pergeseran fase $\delta/\beta$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik $y(t) = R e^{\alpha t} \cos(\beta t - \delta)$ terapit di antara dua kurva amplop $\pm R e^{\alpha t}$ dan menyentuhnya saat $\cos(\beta t - \delta) = \pm 1$. Jarak antar dua nol berurutan selalu tepat $\frac{\pi}{\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R$ dan $\alpha$ untuk menggambar amplop $\pm R e^{\alpha t}$.<br>2. Tentukan jarak antar dua puncak atau nol berurutan ($T = \frac{2\pi}{\beta}$ dan $\frac{T}{2} = \frac{\pi}{\beta}$).<br>3. Cek nilai $y(0) = c_1$ dan kemiringan awal $y'(0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Grafik $y(t) = 4e^{-0{,}2t}\cos(2t)$ memiliki amplop $\pm 4e^{-0{,}2t}$, nilai awal $y(0)=4$, nol pertama di $t = \frac{\pi}{4} \approx 0{,}785$, dan kuasi-periode $T = \pi \approx 3{,}142$.<br><strong>Latihan:</strong> Tentukan dua nilai $t > 0$ terkecil tempat $y(t) = 3e^{-t}\sin(4t)$ memotong sumbu $t$.<br><strong>Kunci:</strong> $\sin(4t) = 0 \Rightarrow 4t = k\pi$, sehingga dua nilai positif terkecil adalah $t = \frac{\pi}{4}$ dan $t = \frac{\pi}{2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kualitatif di bidang fase $(y, y')$ merupakan materi Buku 37 dan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan pembacaan grafik sebagai bekal Bab 9 dan Bab 10. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik singgung grafik dengan amplop $\pm R e^{\alpha t}$ selalu sama persis dengan titik maksimum lokal $y'(t) = 0$ saat $\alpha \neq 0$; sebenarnya puncak lokal sedikit mendahului titik singgung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Karakteristik Orde Tiga ke Atas dan Osilasi yang Dibangkitkannya</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas PDB linear homogen berkoefisien konstanta untuk orde $n \ge 3$, dibatasi pada polinomial karakteristik yang dapat difaktorkan secara aljabar atau dengan uji akar rasional.</p>

<p><strong>Catatan:</strong> Bab ini memperluas metode persamaan karakteristik ke orde tiga ke atas, menggabungkan akar real, berulang, dan pasangan kompleks konjugat.</p>

  <details>
  <summary><h3>A. Menurunkan polinomial derajat tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk polinomial karakteristik derajat $n \ge 3$ dan mencari akarnya menggunakan pemfaktoran pengelompokan atau teorema akar rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial karakteristik $a_n r^n + \dots + a_1 r + a_0 = 0$</li>
    <li>Teorema akar rasional $p/q$ dan pembagian sintetis (Horner)</li>
    <li>Teorema Fundamental Aljabar: tepat $n$ akar kompleks (dihitung dengan multiplisitas)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk PDB homogen berkoefisien konstanta $\sum_{k=0}^{n} a_k y^{(k)} = 0$ ($a_n \neq 0$), ansatz $y = e^{rt}$ menghasilkan polinomial karakteristik derajat $n$: $P(r) = \sum_{k=0}^{n} a_k r^k = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah setiap turunan $y^{(k)}$ menjadi $r^k$ untuk menyusun $P(r) = 0$.<br>2. Cari satu akar rasional $r_1 = p/q$ (dengan $p \mid a_0$, $q \mid a_n$) atau gunakan pengelompokan.<br>3. Bagi $P(r)$ dengan $(r - r_1)$ secara sintetis hingga tersisa faktor kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y''' - 2y'' - y' + 2y = 0$, $P(r) = r^3 - 2r^2 - r + 2 = r^2(r-2) - (r-2) = (r-2)(r-1)(r+1) = 0$, akar-akarnya $r = 2, 1, -1$, jadi $y = c_1 e^{2t} + c_2 e^t + c_3 e^{-t}$.<br><strong>Latihan:</strong> Tentukan semua akar karakteristik dari $y''' - 6y'' + 11y' - 6y = 0$.<br><strong>Kunci:</strong> $P(1) = 0 \Rightarrow (r-1)(r^2-5r+6) = (r-1)(r-2)(r-3) = 0$, akar $r = 1, 2, 3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode numerik pencarian akar polinomial berderajat tinggi ($n \ge 5$) tanpa faktor rasional bukan fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 2–3 dari orde dua ke orde tinggi $n \ge 3$. Sumber: Trench, <em>Elementary Differential Equations</em>, §9.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membalik tanda saat melakukan pembagian sintetis, atau berhenti setelah menemukan satu akar tanpa memfaktorkan hasil baginya.</p>

  </details>

  <details>
  <summary><h3>B. Kombinasi akar real dan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan blok solusi yang tepat ketika suatu akar real memiliki multiplisitas $m \ge 2$ pada orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan multiplisitas $m$: $e^{rt}, t e^{rt}, \dots, t^{m-1} e^{rt}$</li>
    <li>Kombinasi akar tunggal dan akar berulang</li>
    <li>Kebebasan linear himpunan $n$ solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika akar real $r$ muncul dengan multiplisitas $m$ dalam $P(r) = 0$, maka $m$ solusi bebas linear yang bersesuaian adalah $e^{rt}, t e^{rt}, t^2 e^{rt}, \dots, t^{m-1} e^{rt}$, atau ditulis $(c_1 + c_2 t + \dots + c_m t^{m-1})e^{rt}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan $P(r)$ menjadi $\prod (r - r_j)^{m_j} = 0$.<br>2. Untuk setiap faktor $(r - r_j)^{m_j}$, bangkitkan suku $t^k e^{r_j t}$ untuk $k = 0, 1, \dots, m_j - 1$.<br>3. Jumlahkan seluruh blok dengan konstanta berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y^{(4)} - 3y''' + 3y'' - y' = 0$, $P(r) = r(r-1)^3 = 0$ memberi $r=0$ (multiplisitas 1) dan $r=1$ (multiplisitas 3), sehingga $y(t) = c_1 + (c_2 + c_3 t + c_4 t^2)e^t$.<br><strong>Latihan:</strong> Tentukan solusi umum $y''' + 3y'' + 3y' + y = 0$.<br><strong>Kunci:</strong> $(r+1)^3 = 0 \Rightarrow r = -1$ (multiplisitas 3), sehingga $y(t) = (c_1 + c_2 t + c_3 t^2)e^{-t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada akar real; akar kompleks berulang dibahas di Subbab 4C.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Subbab 2C ke multiplisitas $m \ge 3$. Sumber: Paul's Online Math Notes, <em>Higher Order Homogeneous DE's</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pangkat $t$ pada $t^m$ alih-alih $t^{m-1}$, yang justru menambah konstanta berlebih dan bukan solusi.</p>

  </details>

  <details>
  <summary><h3>C. Pasangan kompleks pada orde tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan blok eksponensial real dan blok osilasi dari pasangan akar kompleks konjugat (termasuk yang berulang) pada orde $n \ge 3$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan konjugat tunggal $\alpha \pm i\beta$ pada orde tiga/empat</li>
    <li>Pasangan konjugat berulang multiplisitas $m$: faktor $t^k e^{\alpha t}\cos\beta t, t^k e^{\alpha t}\sin\beta t$</li>
    <li>Total $2m$ konstanta per pasangan berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena koefisien PDB bernilai real, akar kompleks selalu muncul berpasangan $\alpha \pm i\beta$. Jika pasangan tersebut bermultiplisitas $m$, ia menyumbang $2m$ solusi real bebas linear: $t^k e^{\alpha t}\cos(\beta t)$ dan $t^k e^{\alpha t}\sin(\beta t)$ untuk $k = 0, \dots, m-1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan $P(r)$ menjadi faktor linear dan kuadrat tak tereduksi $(a r^2 + b r + c)^m$.<br>2. Tentukan $\alpha \pm i\beta$ dari tiap faktor kuadrat.<br>3. Bangkitkan $e^{\alpha t}\cos\beta t, e^{\alpha t}\sin\beta t$ dan kalikan $1, t, \dots, t^{m-1}$ sesuai multiplisitas $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y^{(4)} + 8y'' + 16y = 0$, $P(r) = (r^2 + 4)^2 = 0$ memiliki akar $\pm 2i$ bermultiplisitas $m = 2$, sehingga $y(t) = (c_1 + c_2 t)\cos(2t) + (c_3 + c_4 t)\sin(2t)$.<br><strong>Latihan:</strong> Tentukan solusi umum $y''' - y'' + y' - y = 0$.<br><strong>Kunci:</strong> $P(r) = (r-1)(r^2+1) = 0 \Rightarrow r = 1, \pm i$, sehingga $y(t) = c_1 e^t + c_2 \cos t + c_3 \sin t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada koefisien real; polinomial berkoefisien kompleks tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3 dengan aturan multiplisitas Subbab 4B. Sumber: Trench, <em>Elementary Differential Equations</em>, §9.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $c_2 t\cos(2t)$ saja tanpa $c_4 t\sin(2t)$ saat $(r^2+4)^2 = 0$, sehingga kehilangan satu konstanta bebas.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung jumlah konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan solusi umum orde $n$ dengan mencocokkan orde PDB, jumlah konstanta bebas, dan banyaknya syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan kesetaraan: orde PDB $= n \iff n$ konstanta bebas $\iff n$ syarat awal</li>
    <li>Wronskian orde $n$ untuk $y_1, \dots, y_n$</li>
    <li>Audit cepat sebelum memecahkan MNA orde tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap PDB linear orde $n$ memiliki ruang solusi homogen berdimensi tepat $n$. Masalah nilai awal tunggal memerlukan tepat $n$ syarat: $y(t_0), y'(t_0), \dots, y^{(n-1)}(t_0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca turunan tertinggi $n$ pada PDB.<br>2. Hitung jumlah konstanta $c_1, c_2, \dots$ pada $y_h(t)$ yang sudah disusun.<br>3. Pastikan tidak ada suku yang bergantung linear (misalnya $e^t$ dan $3e^t$) dan total konstanta tepat $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $y^{(4)} - y = 0$ ($n=4$), $r^4 - 1 = (r-1)(r+1)(r^2+1) = 0$ menghasilkan $y = c_1 e^t + c_2 e^{-t} + c_3 \cos t + c_4 \sin t$ yang memuat tepat $4$ konstanta.<br><strong>Latihan:</strong> Berapa jumlah konstanta bebas dan syarat awal yang diperlukan untuk $y^{(5)} + 2y''' + y' = 0$, serta tuliskan solusi umumnya.<br><strong>Kunci:</strong> Orde $5$ memerlukan $5$ konstanta dan $5$ syarat awal; $r(r^2+1)^2=0 \Rightarrow y = c_1 + (c_2+c_3 t)\cos t + (c_4+c_5 t)\sin t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk MNA di satu titik $t_0$; jumlah syarat batas sama tetapi ketunggalannya bergantung pada nilai eigen dan tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontrol kualitas sebelum masuk ke metode tak homogen di Bab 5. Sumber: Paul's Online Math Notes, <em>Introduction to Higher Order DE's</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $y^{(4)} + 4y = 0$ memiliki akar $\pm\sqrt{2}i$ saja, padahal $r^4 + 4 = (r^2+2r+2)(r^2-2r+2)$ memberi $4$ akar kompleks $1\pm i$ dan $-1\pm i$.</p>

  </details>

  <details>
  <summary><h3>E. Membaca perilaku jangka panjang orde tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perilaku asimtotik $t \to \infty$ solusi homogen orde $n$ dari bagian real seluruh akarnya $\operatorname{Re}(r_k)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi akar dengan $\operatorname{Re}(r_k)$ terbesar</li>
    <li>Syarat peluruhan ke nol: semua $\operatorname{Re}(r_k) < 0$</li>
    <li>Osilasi persisten jika $\operatorname{Re}(r_k) = 0$ (multiplisitas 1) dan pertumbuhan jika berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi menuju $0$ untuk semua syarat awal jika dan hanya jika $\operatorname{Re}(r_k) < 0$ untuk seluruh $k = 1, \dots, n$. Jika terdapat akar imajiner murni $\pm i\beta$ dengan multiplisitas $m \ge 2$, suku $t\cos(\beta t)$ menyebabkan amplitudo tumbuh tak terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh akar $r_k = \alpha_k + i\beta_k$.<br>2. Periksa nilai maksimum $\alpha_{\max} = \max_k \alpha_k$.<br>3. Jika $\alpha_{\max} < 0$, stabil asimtotik; jika $\alpha_{\max} > 0$ atau ada $\alpha_k = 0$ dengan multiplisitas $\ge 2$, tak terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y''' + 3y'' + 4y' + 2y = 0$, $(r+1)(r^2+2r+2) = 0$ berakar $r = -1$ dan $r = -1 \pm i$. Karena seluruh bagian real $-1 < 0$, semua solusi meluruh ke $0$.<br><strong>Latihan:</strong> Tentukan perilaku $t \to \infty$ dari solusi umum $y^{(4)} + 2y'' + y = 0$.<br><strong>Kunci:</strong> $(r^2+1)^2 = 0$ memberi akar $\pm i$ bermultiplisitas $2$, sehingga suku $t\cos t, t\sin t$ membuat solusi berosilasi dengan amplitudo membesar tak terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria kestabilan aljabar Routh-Hurwitz dibahas ringkas di Bab 13 dan tidak diturunkan secara lengkap di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menghubungkan orde tinggi dengan analisis kestabilan di Bab 13. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Higher Order Linear Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira akar imajiner murni berulang $\pm i\beta$ tetap beramplitudo konstan seperti pada orde dua, padahal faktor $t$ membuatnya divergen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Metode Koefisien Tak Tentu: Gaya Polinomial</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada metode koefisien tak tentu untuk suku pemaksa $g(t)$ berbentuk polinomial pada PDB linear berkoefisien konstanta.</p>

<p><strong>Catatan:</strong> Bab ini membahas cara memilih bentuk tebakan solusi khusus $y_p(t)$ untuk gaya polinomial, termasuk modifikasi pengalian $t^s$ ketika $r = 0$ merupakan akar karakteristik.</p>

  <details>
  <summary><h3>A. Gagasan menebak bentuk solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dasar matematis metode koefisien tak tentu berdasarkan himpunan turunan tertutup dari suku pemaksa $g(t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya pemaksa $g(t)$ berkoefisien tak tentu</li>
    <li>Keluarga fungsi dengan turunan berulang berhingga (polinomial, eksponen, sinus/kosinus)</li>
    <li>Keterbatasan terhadap $\tan t, \ln t, 1/t$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode koefisien tak tentu mencari satu $y_p(t)$ untuk $L[y] = g(t)$ dengan menebak bentuk $y_p$ sebagai kombinasi linear fungsi-fungsi yang muncul pada $g(t)$ beserta seluruh turunannya yang bebas linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan koefisien PDB konstan.<br>2. Periksa apakah turunan berulang dari $g(t)$ membentuk himpunan berhingga.<br>3. Jika ya, tulis $y_p(t)$ dengan koefisien tak tentu $A, B, \dots$ dan tentukan nilainya dengan menyamakan koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + y' + y = 2t + 1$, turunan $2t+1$ hanya menghasilkan polinomial derajat $\le 1$, sehingga $y_p(t) = At + B$. Substitusi memberi $A + (At + B) = 2t + 1 \Rightarrow A = 2, B = -1$, jadi $y_p = 2t - 1$.<br><strong>Latihan:</strong> Jelaskan mengapa $y'' + y = \sec t$ tidak dapat diselesaikan dengan metode koefisien tak tentu.<br><strong>Kunci:</strong> Turunan berulang $\sec t$ menghasilkan suku-suku baru tak berhingga banyaknya ($\sec t \tan t$, dst.), sehingga tidak membentuk kombinasi linear berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk PDB koefisien konstanta dengan $g(t)$ berupa kombinasi polinomial, eksponensial, sinus, atau kosinus.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai bagian tak homogen setelah Bab 1–4 menyelesaikan persamaan homogen. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menebak $y_p$ pada persamaan berkoefisien variabel seperti $t y'' + y = t$, yang memerlukan variasi parameter atau deret.</p>

  </details>

  <details>
  <summary><h3>B. Tebakan untuk gaya polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menentukan tebakan polinomial derajat $m$ lengkap $y_p(t) = A_m t^m + \dots + A_1 t + A_0$ saat $r = 0$ bukan akar karakteristik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial lengkap derajat $m$ meski $g(t)$ hanya satu suku</li>
    <li>Penurunan $y_p', y_p''$ dan pencocokan koefisien tiap pangkat $t^k$</li>
    <li>Kasus $c \neq 0$ pada $ay'' + by' + cy = P_m(t)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $g(t) = P_m(t)$ berderajat $m$ dan suku $y$ hadir dalam PDB ($c \neq 0$, sehingga $r = 0$ bukan akar karakteristik), maka $y_p(t) = \sum_{k=0}^{m} A_k t^k$ harus menyertakan seluruh suku pangkat dari $t^m$ turun hingga konstanta $A_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek koefisien $y$ tidak nol.<br>2. Tetapkan $y_p(t) = A_m t^m + \dots + A_1 t + A_0$.<br>3. Substitusikan $y_p, y_p', y_p''$ ke ruas kiri dan samakan koefisien $t^m, t^{m-1}, \dots, t^0$ dari pangkat tertinggi ke terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' - 2y' + y = t^2$, $y_p = At^2 + Bt + C$, $y_p' = 2At + B$, $y_p'' = 2A$. Substitusi: $At^2 + (B - 4A)t + (2A - 2B + C) = t^2 \Rightarrow A=1, B=4, C=6$, jadi $y_p = t^2 + 4t + 6$.<br><strong>Latihan:</strong> Cari $y_p(t)$ untuk $y'' + y = 3t^2 - 1$.<br><strong>Kunci:</strong> $y_p = At^2 + Bt + C \Rightarrow 2A + At^2 + Bt + C = 3t^2 - 1 \Rightarrow A=3, B=0, C=-7$, sehingga $y_p(t) = 3t^2 - 7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas gaya polinomial ketika $r = 0$ bukan akar karakteristik; kasus $r = 0$ sebagai akar ditangani di Subbab 5C.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Subbab 5A pada gaya polinomial murni. Sumber: Paul's Online Math Notes, <em>Undetermined Coefficients</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menebak $y_p = At^2$ untuk $g(t) = t^2$, padahal turunan $y_p', y_p''$ memunculkan suku $t$ dan konstanta.</p>

  </details>

  <details>
  <summary><h3>C. Tebakan yang perlu dikalikan t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi tebakan polinomial dengan faktor $t^s$ ketika $r = 0$ merupakan akar karakteristik bermultiplisitas $s$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi $r = 0$ sebagai akar karakteristik (tidak adanya suku $y, y', \dots$)</li>
    <li>Faktor modifikasi $t^s$ sehingga $y_p = t^s(A_m t^m + \dots + A_0)$</li>
    <li>Contoh $y'' + 2y' = 4t$ ($s=1$) dan $y'' = 6t$ ($s=2$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika suku $y$ hingga $y^{(s-1)}$ tidak muncul pada PDB homogen (berarti $r = 0$ adalah akar karakteristik bermultiplisitas $s$), setiap suku tebakan standar duplikat dengan solusi homogen. Kalikan tebakan awal dengan $t^s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan persamaan homogen terlebih dahulu untuk mengetahui multiplisitas $s$ dari akar $r = 0$.<br>2. Kalikan tebakan polinomial $P_m(t)$ dengan $t^s$.<br>3. Substitusikan dan selesaikan koefisien dari pangkat tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 3y' = 6t + 1$, akar karakteristik $r(r+3) = 0$ memiliki $r = 0$ ($s=1$). Tebakan awal $At+B$ dikalikan $t$ menjadi $y_p = At^2 + Bt$. Maka $y_p' = 2At + B$, $y_p'' = 2A$, sehingga $6At + (2A+3B) = 6t + 1 \Rightarrow A = 1, B = -\frac{1}{3}$, jadi $y_p = t^2 - \frac{1}{3}t$.<br><strong>Latihan:</strong> Tentukan bentuk dan hasil $y_p(t)$ untuk $y''' - 2y'' = 12t$.<br><strong>Kunci:</strong> $r^2(r-2)=0$ memiliki $r=0$ bermultiplisitas $s=2$. Tebakan $y_p = t^2(At+B) = At^3 + Bt^2$ memberi $-12At + (6A - 4B) = 12t \Rightarrow A = -1, B = -\frac{3}{2}$, sehingga $y_p = -t^3 - \frac{3}{2}t^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Modifikasi untuk gaya eksponen dan trigonometri yang tumpang tindih dengan $y_h$ dibahas di Bab 6C.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan kasus khusus overlap $r=0$ pada gaya polinomial sebelum digeneralisasi ke Bab 6. Sumber: Trench, <em>Elementary Differential Equations</em>, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyelesaikan $y_h$ lebih dulu sehingga menebak $y_p = At + B$ pada $y'' + 3y' = 6t + 1$ dan memperoleh sistem yang tak konsisten ($0 = 6$).</p>

  </details>

  <details>
  <summary><h3>D. Mencocokkan koefisien dan menyusun solusi lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi umum $y = y_h + y_p$ dan menentukan konstanta $c_1, c_2$ pada MNA dengan gaya polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah utuh: $y_h \to y_p \to y = y_h + y_p \to$ syarat awal</li>
    <li>Penurunan $y(t)$ lengkap sebelum substitusi $t_0$</li>
    <li>Pencocokan sistem koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah $y_p(t)$ ditemukan tanpa konstanta bebas, gabungkan dengan $y_h(t)$ terlebih dahulu sebelum menerapkan syarat awal $y(t_0) = y_0$ dan $y'(t_0) = v_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari $y_h(t)$ dan cek overlap dengan $g(t)$.<br>2. Tentukan koefisien $y_p(t)$.<br>3. Bentuk $y(t) = y_h(t) + y_p(t)$ dan hitung $y'(t)$.<br>4. Substitusikan syarat awal untuk menentukan $c_1, c_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' - 4y = 8t$, $y(0) = 1, y'(0) = 2$. Diperoleh $y_h = c_1 e^{2t} + c_2 e^{-2t}$ dan $y_p = -2t$ (karena $-4(-2t) = 8t$). Jadi $y(t) = c_1 e^{2t} + c_2 e^{-2t} - 2t$ dan $y'(t) = 2c_1 e^{2t} - 2c_2 e^{-2t} - 2$. Syarat awal: $c_1 + c_2 = 1$ dan $2c_1 - 2c_2 = 4 \Rightarrow c_1 - c_2 = 2$, diperoleh $c_1 = \frac{3}{2}, c_2 = -\frac{1}{2}$.<br><strong>Latihan:</strong> Selesaikan $y'' + y = 2t + 3$ dengan $y(0) = 3, y'(0) = 4$.<br><strong>Kunci:</strong> $y_h = c_1\cos t + c_2\sin t$, $y_p = 2t + 3$. Dari $y(0) = c_1 + 3 = 3 \Rightarrow c_1 = 0$ dan $y'(0) = c_2 + 2 = 4 \Rightarrow c_2 = 2$, jadi $y(t) = 2\sin t + 2t + 3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gaya polinomial; gaya campuran dibahas di Bab 6D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Subbab 1E dan 5B–5C menjadi alur penyelesaian MNA tak homogen. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari $c_1, c_2$ dari $y_h$ saja lalu menambahkan $y_p$, sehingga $y(0)$ atau $y'(0)$ meleset sebesar $y_p(0)$ atau $y_p'(0)$.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keabsahan $y_p(t)$ dan solusi lengkap $y(t)$ melalui substitusi balik ke PDB dan syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y_p, y_p', y_p''$ ke ruas kiri PDB</li>
    <li>Uji identitas koefisien pangkat demi pangkat</li>
    <li>Verifikasi akhir syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena solusi khusus $y_p(t)$ tunggal untuk bentuk tebakan minimalnya, setiap kesalahan hitung koefisien akan terlihat seketika saat $L[y_p]$ dibandingkan suku demi suku dengan $g(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $y_p'(t)$ dan $y_p''(t)$ dari jawaban akhir.<br>2. Substitusikan ke $ay_p'' + by_p' + cy_p$ dan rapikan.<br>3. Pastikan hasilnya identik dengan $g(t)$ untuk semua $t$.<br>4. Uji nilai $y(t_0)$ dan $y'(t_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Uji $y_p = t^2 + 4t + 6$ untuk $y'' - 2y' + y = t^2$: $y_p' = 2t + 4$, $y_p'' = 2$, maka $2 - 2(2t+4) + (t^2+4t+6) = t^2 + (4-4)t + (2-8+6) = t^2$ (cocok).<br><strong>Latihan:</strong> Periksa apakah $y_p(t) = 2t^2 - 3t$ merupakan solusi khusus dari $y'' + 2y' + y = 2t^2 + 5t - 2$.<br><strong>Kunci:</strong> $y_p' = 4t-3, y_p''=4 \Rightarrow 4 + 2(4t-3) + (2t^2-3t) = 2t^2 + 5t - 2$; cocok (ya, benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi aljabar untuk gaya eksponen dan trigonometri mengikuti prinsip sama pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan prosedur audit diri sebelum masuk ke gaya eksponen dan trigonometri di Bab 6. Sumber: Paul's Online Math Notes, <em>Undetermined Coefficients</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek koefisien pangkat tertinggi $t^m$ tanpa memeriksa suku konstanta $t^0$, sehingga kesalahan aritmetika pada $A_0$ terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Metode Koefisien Tak Tentu: Gaya Eksponen dan Trigonometri</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada gaya pemaksa eksponensial, sinus/kosinus, serta kombinasi penjumlahan dan perkaliannya; variasi parameter hanya disinggung sebagai pembanding konseptual pada Subbab 6E.</p>

<p><strong>Catatan:</strong> Bab ini memperluas metode koefisien tak tentu untuk gaya eksponensial $e^{kt}$, trigonometri $\cos(\omega t), \sin(\omega t)$, perkalian keduanya, prinsip superposisi gaya, serta perbandingan dengan variasi parameter.</p>

  <details>
  <summary><h3>A. Tebakan untuk gaya eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tebakan $y_p(t) = t^s A e^{kt}$ untuk gaya pemaksa $C e^{kt}$ dan $P_m(t)e^{kt}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan standar $A e^{kt}$ saat $k$ bukan akar karakteristik</li>
    <li>Modifikasi $t^s A e^{kt}$ jika $k$ adalah akar karakteristik bermultiplisitas $s$</li>
    <li>Perluasan ke $P_m(t)e^{kt}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $L[y] = C e^{kt}$, karena $\frac{d}{dt}(e^{kt}) = k e^{kt}$, tebakan dasarnya $A e^{kt}$ memberi $L[A e^{kt}] = A P(k) e^{kt}$, sehingga $A = \frac{C}{P(k)}$ bila $P(k) \neq 0$. Jika $P(k) = 0$ dengan multiplisitas $s$, gunakan $t^s A e^{kt}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi polinomial karakteristik $P(k)$ pada eksponen $k$.<br>2. Jika $P(k) \neq 0$, langsung pakai $y_p = A e^{kt}$ dengan $A = C / P(k)$.<br>3. Jika $k$ adalah akar berulang $s$ kali, gunakan $y_p = t^s A e^{kt}$ (atau $t^s Q_m(t)e^{kt}$ bila ada faktor polinomial).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' - 3y' + 2y = 10 e^{-t}$, $P(-1) = (-1)^2 - 3(-1) + 2 = 6 \neq 0$, sehingga $y_p = \frac{10}{6}e^{-t} = \frac{5}{3}e^{-t}$.<br><strong>Latihan:</strong> Cari $y_p(t)$ untuk $y'' - 4y = 8 e^{2t}$.<br><strong>Kunci:</strong> $r = \pm 2$ sehingga $k=2$ adalah akar tunggal ($s=1$). Dengan $y_p = A t e^{2t}$, $y_p' = A(1+2t)e^{2t}$, $y_p'' = A(4+4t)e^{2t}$, maka $y_p'' - 4y_p = 4A e^{2t} = 8 e^{2t} \Rightarrow A = 2$, jadi $y_p = 2t e^{2t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Gaya eksponensial kompleks tidak digunakan langsung di sini kecuali lewat pasangan real sinus/kosinus di Subbab 6B.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan metode Bab 5 ke suku eksponensial. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tebakan $A e^{kt}$ tanpa mengecek $P(k) = 0$, sehingga memperoleh $0 \cdot A = C$.</p>

  </details>

  <details>
  <summary><h3>B. Tebakan pasangan sinus dan kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan solusi khusus $y_p(t) = A \cos(\omega t) + B \sin(\omega t)$ untuk gaya $\cos(\omega t)$ atau $\sin(\omega t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keharusan menyertakan $\cos(\omega t)$ dan $\sin(\omega t)$ sekaligus</li>
    <li>Sistem linear $2\times 2$ untuk $A$ dan $B$</li>
    <li>Kasus $b \neq 0$ (ada suku $y'$) versus $b = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan dari $\cos(\omega t)$ memunculkan $\sin(\omega t)$ dan sebaliknya. Oleh karena itu, meski $g(t)$ hanya memuat $\cos(\omega t)$ atau hanya $\sin(\omega t)$, tebakan standar wajib berbentuk $y_p(t) = A \cos(\omega t) + B \sin(\omega t)$ (selama $\pm i\omega$ bukan akar karakteristik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah $\pm i\omega$ merupakan akar karakteristik.<br>2. Jika bukan, tulis $y_p = A\cos(\omega t) + B\sin(\omega t)$.<br>3. Hitung $y_p', y_p''$, substitusikan ke PDB, lalu kelompokkan koefisien $\cos(\omega t)$ dan $\sin(\omega t)$ menjadi sistem $2\times 2$ untuk $A, B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 2y' + 5y = 10\sin t$, $\pm i$ bukan akar karakteristik ($r = -1 \pm 2i$). Substitusi $y_p = A\cos t + B\sin t$ memberi $(4A + 2B)\cos t + (-2A + 4B)\sin t = 10\sin t \Rightarrow B = -2A$ dan $10B = 20 \Rightarrow B = 2, A = -1$, jadi $y_p = -\cos t + 2\sin t$.<br><strong>Latihan:</strong> Tentukan $y_p(t)$ untuk $y'' + 9y = 10\cos(2t)$.<br><strong>Kunci:</strong> $y_p = A\cos(2t) + B\sin(2t) \Rightarrow 5A\cos(2t) + 5B\sin(2t) = 10\cos(2t) \Rightarrow A=2, B=0$, jadi $y_p(t) = 2\cos(2t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus resonansi murni ketika $\pm i\omega$ menjadi akar karakteristik dibahas khusus di Subbab 6C dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan tanggapan tetap sistem teredam dan rangkaian RLC di Bab 11–12. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Undetermined Coefficients</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menebak $y_p = A\sin(\omega t)$ saat $g(t) = \sin(\omega t)$ pada persamaan yang memiliki suku $y'$, yang gagal menghilangkan $\cos(\omega t)$.</p>

  </details>

  <details>
  <summary><h3>C. Gaya yang menyerupai solusi homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi tebakan sinus/kosinus atau campuran eksponen-trigonometri dengan $t^s$ ketika $g(t)$ tumpang tindih dengan $y_h(t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi akar karakteristik $\alpha \pm i\beta$ terhadap suku $e^{\alpha t}\cos(\beta t), e^{\alpha t}\sin(\beta t)$</li>
    <li>Pengalian dengan $t^s$ (umumnya $s=1$ pada orde dua)</li>
    <li>Makna fisis sebagai resonansi murni</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika bagian dari $g(t)$ berbentuk $e^{\alpha t}[C_1\cos(\beta t) + C_2\sin(\beta t)]$ dan $\alpha \pm i\beta$ merupakan akar karakteristik bermultiplisitas $s$, tebakan standar harus dikalikan $t^s$: $y_p = t^s e^{\alpha t}(A\cos\beta t + B\sin\beta t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan persamaan homogen dan catat semua akar $\alpha \pm i\beta$.<br>2. Bandingkan dengan eksponen dan frekuensi pada $g(t)$.<br>3. Bila cocok dengan multiplisitas $s$, kalikan seluruh pasangan $(\cos, \sin)$ dengan $t^s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 4y = 8\sin(2t)$, $y_h = c_1\cos(2t) + c_2\sin(2t)$ sehingga $\pm 2i$ adalah akar ($s=1$). Pakai $y_p = t(A\cos 2t + B\sin 2t)$. Diperoleh $y_p'' + 4y_p = -4A\sin(2t) + 4B\cos(2t) = 8\sin(2t) \Rightarrow A = -2, B = 0$, jadi $y_p = -2t\cos(2t)$.<br><strong>Latihan:</strong> Tentukan $y_p(t)$ untuk $y'' + 9y = 6\cos(3t)$.<br><strong>Kunci:</strong> $\pm 3i$ adalah akar ($s=1$), tebakan $y_p = t(A\cos 3t + B\sin 3t)$ memberi $-6A\sin 3t + 6B\cos 3t = 6\cos 3t \Rightarrow B = 1, A = 0$, jadi $y_p(t) = t\sin(3t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Resonansi fisis akibat fenomena ini dianalisis lengkap pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5C dengan fenomena resonansi pada Bab 11. Sumber: Paul's Online Math Notes, <em>Undetermined Coefficients</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $t$ hanya pada suku $\sin(\omega t)$ tanpa $\cos(\omega t)$, sehingga turunan $y_p''$ menyisakan suku tak tereliminasi.</p>

  </details>

  <details>
  <summary><h3>D. Gaya gabungan dan prinsip penjumlahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah gaya majemuk $g(t) = g_1(t) + g_2(t)$ menggunakan prinsip superposisi tak homogen dan menangani bentuk perkalian $P_m(t)e^{\alpha t}\cos(\beta t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip superposisi tak homogen: $L[y_{p1} + y_{p2}] = g_1 + g_2$</li>
    <li>Pemisahan sub-masalah untuk menghindari sistem aljabar besar</li>
    <li>Aturan perkalian $t^s e^{\alpha t}(Q_m\cos\beta t + R_m\sin\beta t)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $L[y_{p1}] = g_1(t)$ dan $L[y_{p2}] = g_2(t)$, maka oleh kelinearan $L$, $y_p = y_{p1} + y_{p2}$ memenuhi $L[y_p] = g_1(t) + g_2(t)$. Pengecekan tumpang tindih dengan $y_h$ dilakukan terpisah untuk tiap komponen $g_i(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah $g(t) = g_1(t) + g_2(t) + \dots$ menurut keluarga fungsinya.<br>2. Tentukan $y_{p1}, y_{p2}, \dots$ secara terpisah (termasuk faktor $t^s$ masing-masing bila tumpang tindih dengan $y_h$).<br>3. Jumlahkan $y_p = \sum y_{pi}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' - y = 4e^t + 2t$, pecah $g_1 = 4e^t$ (overlap dengan $y_h = c_1 e^t + c_2 e^{-t}$, $s=1$) $\Rightarrow y_{p1} = A t e^t \Rightarrow 2A e^t = 4e^t \Rightarrow y_{p1} = 2t e^t$; dan $g_2 = 2t$ (tanpa overlap) $\Rightarrow y_{p2} = Bt + C \Rightarrow y_{p2} = -2t$. Jadi $y_p = 2t e^t - 2t$.<br><strong>Latihan:</strong> Cari $y_p(t)$ untuk $y'' + y = 2 + 3e^{2t}$.<br><strong>Kunci:</strong> $y_{p1} = 2$ (untuk $g_1=2$) dan $y_{p2} = \frac{3}{5}e^{2t}$ (untuk $g_2=3e^{2t}$), sehingga $y_p(t) = 2 + \frac{3}{5}e^{2t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi piecewise/impuls (seperti fungsi tangga Heaviside), yang memerlukan transformasi Laplace di cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 5 dan Subbab 6A–6C. Sumber: Trench, <em>Elementary Differential Equations</em>, §5.3–§5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh gabungan tebakan dengan $t$ meskipun hanya satu komponen $g_1(t)$ yang tumpang tindih dengan $y_h$.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan dengan variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kapan metode koefisien tak tentu lebih efisien daripada metode variasi parameter dan mengenal batasan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan koefisien tak tentu: aljabar tanpa integral untuk $g(t)$ standar</li>
    <li>Keunggulan variasi parameter: berlaku untuk sembarang $g(t)$ kontinu dan koefisien variabel</li>
    <li>Contoh kasus batas seperti $y'' + y = \tan t$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi parameter membentuk $y_p = u_1(t)y_1(t) + u_2(t)y_2(t)$ dengan $u_1' = -\frac{y_2 g}{W}$ dan $u_2' = \frac{y_1 g}{W}$ untuk $y'' + p y' + q y = g(t)$. Metode ini lebih umum, tetapi menuntut integrasi yang sering lebih berat daripada aljabar koefisien tak tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek bentuk $g(t)$ dan koefisien PDB.<br>2. Jika koefisien konstanta dan $g(t)$ berupa polinomial/eksponen/sinus/kosinus, pilih koefisien tak tentu.<br>3. Jika $g(t) = \tan t, \ln t, e^{t^2}$ atau koefisien variabel, rujuk ke variasi parameter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + y = 3e^{2t}$, koefisien tak tentu langsung memberi $y_p = \frac{3}{5}e^{2t}$ dalam satu baris tanpa integrasi parsial. Sebaliknya, untuk $y'' + y = \sec t$, variasi parameter memberi $u_1' = -\sin t \sec t = -\tan t$ dan $u_2' = \cos t \sec t = 1$, sehingga $y_p = \cos t \ln|\cos t| + t\sin t$.<br><strong>Latihan:</strong> Tentukan metode yang paling tepat untuk (a) $y'' - 4y = t e^{2t}$ dan (b) $y'' + 4y = \csc(2t)$, lalu hitung $y_p$ untuk (a).<br><strong>Kunci:</strong> (a) Koefisien tak tentu dengan $y_p = t(At+B)e^{2t}$, diperoleh $A = \frac{1}{8}, B = -\frac{1}{16}$, sehingga $y_p = \left(\frac{1}{8}t^2 - \frac{1}{16}t\right)e^{2t}$; (b) Variasi parameter.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi penuh variasi parameter untuk orde $n \ge 3$ termasuk cakupan cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan peta keputusan metode tak homogen. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan variasi parameter pada $g(t)$ polinomial derajat tinggi sehingga terjebak integrasi parsial berulang, atau memaksakan koefisien tak tentu pada $\sec t$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metode Hapus dan Pengurangan Orde Lanjutan</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada dua kelas khusus PDB orde dua yang dapat direduksi menjadi orde satu secara langsung: persamaan tanpa peubah tak bebas $y$ dan persamaan tanpa peubah bebas $t$.</p>

<p><strong>Catatan:</strong> Bab ini melatih teknik substitusi $v = y'$ (dan $y'' = v\frac{dv}{dy}$) untuk menurunkan orde persamaan, termasuk pada persamaan tak linear otonom sederhana yang bisa diintegralkan.</p>

  <details>
  <summary><h3>A. Persamaan tanpa peubah tak bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi dan menyelesaikan PDB orde dua berbentuk $F(t, y', y'') = 0$ yang tidak memuat $y$ secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $v(t) = y'(t)$ dan $y''(t) = v'(t)$</li>
    <li>Penyelesaian PDB orde satu untuk $v(t)$</li>
    <li>Integrasi balik $y(t) = \int v(t)\,dt + c_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika peubah tak bebas $y$ tidak muncul dalam $F(t, y', y'') = 0$, substitusi $v = y'$ mengubah persamaan menjadi PDB orde satu $F(t, v, v') = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan $v = y'$ dan $v' = y''$.<br>2. Selesaikan PDB orde satu untuk $v(t)$ (menghasilkan konstanta $c_1$).<br>3. Integralkan $y(t) = \int v(t)\,dt$ (menghasilkan konstanta $c_2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $t y'' + y' = 4t$ ($t > 0$). Dengan $v = y'$, diperoleh $t v' + v = (tv)' = 4t \Rightarrow tv = 2t^2 + c_1 \Rightarrow v = 2t + \frac{c_1}{t}$. Integrasi memberi $y(t) = t^2 + c_1 \ln t + c_2$.<br><strong>Latihan:</strong> Selesaikan $y'' + 2y' = 0$ dengan substitusi $v = y'$ jika $y(0) = 1, y'(0) = 4$.<br><strong>Kunci:</strong> $v' + 2v = 0 \Rightarrow v = c_1 e^{-2t}$; $v(0) = 4 \Rightarrow c_1 = 4$, lalu $y = -2e^{-2t} + c_2$ dan $y(0)=1 \Rightarrow c_2 = 3$, jadi $y(t) = 3 - 2e^{-2t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika $y$ benar-benar absen dari persamaan; bila $y$ hadir, cek Subbab 7B.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan teknik PDB orde satu dari Buku 35 untuk mereduksi orde dua. Sumber: Paul's Online Math Notes, <em>Reduction of Order</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti $c_1$ atau $c_2$ secara ceroboh sebelum integrasi kedua, atau lupa memasukkan $c_1$ sebelum mengintegralkan $v(t)$.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan tanpa peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali PDB otonom orde dua $F(y, y', y'') = 0$ dan mengubah turunan terhadap $t$ menjadi turunan terhadap $y$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri persamaan otonom: tidak memuat $t$ secara eksplisit</li>
    <li>Substitusi $v = \frac{dy}{dt}$ sebagai fungsi dari $y$</li>
    <li>Aturan rantai $\frac{d^2 y}{dt^2} = \frac{dv}{dt} = \frac{dv}{dy}\frac{dy}{dt} = v\frac{dv}{dy}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika peubah bebas $t$ tidak muncul dalam $F(y, y', y'') = 0$, kita memandang $v = y'$ sebagai fungsi dari $y$ (pada selang di mana $y(t)$ monoton). Oleh aturan rantai, $y'' = v\frac{dv}{dy}$, menghasilkan PDB orde satu $F(y, v, v\frac{dv}{dy}) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan $t$ tidak muncul dalam persamaan.<br>2. Ganti $y' \to v$ dan $y'' \to v\frac{dv}{dy}$.<br>3. Selesaikan PDB orde satu dalam $(y, v)$ untuk memperoleh $v(y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + y = 0$ (dipandang otonom), $v\frac{dv}{dy} + y = 0 \Rightarrow v\,dv = -y\,dy \Rightarrow \frac{1}{2}v^2 = -\frac{1}{2}y^2 + C \Rightarrow v^2 + y^2 = E$, yaitu hukum kekekalan energi osilator harmonik.<br><strong>Latihan:</strong> Ubah $y'' - 2y y' = 0$ menjadi PDB orde satu dalam $v$ dan $y$.<br><strong>Kunci:</strong> $v\frac{dv}{dy} - 2y v = 0 \Rightarrow v\left(\frac{dv}{dy} - 2y\right) = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan $v(y)$ terdefinisi lokal saat $y'$ tak berubah tanda; analisis kurva fase global menjadi milik Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik reduksi dengan konsep energi mekanik di Bab 9. Sumber: Trench, <em>Elementary Differential Equations</em>, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $y'' = \frac{dv}{dy}$ tanpa mengalikan $v$, yang menghilangkan faktor kecepatan akibat aturan rantai.</p>

  </details>

  <details>
  <summary><h3>C. Rumus v dv/dy dan pemeriksaannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan integrasi dua tahap dari $v\frac{dv}{dy} = f(y, v)$ kembali ke solusi implisit/eksplisit $y(t)$ beserta pemilihan tanda akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi pertama untuk memperoleh $v = \pm \sqrt{\dots}$</li>
    <li>Pemilihan tanda $+$ atau $-$ dari syarat awal $y'(t_0)$</li>
    <li>Integrasi kedua terpisah $\int \frac{dy}{v(y)} = t + c_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memperoleh $v^2 = G(y, c_1)$, pemilihan cabang $v = +\sqrt{G(y,c_1)}$ atau $-\sqrt{G(y,c_1)}$ ditentukan oleh tanda $y'(t_0)$. Integrasi kedua memisahkan $\frac{dy}{dt} = v(y)$ menjadi $\int \frac{dy}{v(y)} = t + c_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Integralkan persamaan dalam $(y, v)$ dan tentukan $c_1$ segera dari $y(t_0), y'(t_0)$.<br>2. Pilih tanda $\pm$ agar sesuai dengan tanda $y'(t_0)$.<br>3. Pisahkan variabel $\frac{dy}{v(y)} = dt$ dan integralkan untuk menentukan $c_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' = 2y^3$ dengan $y(0) = 1, y'(0) = 1$. Diperoleh $v\frac{dv}{dy} = 2y^3 \Rightarrow v^2 = y^4 + c_1$. Dari $1^2 = 1^4 + c_1 \Rightarrow c_1 = 0$, dan karena $y'(0) = 1 > 0$, dipilih $v = +y^2$. Maka $\frac{dy}{y^2} = dt \Rightarrow -\frac{1}{y} = t + c_2$; dengan $y(0)=1 \Rightarrow c_2 = -1$, jadi $y(t) = \frac{1}{1-t}$.<br><strong>Latihan:</strong> Tentukan solusi $y'' = -\frac{1}{y^2}$ (atau $v\frac{dv}{dy} = 2y$, $y(0)=1, y'(0)=1$) &#8212; selesaikan $y'' = 2y$ via $v\frac{dv}{dy}$ dengan $y(0)=1, y'(0)=1$.<br><strong>Kunci:</strong> $v^2 = 2y^2 + c_1$; di $t=0$, $1 = 2 + c_1 \Rightarrow c_1 = -1$ dan $v = +\sqrt{2y^2-1}$. Integrasi $\int \frac{dy}{\sqrt{2y^2-1}} = t + c_2$ memberi $\frac{1}{\sqrt{2}}\ln(\sqrt{2}y + \sqrt{2y^2-1}) = t + \frac{1}{\sqrt{2}}\ln(\sqrt{2}+1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi tak linear dapat memiliki selang definisi terbatas (seperti $t < 1$ pada $y = \frac{1}{1-t}$).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 7B hingga solusi akhir $y(t)$. Sumber: Trench, <em>Elementary Differential Equations</em>, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu mengambil akar positif $v = +\sqrt{G(y)}$ padahal syarat awal memberi $y'(t_0) < 0$.</p>

  </details>

  <details>
  <summary><h3>D. Memilih substitusi yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan PDB orde dua ke dalam metode yang paling efisien: karakteristik, koefisien tak tentu, $v(t)=y'$, atau $v(y)=y'$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks keputusan: linear koefisien konstanta vs tanpa $y$ vs tanpa $t$</li>
    <li>Pengecekan kelinearan dan ketergantungan eksplisit pada $t$ dan $y$</li>
    <li>Menghindari langkah berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika persamaan linear berkoefisien konstanta, metode karakteristik lebih cepat daripada substitusi $v\frac{dv}{dy}$. Substitusi $v(t) = y'$ dipilih jika $y$ absen; substitusi $v(y) = y'$ dipilih jika $t$ absen dan persamaan tak linear atau berkoefisien fungsi $y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah persamaan linear koefisien konstanta $\rightarrow$ gunakan Bab 2–6.<br>2. Cek apakah $y$ tidak ada $\rightarrow$ gunakan $v(t) = y'$ (Subbab 7A).<br>3. Cek apakah $t$ tidak ada $\rightarrow$ gunakan $v(y) = y'$ dan $y'' = v\frac{dv}{dy}$ (Subbab 7B–7C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> (1) $y'' + 5y' + 6y = 0$: linear koefisien konstanta $\rightarrow$ karakteristik. (2) $y'' + (y')^2 = 0$: tak linear tanpa $y$ $\rightarrow$ $v(t) = y'$ memberi $v' + v^2 = 0$. (3) $y y'' + (y')^2 = 0$: tak linear tanpa $t$ $\rightarrow$ $y v\frac{dv}{dy} + v^2 = 0$.<br><strong>Latihan:</strong> Pilih substitusi tepat dan selesaikan $y y'' + (y')^2 = 0$ untuk $y(0)=1, y'(0)=2$.<br><strong>Kunci:</strong> Tanpa $t$, pakai $y'' = v\frac{dv}{dy} \Rightarrow y v\frac{dv}{dy} + v^2 = 0 \Rightarrow (yv)'_y = 0 \Rightarrow yv = c_1 = 1(2) = 2 \Rightarrow y\frac{dy}{dt} = 2 \Rightarrow \frac{1}{2}y^2 = 2t + \frac{1}{2} \Rightarrow y(t) = \sqrt{4t+1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan yang memuat $t, y, y', y''$ sekaligus secara tak linear berada di luar cakupan reduksi elementer bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum strategi reduksi sebelum masuk ke PDB linear koefisien variabel Euler-Cauchy di Bab 8. Sumber: Paul's Online Math Notes, <em>Differential Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $v\frac{dv}{dy}$ untuk $t y'' + y' = 0$ (yang memuat $t$ secara eksplisit), sehingga memunculkan peubah campuran $t, y, v$ yang tak terpisahkan.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan pengurangan orde pada masalah nilai awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan masalah nilai awal melalui teknik pengurangan orde dan memverifikasi solusi akhir pada selang keabsahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi konstanta $c_1$ segera setelah tahap pertama</li>
    <li>Penentuan $c_2$ pada tahap kedua</li>
    <li>Pemeriksaan domain akar dan penyebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memasukkan nilai awal $y(t_0), y'(t_0)$ segera setelah memperoleh $v$ sangat menyederhanakan integrasi kedua dan langsung menetapkan tanda cabang akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan reduksi orde sesuai Subbab 7A atau 7B.<br>2. Substitusikan $(t_0, y_0, v_0)$ langsung ke persamaan orde satu untuk mengunci $c_1$.<br>3. Selesaikan integrasi kedua dan kunci $c_2$.<br>4. Nyatakan selang $t$ tempat solusi terdefinisi dan uji kembali MNA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $(1+t^2)y'' + 2t y' = 0$, $y(0) = 2, y'(0) = 3$. Tanpa $y$: $v = y' \Rightarrow ((1+t^2)v)' = 0 \Rightarrow (1+t^2)v = c_1$. Dari $v(0)=3 \Rightarrow c_1 = 3$, sehingga $y' = \frac{3}{1+t^2} \Rightarrow y(t) = 3\arctan t + c_2$; $y(0)=2 \Rightarrow c_2 = 2$, jadi $y(t) = 3\arctan t + 2$.<br><strong>Latihan:</strong> Selesaikan $y'' = 2e^{2y}$ dengan $y(0)=0, y'(0)=\sqrt{2}$ (atau $y'(0)=1$ &#8212; gunakan $y'(0)=\sqrt{2}$).<br><strong>Kunci:</strong> $v\frac{dv}{dy} = 2e^{2y} \Rightarrow \frac{1}{2}v^2 = e^{2y} + C$. Di $(0, \sqrt{2})$: $1 = 1 + C \Rightarrow C = 0$, jadi $v = +\sqrt{2}e^y$. Maka $\int e^{-y}dy = \sqrt{2}\,dt \Rightarrow -e^{-y} = \sqrt{2}t - 1 \Rightarrow y(t) = -\ln(1 - \sqrt{2}t)$ untuk $t < \frac{1}{\sqrt{2}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi eksplisit hanya berlaku pada komponen terhubung selang yang memuat $t_0$ dan bebas singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan latihan MNA lengkap sebelum beralih ke persamaan Euler-Cauchy di Bab 8. Sumber: Trench, <em>Elementary Differential Equations</em>, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda penentuan $c_1$ hingga akhir integrasi kedua pada persamaan tak linear, yang membuat integral $\int \frac{dy}{\sqrt{G(y, c_1)}}$ jauh lebih rumit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: PDB Linear Koefisien Variabel: Bentuk Euler-Cauchy</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada persamaan Euler-Cauchy homogen orde dua (dan pengenalan singkat orde tiga) pada selang $t > 0$ (atau $t < 0$). Metode Frobenius umum untuk titik singular reguler berada di cabang Persamaan Diferensial.</p>

<p><strong>Catatan:</strong> Bab ini membahas kelas PDB linear berkoefisien variabel yang paling mendasar, yaitu persamaan Euler-Cauchy, melalui substitusi pangkat $y = t^r$ dan pemetaan logaritmik $t = e^x$.</p>

  <details>
  <summary><h3>A. Mengenali bentuk Euler-Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi persamaan Euler-Cauchy orde dua $a t^2 y'' + b t y' + c y = 0$ dan membedakannya dari PDB koefisien variabel lainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur pangkat $t^k$ menyamai orde turunan $y^{(k)}$</li>
    <li>Titik singular reguler di $t = 0$</li>
    <li>Bentuk terpusat pada $(t - t_0)^k y^{(k)}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Euler-Cauchy (equidimensional) orde dua berbentuk $a t^2 y'' + b t y' + c y = 0$ dengan $a, b, c \in \mathbb{R}, a \neq 0$. Ciri khasnya adalah derajat $t^k$ selalu tepat sama dengan orde turunan $y^{(k)}$ pada setiap suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap suku: $y''$ harus dikalikan $t^2$, $y'$ dikalikan $t$, dan $y$ dikalikan $1$.<br>2. Jika koefisien belum seragam (misalnya setelah dibagi $t$), kalikan faktor $t$ yang sesuai untuk menguji bentuk Euler-Cauchy.<br>3. Tetapkan selang kerja $t > 0$ (atau $t < 0$ dengan $|t|$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $3t^2 y'' + 5t y' - 2y = 0$ adalah Euler-Cauchy dengan $a=3, b=5, c=-2$. Sebaliknya, $t^2 y'' + t y' + t^2 y = 0$ bukan Euler-Cauchy karena suku $y$ dikalikan $t^2$ (ini persamaan Bessel).<br><strong>Latihan:</strong> Tentukan apakah $2t y'' + y' - \frac{3}{t}y = 0$ ($t > 0$) merupakan persamaan Euler-Cauchy.<br><strong>Kunci:</strong> Ya; kalikan seluruh persamaan dengan $t$ untuk memperoleh $2t^2 y'' + t y' - 3y = 0$ ($a=2, b=1, c=-3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas bentuk $a t^2 y'' + b t y' + c y = 0$; persamaan Bessel dan Legendre tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi satu-satunya kelas koefisien variabel yang dibahas penuh di buku ini; dilanjutkan ke substitusi pangkat di Subbab 8B. Sumber: Paul's Online Math Notes, <em>Euler Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan $t^2 y'' + t y' + y = 0$ dengan ansatz $y = e^{rt}$, yang tidak menghilangkan faktor $t$.</p>

  </details>

  <details>
  <summary><h3>B. Substitusi pangkat dan persamaan indikatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan indikatif $a r(r-1) + b r + c = 0$ dari substitusi $y = t^r$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz pangkat $y = t^r$ untuk $t > 0$</li>
    <li>Turunan $y' = r t^{r-1}$ dan $y'' = r(r-1)t^{r-2}$</li>
    <li>Persamaan indikatif $a r^2 + (b - a)r + c = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi $y = t^r$ ($t > 0$) ke $a t^2 y'' + b t y' + c y = 0$ menghasilkan $[a r(r-1) + b r + c] t^r = 0$. Karena $t^r > 0$, diperoleh persamaan kuadrat indikatif $a r^2 + (b - a)r + c = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi $a, b, c$ dari $a t^2 y'' + b t y' + c y = 0$.<br>2. Bentuk persamaan indikatif $a r(r-1) + b r + c = 0$, atau $a r^2 + (b - a)r + c = 0$.<br>3. Selesaikan untuk memperoleh akar-akar $r_1, r_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $t^2 y'' - 2t y' + 2y = 0$ ($a=1, b=-2, c=2$), persamaan indikatifnya $r(r-1) - 2r + 2 = r^2 - 3r + 2 = (r-1)(r-2) = 0$, sehingga $r_1 = 1, r_2 = 2$.<br><strong>Latihan:</strong> Tuliskan persamaan indikatif dari $t^2 y'' + 5t y' + 4y = 0$.<br><strong>Kunci:</strong> $r(r-1) + 5r + 4 = r^2 + 4r + 4 = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Substitusi $y = t^r$ mengasumsikan $t > 0$; untuk $t < 0$ gunakan $|t|^r$.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan ide ansatz serupa Bab 2A tetapi dengan fungsi basis $t^r$. Sumber: Trench, <em>Elementary Differential Equations</em>, §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis persamaan indikatif sebagai $a r^2 + b r + c = 0$ (lupa suku $-a r$ dari $r(r-1)$).</p>

  </details>

  <details>
  <summary><h3>C. Akar real berbeda dan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi umum Euler-Cauchy untuk kasus dua akar real berbeda maupun akar real berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar berbeda $r_1 \neq r_2$: $y(t) = c_1 t^{r_1} + c_2 t^{r_2}$</li>
    <li>Akar berulang $r_1 = r_2 = r$: $y(t) = (c_1 + c_2 \ln t) t^r$ untuk $t > 0$</li>
    <li>Derivasi faktor $\ln t$ via $x = \ln t$ atau pengurangan orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika akar indikatif real berbeda $r_1 \neq r_2$, maka $y(t) = c_1 |t|^{r_1} + c_2 |t|^{r_2}$. Jika $r_1 = r_2 = r$, substitusi $x = \ln t$ mengubah PDB menjadi koefisien konstan berakar ganda, menghasilkan solusi kedua $y_2(t) = t^r \ln t$ (untuk $t > 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung akar $r_1, r_2$ dari $a r^2 + (b-a)r + c = 0$.<br>2. Jika $r_1 \neq r_2$, tulis $y(t) = c_1 t^{r_1} + c_2 t^{r_2}$ ($t > 0$).<br>3. Jika $r_1 = r_2 = r$, tulis $y(t) = (c_1 + c_2 \ln t) t^r$ ($t > 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $t^2 y'' + 5t y' + 4y = 0$, $r^2 + 4r + 4 = (r+2)^2 = 0 \Rightarrow r = -2$ (ganda), jadi $y(t) = (c_1 + c_2 \ln t)t^{-2}$ ($t > 0$).<br><strong>Latihan:</strong> Tentukan solusi umum $t^2 y'' - 3t y' + 3y = 0$ pada $t > 0$.<br><strong>Kunci:</strong> $r(r-1) - 3r + 3 = r^2 - 4r + 3 = (r-1)(r-3) = 0$, sehingga $y(t) = c_1 t + c_2 t^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $t < 0$, ganti $\ln t$ dengan $\ln|t|$; titik $t = 0$ selalu dikeluarkan dari selang solusi umum kecuali semua pangkat bilangan bulat tak negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Analogi langsung dengan Bab 2B–2C melalui transformasi $t = e^x$. Sumber: Paul's Online Math Notes, <em>Euler Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan solusi berulang Euler-Cauchy dengan $t$ alih-alih $\ln t$ (menulis $(c_1 + c_2 t)t^r$ bukan $(c_1 + c_2 \ln t)t^r$).</p>

  </details>

  <details>
  <summary><h3>D. Akar kompleks pada bentuk Euler-Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah akar kompleks indikatif $r = \alpha \pm i\beta$ menjadi solusi real $y(t) = t^{\alpha}[c_1 \cos(\beta \ln t) + c_2 \sin(\beta \ln t)]$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $t^{\alpha \pm i\beta} = t^{\alpha} e^{\pm i\beta \ln t}$</li>
    <li>Bagian real dan imajiner dengan argumen $\beta \ln t$</li>
    <li>Penerapan syarat awal pada $t_0 > 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $t > 0$ dan $r = \alpha \pm i\beta$ ($\beta > 0$), karena $t^{i\beta} = e^{i\beta \ln t} = \cos(\beta \ln t) + i\sin(\beta \ln t)$, dua solusi real bebas linearnya adalah $t^{\alpha}\cos(\beta \ln t)$ dan $t^{\alpha}\sin(\beta \ln t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari akar kompleks $r = \alpha \pm i\beta$ dari $a r^2 + (b-a)r + c = 0$.<br>2. Tulis $y(t) = t^{\alpha}[c_1 \cos(\beta \ln t) + c_2 \sin(\beta \ln t)]$ untuk $t > 0$.<br>3. Untuk syarat awal di $t_0 > 0$ (sering $t_0 = 1$), gunakan $\ln 1 = 0$ untuk mempermudah hitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $t^2 y'' + t y' + 4y = 0$, $r^2 + 4 = 0 \Rightarrow r = \pm 2i$ ($\alpha = 0, \beta = 2$), sehingga $y(t) = c_1 \cos(2\ln t) + c_2 \sin(2\ln t)$ ($t > 0$).<br><strong>Latihan:</strong> Selesaikan $t^2 y'' - t y' + 5y = 0$ dengan $y(1) = 2, y'(1) = 4$ ($t > 0$).<br><strong>Kunci:</strong> $r^2 - 2r + 5 = 0 \Rightarrow r = 1 \pm 2i$, jadi $y = t[c_1\cos(2\ln t) + c_2\sin(2\ln t)]$. Dari $y(1) = c_1 = 2$ dan $y'(1) = c_1 + 2c_2 = 4 \Rightarrow c_2 = 1$, sehingga $y(t) = t[2\cos(2\ln t) + \sin(2\ln t)]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku melintasi $t = 0$; frekuensi osilasi dalam skala $\ln t$ konstan sehingga osilasi makin rapat mendekati $t \to 0^+$.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan teknik Bab 3A dengan transformasi $x = \ln t$ pada Subbab 8B–8C. Sumber: Paul's Online Math Notes, <em>Euler Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\cos(\beta t)$ alih-alih $\cos(\beta \ln t)$ pada solusi Euler-Cauchy, atau menetapkan syarat awal di $t_0 = 0$ padahal $t = 0$ adalah titik singular.</p>

  </details>

  <details>
  <summary><h3>E. Batas selang dan titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang keabsahan solusi Euler-Cauchy dan menjelaskan mengapa syarat awal tidak dapat diberikan secara sebarang di $t = 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan bentuk standar $y'' + \frac{b}{a t}y' + \frac{c}{a t^2}y = 0$</li>
    <li>Ketakberlakuan teorema eksistensi di $t = 0$</li>
    <li>Selang definisi $(0, \infty)$ atau $(-\infty, 0)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bentuk standar $y'' + \frac{b}{a t}y' + \frac{c}{a t^2}y = 0$, koefisien $p(t)$ dan $q(t)$ tak kontinu di $t = 0$. Oleh sebab itu, selang definisi solusi maksimal adalah $(0, \infty)$ bila $t_0 > 0$, atau $(-\infty, 0)$ bila $t_0 < 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi persamaan dengan $a t^2$ untuk menemukan titik singular $t = 0$.<br>2. Periksa lokasi titik syarat awal $t_0$.<br>3. Nyatakan domain solusi: $(0, \infty)$ untuk $t_0 > 0$, atau $(-\infty, 0)$ dengan $|t|$ untuk $t_0 < 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $t^2 y'' - 2y = 0$ dengan $y(1)=1, y'(1)=2$, solusi $y(t) = t^2$ valid untuk $t > 0$, sedangkan untuk syarat awal di $t_0 = -1$ digunakan $|t|^r$ pada $(-\infty, 0)$. Pada $t^2 y'' + 3t y' + y = 0$, solusi $c_1 t^{-1} + c_2 t^{-1}\ln t$ meledak saat $t \to 0^+$.<br><strong>Latihan:</strong> Tentukan selang keabsahan terbesar dari MNA $t^2 y'' + 5t y' + 4y = 0$, $y(-2) = 1, y'(-2) = 0$.<br><strong>Kunci:</strong> Karena $t_0 = -2 < 0$ dan $t = 0$ adalah titik singular, selang keabsahan terbesar adalah $(-\infty, 0)$ dengan basis $|t|^{-2}$ dan $|t|^{-2}\ln|t|$.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi titik singular reguler vs ireguler untuk deret Frobenius berada di cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan analisis domain sebelum masuk ke aplikasi getaran di Bab 9. Sumber: Trench, <em>Elementary Differential Equations</em>, §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\ln(-2)$ secara real tanpa nilai mutlak $|t|$ ketika syarat awal diberikan pada $t_0 < 0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Getaran Bebas Tanpa Redaman: Model Pegas-Massa</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada sistem pegas-massa linear satu derajat kebebasan tanpa redaman dan tanpa gaya luar ($c = 0, F(t) = 0$) dalam rezim deformasi kecil hukum Hooke.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan gerak harmonik sederhana $my'' + ky = 0$, menghitung frekuensi alami dan periode, serta menafsirkan bentuk amplitudo-fase secara fisis.</p>

  <details>
  <summary><h3>A. Menurunkan persamaan pegas-massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan gerak $m y'' + k y = 0$ dari Hukum II Newton dan Hukum Hooke serta membuktikan gaya berat konstan lenyap di sekitar kesetimbangan statis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan statis $mg = k L$</li>
    <li>Hukum II Newton $m y'' = mg - k(L + y) = -k y$</li>
    <li>Konsistensi satuan SI ($m$ dalam kg, $k$ dalam N/m, $y$ dalam m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan pegas berkonstanta $k > 0$ meregang sejauh $L$ saat menahan massa $m$ di kesetimbangan statis ($mg = kL$). Jika simpangan diukur dari posisi kesetimbangan ($y$ positif ke bawah), gaya pemulih neto adalah $-ky$, sehingga $m y'' + k y = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan seluruh besaran ke satuan SI konsisten ($m$ kg, $L$ m, $k$ N/m).<br>2. Jika $k$ belum diketahui, hitung $k = \frac{mg}{L}$ dari regangan statis.<br>3. Tulis persamaan gerak $m y'' + k y = 0$ atau $y'' + \omega_0^2 y = 0$ dengan $\omega_0 = \sqrt{k/m}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Massa $2\text{ kg}$ meregangkan pegas sejauh $0{,}2\text{ m}$ ($g = 9{,}8\text{ m/s}^2$). Maka $k = \frac{2 \times 9{,}8}{0{,}2} = 98\text{ N/m}$, sehingga persamaan geraknya $2y'' + 98y = 0$ atau $y'' + 49y = 0$.<br><strong>Latihan:</strong> Susun persamaan gerak untuk massa $4\text{ kg}$ pada pegas berkonstanta $k = 100\text{ N/m}$ tanpa redaman.<br><strong>Kunci:</strong> $4y'' + 100y = 0$, atau $y'' + 25y = 0$ (dengan $\omega_0 = 5\text{ rad/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pegas tak bermassa dan berlaku linear dalam hukum Hooke; pegas tak linear (Duffing) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan persamaan karakteristik $\Delta < 0$ (Bab 3) pada sistem mekanik nyata. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku berat $mg$ ke dalam persamaan gerak meskipun $y(t)$ sudah diukur dari posisi kesetimbangan statis.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi alami dan periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi sudut alami $\omega_0$, frekuensi $f$, dan periode $T$ dari parameter fisik $m$ dan $k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi sudut alami $\omega_0 = \sqrt{k/m}$ (rad/s)</li>
    <li>Periode osilasi $T = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac{m}{k}}$ (s)</li>
    <li>Frekuensi biasa $f = \frac{1}{T} = \frac{\omega_0}{2\pi}$ (Hz)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y'' + \omega_0^2 y = 0$, akar karakteristiknya $r = \pm i\omega_0$, menghasilkan gerak harmonik sederhana dengan frekuensi sudut alami $\omega_0 = \sqrt{\frac{k}{m}}$ yang hanya bergantung pada sifat sistem ($m, k$), bukan pada kondisi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\omega_0 = \sqrt{k/m}$.<br>2. Hitung periode $T = \frac{2\pi}{\omega_0}$.<br>3. Hitung frekuensi dalam Hertz $f = \frac{\omega_0}{2\pi}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 49y = 0$, $\omega_0 = 7\text{ rad/s}$, periode $T = \frac{2\pi}{7} \approx 0{,}898\text{ s}$, dan frekuensi $f = \frac{7}{2\pi} \approx 1{,}114\text{ Hz}$.<br><strong>Latihan:</strong> Hitung $\omega_0$ dan $T$ untuk massa $0{,}5\text{ kg}$ dengan $k = 18\text{ N/m}$.<br><strong>Kunci:</strong> $\omega_0 = \sqrt{18/0{,}5} = \sqrt{36} = 6\text{ rad/s}$, sehingga $T = \frac{2\pi}{6} = \frac{\pi}{3} \approx 1{,}047\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk getaran bebas tanpa redaman; kuasi-frekuensi saat ada redaman dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan interpretasi frekuensi dari Subbab 3B dalam konteks fisik. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar $\omega_0$ (rad/s) dengan $f$ (Hz), atau lupa mengonversi regangan statis dari cm ke m sebelum menghitung $k$.</p>

  </details>

  <details>
  <summary><h3>C. Solusi umum dan bentuk amplitudo-fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNA pegas-massa dan menuliskan simpangan dalam bentuk $y(t) = R \cos(\omega_0 t - \delta)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi $y(t) = c_1\cos(\omega_0 t) + c_2\sin(\omega_0 t)$ dengan $c_1 = y(0), c_2 = \frac{y'(0)}{\omega_0}$</li>
    <li>Amplitudo $R = \sqrt{c_1^2 + c_2^2}$</li>
    <li>Sudut fase $\delta$ sesuai kuadran $(c_1, c_2)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $y(0) = y_0$ dan $y'(0) = v_0$, diperoleh $c_1 = y_0$ dan $c_2 = \frac{v_0}{\omega_0}$. Dalam bentuk amplitudo-fase, $y(t) = R\cos(\omega_0 t - \delta)$ menunjukkan amplitudo maksimum $R$ dan pergeseran waktu $\frac{\delta}{\omega_0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan $\omega_0 = \sqrt{k/m}$.<br>2. Hitung $c_1 = y(0)$ dan $c_2 = y'(0)/\omega_0$.<br>3. Hitung $R = \sqrt{c_1^2 + c_2^2}$ dan $\delta$ dari kuadran $(c_1, c_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diberikan $y'' + 16y = 0$, $y(0) = 0{,}3\text{ m}$, $y'(0) = -1{,}6\text{ m/s}$. Diperoleh $\omega_0 = 4$, $c_1 = 0{,}3$, $c_2 = \frac{-1{,}6}{4} = -0{,}4$. Amplitudo $R = \sqrt{0{,}3^2 + (-0{,}4)^2} = 0{,}5\text{ m}$, kuadran IV dengan $\delta = -\arctan(4/3) \approx -0{,}9273\text{ rad}$, jadi $y(t) = 0{,}5\cos(4t + 0{,}9273)$.<br><strong>Latihan:</strong> Tentukan amplitudo $R$ untuk $y'' + 25y = 0$ jika $y(0) = 0{,}6\text{ m}$ dan $y'(0) = 4\text{ m/s}$.<br><strong>Kunci:</strong> $\omega_0 = 5$, $c_1 = 0{,}6$, $c_2 = 4/5 = 0{,}8$, sehingga $R = \sqrt{0{,}6^2 + 0{,}8^2} = 1{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada osilasi konservatif murni; bila ada gesekan atau redaman udara, amplitudo tidak lagi konstan (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 3C–3D secara langsung pada model pegas-massa. Sumber: Paul's Online Math Notes, <em>Mechanical Vibrations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $y'(0)$ dengan $\omega_0$ saat mencari $c_2$, sehingga satuan dan nilai amplitudo $R$ salah.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh massa dan kekakuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis sensitivitas frekuensi dan amplitudo terhadap perubahan massa $m$ atau konstanta pegas $k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proporsionalitas $\omega_0 \propto \sqrt{k}$ dan $\omega_0 \propto 1/\sqrt{m}$</li>
    <li>Efek pada periode $T \propto \sqrt{m/k}$</li>
    <li>Efek perubahan $k$ atau $m$ terhadap $R$ bila $y_0, v_0$ tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperbesar kekakuan $k$ sebesar faktor $4$ menggandakan $\omega_0$ ($2\times$) dan memotong periode $T$ menjadi separuhnya. Sebaliknya, memperbesar massa $m$ memperlambat osilasi ($T$ membesar) dan memperbesar kontribusi $v_0/\omega_0$ pada amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan $\omega_{0,\text{baru}} = \sqrt{\frac{k_{\text{baru}}}{m_{\text{baru}}}}$.<br>2. Hitung rasio $\frac{T_{\text{baru}}}{T_{\text{lama}}} = \sqrt{\frac{m_{\text{baru}}/m_{\text{lama}}}{k_{\text{baru}}/k_{\text{lama}}}}$.<br>3. Evaluasi perubahan amplitudo $R = \sqrt{y_0^2 + \frac{m}{k}v_0^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika massa diperbesar $4\times$ dan pegas dipertahankan tetap, $\omega_0$ turun menjadi $\frac{1}{2}\omega_0$ dan periode menjadi $2T$. Bila $y_0 = 0, v_0 = 2$, amplitudo $R = \frac{v_0}{\omega_0}$ justru berlipat $2\times$.<br><strong>Latihan:</strong> Sebuah sistem memiliki periode $T = 1{,}2\text{ s}$. Jika pegas diganti yang $9\times$ lebih kaku dan massa tetap, berapa periode barunya?<br><strong>Kunci:</strong> $T_{\text{baru}} = \frac{1{,}2}{\sqrt{9}} = 0{,}4\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pegas yang disusun seri/paralel secara terperinci kecuali lewat $k_{\text{efektif}}$.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu perancangan sistem mekanik yang dilanjutkan pada Bab 14. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Applications</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira periode berbanding lurus langsung dengan $m/k$ tanpa akar kuadrat.</p>

  </details>

  <details>
  <summary><h3>E. Membaca grafik getaran bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak $\omega_0, T, R$, kecepatan maksimum $R\omega_0$, serta kondisi awal dari grafik $y(t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan amplitudo $R$ dari puncak ke garis setimbang</li>
    <li>Pembacaan periode $T$ antar dua puncak berurutan</li>
    <li>Kecepatan maksimum $v_{\max} = R\omega_0$ saat melewati kesetimbangan $y = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada grafik $y(t) = R\cos(\omega_0 t - \delta)$, nilai puncak dan lembah konstan di $\pm R$, jarak horizontal dua puncak berurutan adalah $T = \frac{2\pi}{\omega_0}$, dan kemiringan maksimum tercapai saat $y = 0$ bernilai $\pm R\omega_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur amplitudo $R$ dari sumbu kesetimbangan ke puncak.<br>2. Ukur selang waktu $T$ antara dua puncak berurutan, lalu hitung $\omega_0 = \frac{2\pi}{T}$.<br>3. Hitung $v_{\max} = R\omega_0$ dan cek tanda $y(0), y'(0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Grafik sinusoida beramplitudo $0{,}25\text{ m}$ dengan dua puncak berjarak $0{,}5\text{ s}$ memberi $T = 0{,}5\text{ s}$, $\omega_0 = 4\pi\text{ rad/s}$, dan $v_{\max} = 0{,}25(4\pi) = \pi \approx 3{,}142\text{ m/s}$.<br><strong>Latihan:</strong> Dari grafik getaran bebas dengan $R = 0{,}4\text{ m}$ dan jarak antara titik potong sumbu-$t$ berurutan sebesar $\frac{\pi}{6}\text{ s}$, tentukan $\omega_0$ dan $v_{\max}$.<br><strong>Kunci:</strong> Jarak antar nol berurutan adalah $\frac{T}{2} = \frac{\pi}{6} \Rightarrow T = \frac{\pi}{3}\text{ s}$, sehingga $\omega_0 = 6\text{ rad/s}$ dan $v_{\max} = 0{,}4(6) = 2{,}4\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup getaran bebas tanpa redaman sebelum menambahkan gaya redaman pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pembacaan grafik Subbab 3E pada konteks fisis Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak antara dua titik potong sumbu-$t$ berurutan sebagai satu periode penuh $T$, padahal jarak tersebut hanya setengah periode $\frac{T}{2}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Getaran Teredam: Akar Kompleks Berpenyusut</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas getaran bebas dengan redaman linear viskos ($c > 0, F(t) = 0$). Redaman Coulomb (gesekan kering tak linear) tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memodelkan sistem pegas-massa-peredam $my'' + cy' + ky = 0$ serta membedakan tiga rezim redaman berdasarkan diskriminan $c^2 - 4mk$.</p>

  <details>
  <summary><h3>A. Persamaan dengan gaya redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan $m y'' + c y' + k y = 0$ dan mengklasifikasikan rezim redaman dari nilai diskriminan $c^2 - 4mk$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya redaman viskos $-c y'$ ($c > 0$, satuan $\text{N}\cdot\text{s/m}$)</li>
    <li>Persamaan karakteristik $mr^2 + cr + k = 0$</li>
    <li>Rasio redaman $\zeta = \frac{c}{2\sqrt{mk}}$ dan diskriminan $c^2 - 4mk$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan peredam viskos yang menghasilkan gaya berlawanan arah kecepatan $-cy'$ ($c > 0$) mengubah persamaan gerak menjadi $my'' + cy' + ky = 0$. Akar karakteristiknya $r = \frac{-c \pm \sqrt{c^2 - 4mk}}{2m}$ bergantung pada tanda $c^2 - 4mk$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan $m > 0, c > 0, k > 0$ dalam satuan SI konsisten.<br>2. Hitung $c_{\text{kritis}} = 2\sqrt{mk}$ atau diskriminan $\Delta = c^2 - 4mk$.<br>3. Klasifikasikan: $\Delta < 0$ (kurang), $\Delta = 0$ (kritis), $\Delta > 0$ (lebih).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $m = 1\text{ kg}, k = 25\text{ N/m}$, redaman kritisnya $c_{\text{kritis}} = 2\sqrt{25} = 10\text{ N}\cdot\text{s/m}$. Bila $c = 6$, maka $\Delta = 36 - 100 = -64 < 0$ (teredam kurang).<br><strong>Latihan:</strong> Tentukan nilai $c_{\text{kritis}}$ dan jenis redaman untuk $2y'' + 12y' + 18y = 0$.<br><strong>Kunci:</strong> $c_{\text{kritis}} = 2\sqrt{2(18)} = 12$; karena $c = 12$, maka $\Delta = 0$ (teredam kritis).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada redaman linear sebanding kecepatan $y'$; redaman kuadratik fluida $(y')^2$ berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 9 dengan memasukkan suku redaman $c y'$ dan mengaitkannya dengan Bab 2–3. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan gaya atau salah tanda pada suku redaman $+c y'$ di ruas kiri persamaan Newton.</p>

  </details>

  <details>
  <summary><h3>B. Peredaman kurang dan osilasi mengecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kasus teredam kurang ($c^2 < 4mk$) dan menghitung kuasi-frekuensi $\mu$ serta amplop peluruhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar kompleks $r = -\frac{c}{2m} \pm i\mu$ dengan $\mu = \frac{\sqrt{4mk - c^2}}{2m}$</li>
    <li>Solusi $y(t) = R e^{-\frac{c}{2m}t}\cos(\mu t - \delta)$</li>
    <li>Perbandingan $\mu < \omega_0$ dan kuasi-periode $T_d = \frac{2\pi}{\mu}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $0 < c < 2\sqrt{mk}$, sistem berosilasi dengan amplitudo meluruh eksponensial $R e^{-\frac{c}{2m}t}$. Kuasi-frekuensi $\mu = \sqrt{\omega_0^2 - \left(\frac{c}{2m}\right)^2}$ selalu lebih kecil daripada frekuensi alami $\omega_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\alpha = -\frac{c}{2m}$ dan $\mu = \frac{\sqrt{4mk - c^2}}{2m}$.<br>2. Tulis $y(t) = e^{\alpha t}(c_1 \cos \mu t + c_2 \sin \mu t)$.<br>3. Terapkan MNA, lalu ubah ke bentuk $R e^{\alpha t}\cos(\mu t - \delta)$ bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 2y' + 17y = 0$, $y(0) = 3, y'(0) = 1$: $r = -1 \pm 4i$ ($\alpha = -1, \mu = 4$). Diperoleh $c_1 = 3$ dan $-3 + 4c_2 = 1 \Rightarrow c_2 = 1$, sehingga $y(t) = e^{-t}(3\cos 4t + \sin 4t)$ dengan kuasi-periode $T_d = \frac{\pi}{2}$.<br><strong>Latihan:</strong> Tentukan kuasi-frekuensi $\mu$ dan kuasi-periode $T_d$ dari $y'' + 4y' + 13y = 0$.<br><strong>Kunci:</strong> $r = -2 \pm 3i$, sehingga $\mu = 3\text{ rad/s}$ dan $T_d = \frac{2\pi}{3}\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis penurunan logaritmik (logarithmic decrement) eksperimental hanya disinggung singkat dan tidak diperluas menjadi metode identifikasi sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 pada sistem fisik dengan $\alpha = -\frac{c}{2m} < 0$. Sumber: Dawkins, P., <em>Paul's Online Math Notes: Differential Equations</em> (Mechanical Vibrations), dan MIT OpenCourseWare (2011), <em>18.03SC Differential Equations</em>, Unit II.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem teredam kurang memiliki frekuensi osilasi $\omega_0 = \sqrt{k/m}$, padahal redaman memperlambat osilasi menjadi $\mu < \omega_0$.</p>

  </details>

  <details>
  <summary><h3>C. Peredaman kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kasus teredam kritis ($c^2 = 4mk$) dan menjelaskan sifatnya sebagai batas tercepat menuju kesetimbangan tanpa berosilasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar ganda negatif $r = -\frac{c}{2m} = -\omega_0$</li>
    <li>Solusi $y(t) = (c_1 + c_2 t)e^{-\omega_0 t}$</li>
    <li>Maksimum satu kali melewati titik kesetimbangan $y = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $c = 2\sqrt{mk}$, diskriminan nol menghasilkan akar ganda $r = -\omega_0$. Solusi $y(t) = (c_1 + c_2 t)e^{-\omega_0 t}$ tidak pernah berosilasi dan dapat memotong garis kesetimbangan paling banyak satu kali (saat $t = -c_1/c_2 > 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan $c^2 = 4mk$ dan hitung $r = -\frac{c}{2m}$.<br>2. Tulis $y(t) = (c_1 + c_2 t)e^{r t}$.<br>3. Hitung $c_1 = y(0)$ dan $c_2 = y'(0) - r c_1$.<br>4. Cek apakah $-c_1/c_2 > 0$ untuk mengetahui ada tidaknya lintasan balik (overshoot).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 6y' + 9y = 0$, $y(0) = 2, y'(0) = -10$: akar ganda $r = -3$, sehingga $c_1 = 2$ dan $c_2 = -10 - (-3)(2) = -4$, jadi $y(t) = (2 - 4t)e^{-3t}$. Massa melewati $y=0$ tepat sekali pada $t = 0{,}5\text{ s}$.<br><strong>Latihan:</strong> Selesaikan $y'' + 8y' + 16y = 0$ dengan $y(0) = 1, y'(0) = 0$.<br><strong>Kunci:</strong> $r = -4$, $c_1 = 1, c_2 = 0 - (-4)(1) = 4$, sehingga $y(t) = (1 + 4t)e^{-4t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kondisi tepat $c^2 = 4mk$; sensitivitas terhadap gangguan kecil parameter dibahas pada Bab 14B.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2C pada model fisik pegas-peredam. Sumber: Paul's Online Math Notes, <em>Mechanical Vibrations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peredaman kritis tidak pernah melewati posisi setimbang $y=0$; nyatanya jika kecepatan awal $y'(0)$ cukup besar mengarah ke kesetimbangan, ia dapat melampaui nol tepat satu kali.</p>

  </details>

  <details>
  <summary><h3>D. Peredaman lebih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kasus teredam lebih ($c^2 > 4mk$) dengan dua akar real negatif berbeda dan membandingkan laju peluruhannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua akar real negatif $r_2 < r_1 < 0$</li>
    <li>Solusi $y(t) = c_1 e^{r_1 t} + c_2 e^{r_2 t}$</li>
    <li>Dominasi suku $e^{r_1 t}$ (akar yang lebih dekat ke nol) pada waktu besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $c > 2\sqrt{mk}$, persamaan karakteristik memiliki dua akar real negatif berbeda $r_1, r_2 < 0$. Karena $|r_1| < |r_2|$ ($r_1$ lebih dekat ke nol), suku $e^{r_2 t}$ meluruh lebih cepat sementara $e^{r_1 t}$ mendominasi peluruhan jangka panjang, sehingga sistem kembali ke kesetimbangan lebih lambat daripada peredaman kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan $c^2 > 4mk$ dan hitung $r_1, r_2 = \frac{-c \pm \sqrt{c^2 - 4mk}}{2m}$.<br>2. Tulis $y(t) = c_1 e^{r_1 t} + c_2 e^{r_2 t}$.<br>3. Selesaikan $c_1, c_2$ dari syarat awal dan cek titik potong nol (paling banyak satu kali).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 5y' + 4y = 0$, $y(0)=1, y'(0)=2$: $(r+1)(r+4) = 0 \Rightarrow r_1 = -1, r_2 = -4$. Sistem $c_1 + c_2 = 1$ dan $-c_1 - 4c_2 = 2$ memberi $c_2 = -1, c_1 = 2$, jadi $y(t) = 2e^{-t} - e^{-4t}$.<br><strong>Latihan:</strong> Selesaikan $y'' + 7y' + 10y = 0$ dengan $y(0) = 3, y'(0) = -9$.<br><strong>Kunci:</strong> $r_1 = -2, r_2 = -5$; $c_1 + c_2 = 3$ dan $-2c_1 - 5c_2 = -9 \Rightarrow c_1 = 2, c_2 = 1$, jadi $y(t) = 2e^{-2t} + e^{-5t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada osilasi pada $c^2 > 4mk$; perilaku pada rangkaian RLC dibahas paralel di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2B pada sistem teredam berat. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semakin besar koefisien redaman $c$ selalu membuat massa kembali ke nol semakin cepat; kenyataannya $c > c_{\text{kritis}}$ justru memperlambat karena $r_1 \to 0^-$ saat $c \to \infty$.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan tiga jenis peredaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara kuantitatif dan kualitatif waktu kembali ke kesetimbangan serta keberadaan osilasi pada ketiga rezim redaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel banding: $\zeta < 1$, $\zeta = 1$, $\zeta > 1$</li>
    <li>Eksponen peluruhan: $\frac{c}{2m}$ vs $\omega_0$ vs $|r_1|$</li>
    <li>Pemilihan rezim dalam perancangan teknik (suspensi, pintu otomatis)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $m$ dan $k$ tetap: pada teredam kurang, sistem berosilasi dengan laju peluruhan $\frac{c}{2m} < \omega_0$; pada teredam kritis, peluruhan mencapai laju maksimum $\omega_0$ tanpa osilasi; pada teredam lebih, tidak ada osilasi namun $|r_1| < \omega_0$ sehingga kembali paling lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\omega_0 = \sqrt{k/m}$ dan $c_{\text{kritis}} = 2\sqrt{mk}$.<br>2. Bandingkan laju peluruhan dominan ($-\operatorname{Re}(r_{\max})$) ketiga kasus.<br>3. Pilih rezim berdasarkan target desain (cepat tanpa osilasi $\rightarrow$ kritis; boleh sedikit overshoot agar respons cepat $\rightarrow$ sedikit kurang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $m=1, k=16$ ($\omega_0 = 4, c_{\text{kritis}} = 8$): jika $c=4$ (kurang), laju peluruhan $2$; jika $c=8$ (kritis), laju $4$; jika $c=10$ (lebih), akar $-2$ dan $-8$, laju dominan $2$. Terbukti $c=8$ memberi peluruhan tercepat tanpa osilasi.<br><strong>Latihan:</strong> Untuk $m=1, k=9$, bandingkan laju peluruhan dominan saat $c=2$, $c=6$, dan $c=10$.<br><strong>Kunci:</strong> $c=2$: laju $1$ (osilasi); $c=6$: laju $3$ (kritis, tercepat tanpa osilasi); $c=10$: akar $-1, -9$, laju dominan $1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan energi terdisipasi secara integral tidak dihitung eksplisit di subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum memasuki gaya luar periodik dan resonansi di Bab 11. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Damped Oscillators</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa sistem teredam lebih pasti selalu lebih aman dan lebih cepat berhenti daripada teredam kritis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Osilasi Terdorong dan Resonansi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada sistem massa-pegas linear dengan gaya luar sinusoidal murni $F_0 \cos(\omega t)$. Gaya periodik umum yang memerlukan deret Fourier menjadi milik Buku 34 dan cabang Persamaan Diferensial.</p>

<p><strong>Catatan:</strong> Bab ini menganalisis persamaan $my'' + cy' + ky = F_0\cos(\omega t)$, memisahkan tanggapan sesaat dan tanggapan tetap, menurunkan amplitudo resonansi, serta membedakan resonansi murni dan resonansi teredam.</p>

  <details>
  <summary><h3>A. Persamaan dengan gaya luar berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan sistem terdorong $my'' + cy' + ky = F_0\cos(\omega t)$ dan memahami pengaruh frekuensi gaya luar $\omega$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku gaya luar $F_0\cos(\omega t)$ dengan amplitudo gaya $F_0$ dan frekuensi paksa $\omega$</li>
    <li>Pemisahan solusi total $y(t) = y_{\text{tr}}(t) + y_{\text{ss}}(t)$</li>
    <li>Perbedaan frekuensi alami $\omega_0 = \sqrt{k/m}$ dan frekuensi paksa $\omega$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika gaya luar harmonik $F_0\cos(\omega t)$ bekerja pada sistem massa-pegas-peredam, hukum II Newton menghasilkan PDB tak homogen $my'' + cy' + ky = F_0\cos(\omega t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi $m, c, k, F_0$, dan frekuensi paksa $\omega$.<br>2. Hitung frekuensi alami $\omega_0 = \sqrt{k/m}$.<br>3. Selesaikan persamaan homogen untuk $y_h$ dan persamaan tak homogen (Bab 6) untuk $y_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Massa $2\text{ kg}$ pada pegas $k = 32\text{ N/m}$ dengan peredam $c = 4\text{ N}\cdot\text{s/m}$ didorong gaya $10\cos(3t)\text{ N}$ menghasilkan $2y'' + 4y' + 32y = 10\cos(3t)$, dengan $\omega_0 = 4\text{ rad/s}$ dan $\omega = 3\text{ rad/s}$.<br><strong>Latihan:</strong> Tuliskan PDB dan tentukan $\omega_0$ serta $\omega$ untuk massa $1\text{ kg}$, $k = 25\text{ N/m}$, $c = 0$, dan gaya luar $12\sin(5t)$.<br><strong>Kunci:</strong> $y'' + 25y = 12\sin(5t)$, dengan $\omega_0 = 5\text{ rad/s}$ dan $\omega = 5\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gaya luar harmonik tunggal; fungsi gaya impulsif atau persegi tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan metode Bab 6B–6C dengan model mekanik Bab 9–10. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan frekuensi alami $\omega_0$ dengan frekuensi gaya luar $\omega$ dalam menuliskan tebakan $y_p$.</p>

  </details>

  <details>
  <summary><h3>B. Tanggapan sesaat dan tanggapan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan solusi $y(t)$ menjadi bagian sesaat (transien) $y_h(t)$ yang meluruh dan bagian tetap (steady-state) $y_p(t)$ yang bertahan saat $t \to \infty$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanggapan sesaat $y_h(t) \to 0$ saat $c > 0$</li>
    <li>Tanggapan tetap $y_p(t) = A\cos(\omega t) + B\sin(\omega t)$ tak bergantung syarat awal</li>
    <li>Pergeseran fase antara gaya luar dan tanggapan tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $c > 0$, seluruh akar karakteristik memiliki bagian real negatif sehingga $\lim_{t\to\infty} y_h(t) = 0$. Oleh karena itu, dalam jangka panjang $y(t) \approx y_p(t)$ yang berosilasi pada frekuensi gaya luar $\omega$ dan bebas dari pengaruh syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi $c > 0$ agar bagian homogen $y_h(t)$ meluruh.<br>2. Hitung $y_p(t) = A\cos(\omega t) + B\sin(\omega t)$ via koefisien tak tentu.<br>3. Tandai $y_h(t)$ sebagai tanggapan sesaat dan $y_p(t)$ sebagai tanggapan tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $y'' + 2y' + 5y = 10\sin t$ dengan $y(0)=0, y'(0)=0$: dari Bab 6B, $y_p = -\cos t + 2\sin t$ (tanggapan tetap) dan $y_h = e^{-t}(\cos 2t - \frac{1}{2}\sin 2t)$ (tanggapan sesaat yang lenyap saat $t \to \infty$).<br><strong>Latihan:</strong> Tentukan tanggapan tetap $y_{\text{ss}}(t)$ untuk $y'' + 4y' + 8y = 20\cos(2t)$.<br><strong>Kunci:</strong> Substitusi $y_p = A\cos 2t + B\sin 2t$ memberi $(4A+8B)\cos 2t + (-8A+4B)\sin 2t = 20\cos 2t \Rightarrow B = 2A, 20A = 20 \Rightarrow A=1, B=2$, jadi $y_{\text{ss}}(t) = \cos(2t) + 2\sin(2t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemisahan sesaat vs tetap hanya berlaku bila seluruh akar homogen berbagian real negatif ($c > 0$).</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas struktur solusi jangka panjang sebelum menghitung amplitudo tetap di Subbab 11C. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Forced Second Order</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat awal masih memengaruhi perilaku jangka panjang $t \to \infty$ pada sistem teredam.</p>

  </details>

  <details>
  <summary><h3>C. Amplitudo tanggapan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan rumus amplitudo tanggapan tetap $R(\omega) = \frac{F_0}{\sqrt{(k - m\omega^2)^2 + c^2\omega^2}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $A = \frac{F_0(k - m\omega^2)}{(k - m\omega^2)^2 + c^2\omega^2}$ dan $B = \frac{F_0 c\omega}{(k - m\omega^2)^2 + c^2\omega^2}$</li>
    <li>Amplitudo $R(\omega) = \sqrt{A^2 + B^2} = \frac{F_0}{\sqrt{(k - m\omega^2)^2 + c^2\omega^2}}$</li>
    <li>Sudut keterlambatan fase $\tan \phi = \frac{c\omega}{k - m\omega^2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyelesaikan sistem linear $2\times 2$ dari $y_p = A\cos(\omega t) + B\sin(\omega t)$ memberi $y_{\text{ss}}(t) = R(\omega)\cos(\omega t - \phi)$ dengan magnitudo $R(\omega) = \frac{F_0}{\sqrt{(k - m\omega^2)^2 + c^2\omega^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $(k - m\omega^2)$ dan $c\omega$.<br>2. Hitung $R(\omega) = \frac{F_0}{\sqrt{(k - m\omega^2)^2 + c^2\omega^2}}$.<br>3. Jika bentuk eksplisit dibutuhkan, hitung $A, B$ atau fase $\phi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $m=1, c=4, k=8, F_0=20, \omega=2$: $k - m\omega^2 = 8 - 4 = 4$, $c\omega = 8$, sehingga $R(2) = \frac{20}{\sqrt{4^2 + 8^2}} = \frac{20}{\sqrt{80}} = \sqrt{5} \approx 2{,}236\text{ m}$ (cocok dengan $\sqrt{1^2 + 2^2} = \sqrt{5}$ pada Subbab 11B).<br><strong>Latihan:</strong> Hitung amplitudo tanggapan tetap untuk $2y'' + 6y' + 50y = 30\cos(4t)$.<br><strong>Kunci:</strong> $m=2, c=6, k=50, F_0=30, \omega=4 \Rightarrow k-m\omega^2 = 50-32=18, c\omega=24 \Rightarrow R = \frac{30}{\sqrt{18^2+24^2}} = \frac{30}{30} = 1\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku untuk gaya $\cos(\omega t)$ atau $\sin(\omega t)$ dengan amplitudo $F_0$; tidak berlaku bila $c=0$ dan $\omega = \omega_0$ sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar mencari puncak resonansi pada Subbab 11D–11E. Sumber: Paul's Online Math Notes, <em>Mechanical Vibrations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan $m\omega^2$ atau salah menggunakan $\omega$ sebagai $m\omega$ di dalam $(k - m\omega^2)^2$.</p>

  </details>

  <details>
  <summary><h3>D. Resonansi dan pertumbuhan amplitudo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fenomena layangan (beats) saat $\omega \approx \omega_0$ dan resonansi murni saat $\omega = \omega_0$ pada sistem tanpa redaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus $c = 0, \omega \neq \omega_0$: fenomena layangan (beats) jika $\omega \approx \omega_0$</li>
    <li>Kasus $c = 0, \omega = \omega_0$: $y_p(t) = \frac{F_0}{2m\omega_0} t \sin(\omega_0 t)$</li>
    <li>Pertumbuhan amplitudo linear terhadap $t$ menuju tak hingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $c = 0$ dan $\omega = \omega_0$, penyebut $k - m\omega^2 = 0$ sehingga solusi khusus menjadi $y_p(t) = \frac{F_0}{2m\omega_0} t \sin(\omega_0 t)$. Amplitudonya $\frac{F_0}{2m\omega_0}t$ tumbuh tak terbatas seiring $t \to \infty$, yang dikenal sebagai resonansi murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek $c = 0$ dan bandingkan $\omega$ dengan $\omega_0 = \sqrt{k/m}$.<br>2. Jika $\omega \neq \omega_0$, gunakan $y_p = \frac{F_0}{m(\omega_0^2 - \omega^2)}\cos(\omega t)$.<br>3. Jika $\omega = \omega_0$, gunakan $y_p = \frac{F_0}{2m\omega_0} t \sin(\omega_0 t)$ (untuk gaya $F_0\cos\omega_0 t$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 16y = 24\cos(4t)$ ($m=1, \omega_0 = \omega = 4, F_0 = 24$), solusi khusus resonansinya $y_p(t) = \frac{24}{2(1)(4)} t \sin(4t) = 3t\sin(4t)$. Pada $t = 10\text{ s}$, amplitudonya sudah mencapai $30\text{ m}$.<br><strong>Latihan:</strong> Tentukan solusi $y'' + 9y = 12\cos(3t)$ dengan $y(0) = 0, y'(0) = 0$.<br><strong>Kunci:</strong> $y_h = c_1\cos 3t + c_2\sin 3t$, $y_p = \frac{12}{2(3)}t\sin 3t = 2t\sin 3t$. Syarat awal memberi $c_1=0, c_2=0$, jadi $y(t) = 2t\sin(3t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam struktur nyata, pertumbuhan tak terbatas terhenti oleh redaman atau kegagalan batas elastis material.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan modifikasi tebakan $t$ di Subbab 6C dengan fenomena fisika resonansi. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Pure Resonance</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $y_p = \frac{F_0}{k - m\omega^2}\cos(\omega t)$ saat $\omega = \omega_0$ tanpa menyadari pembagian dengan nol.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh redaman pada resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi resonansi praktis $\omega_{\text{res}}$ pada sistem teredam dan menjelaskan bagaimana redaman membatasi puncak amplitudo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimisasi fungsi di bawah akar $g(\omega) = (k - m\omega^2)^2 + c^2\omega^2$</li>
    <li>Frekuensi resonansi teredam $\omega_{\text{res}} = \sqrt{\omega_0^2 - \frac{c^2}{2m^2}}$ saat $c^2 < 2mk$</li>
    <li>Ketiadaan puncak resonansi jika $c^2 \ge 2mk$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $c > 0$, amplitudo $R(\omega)$ selalu berhingga. Maksimum $R(\omega)$ terjadi pada frekuensi resonansi $\omega_{\text{res}} = \sqrt{\frac{k}{m} - \frac{c^2}{2m^2}} < \omega_0$, asalkan $c^2 < 2mk$. Bila $c^2 \ge 2mk$, $R(\omega)$ turun monoton dari $R(0) = \frac{F_0}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat keberadaan puncak resonansi: $c^2 < 2mk$.<br>2. Jika terpenuhi, hitung $\omega_{\text{res}} = \sqrt{\frac{k}{m} - \frac{c^2}{2m^2}}$.<br>3. Substitusikan $\omega_{\text{res}}$ ke rumus $R(\omega)$ untuk mendapatkan amplitudo maksimum $R_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $m=1, c=2, k=10, F_0=20$: $c^2 = 4 < 2mk = 20$, sehingga $\omega_{\text{res}} = \sqrt{10 - \frac{4}{2}} = \sqrt{8} \approx 2{,}828\text{ rad/s}$ (lebih kecil dari $\omega_0 = \sqrt{10} \approx 3{,}162$), dan $R_{\max} = \frac{20}{\sqrt{(10-8)^2 + 4(8)}} = \frac{20}{6} \approx 3{,}333\text{ m}$.<br><strong>Latihan:</strong> Tentukan apakah $y'' + 6y' + 16y = 32\cos(\omega t)$ memiliki puncak resonansi pada $\omega > 0$.<br><strong>Kunci:</strong> $m=1, c=6, k=16 \Rightarrow c^2 = 36 > 2mk = 32$, sehingga tidak ada puncak resonansi di $\omega > 0$ ($R(\omega)$ maksimum di $\omega = 0$ sebesar $2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva respons frekuensi $R(\omega)$ dibatasi pada analisis kalkulus diferensial sederhana; diagram Bode penuh dibahas di rekayasa kendali.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menjadi jembatan ke analogi rangkaian listrik RLC di Bab 12. Sumber: Trench, <em>Elementary Differential Equations</em>, §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo maksimum sistem teredam terjadi tepat pada $\omega = \omega_0$ atau $\omega = \mu$, padahal $\omega_{\text{res}} < \mu < \omega_0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Rangkaian RLC dan Analoginya dengan Pegas-Massa</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi diri pada rangkaian seri RLC tunggal dengan komponen linear konstan dan sumber tegangan konstan atau sinusoidal. Rangkaian multisimpal (multi-loop) dibahas menggunakan sistem PDB di Buku 37.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan model PDB orde dua untuk rangkaian seri RLC, memetakan kesepadanan besaran listrik-mekanis, dan menganalisis tanggapan transien serta steady-state rangkaian.</p>

  <details>
  <summary><h3>A. Menurunkan persamaan rangkaian seri RLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan $L q'' + R q' + \frac{1}{C} q = E(t)$ dan bentuk arus $L I'' + R I' + \frac{1}{C} I = E'(t)$ dari Hukum Tegangan Kirchhoff.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Kirchhoff: $V_L + V_R + V_C = E(t)$</li>
    <li>Hubungan arus dan muatan $I(t) = q'(t)$</li>
    <li>Persamaan muatan $L q'' + R q' + \frac{1}{C} q = E(t)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam rangkaian seri dengan induktansi $L$ (H), hambatan $R$ ($\Omega$), kapasitansi $C$ (F), dan gaya gerak listrik $E(t)$ (V), penjumlahan jatuh tegangan $L\frac{dI}{dt} + R I + \frac{1}{C}q = E(t)$ dengan $I = q'$ menghasilkan $L q'' + R q' + \frac{1}{C} q = E(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan satuan SI: $L$ dalam Henry, $R$ dalam Ohm, $C$ dalam Farad.<br>2. Tulis $L q'' + R q' + \frac{1}{C} q = E(t)$.<br>3. Jika yang dicari arus $I(t)$ dan $E(t)$ terdiferensialkan, turunkan persamaan menjadi $L I'' + R I' + \frac{1}{C} I = E'(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rangkaian $L = 0{,}5\text{ H}, R = 6\,\Omega, C = 0{,}02\text{ F}$ dengan $E(t) = 0$ memberi $0{,}5 q'' + 6 q' + 50 q = 0$, atau $q'' + 12 q' + 100 q = 0$.<br><strong>Latihan:</strong> Susun PDB untuk muatan $q(t)$ jika $L = 2\text{ H}, R = 8\,\Omega, C = 0{,}05\text{ F}$, dan $E(t) = 24\text{ V}$.<br><strong>Kunci:</strong> $2q'' + 8q' + 20q = 24$, atau $q'' + 4q' + 10q = 12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk rangkaian seri satu simpal dengan komponen ideal linear.</p>
  <h4>Keterkaitan</h4>
  <p>Mentransfer kerangka pemodelan Bab 9–11 ke domain teknik elektro. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $C$ langsung sebagai koefisien $q$ alih-alih $\frac{1}{C}$.</p>

  </details>

  <details>
  <summary><h3>B. Padanan besaran listrik dan mekanis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan satu-ke-satu besaran mekanis ($m, c, k, y, y', F(t)$) ke besaran listrik ($L, R, 1/C, q, I, E(t)$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel padanan: $m \leftrightarrow L$, $c \leftrightarrow R$, $k \leftrightarrow 1/C$</li>
    <li>Peubah keadaan: $y \leftrightarrow q$ (muatan), $y' \leftrightarrow I$ (arus)</li>
    <li>Energi magnetik $\frac{1}{2}LI^2 \leftrightarrow \frac{1}{2}mv^2$ dan energi listrik $\frac{q^2}{2C} \leftrightarrow \frac{1}{2}ky^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena bentuk matematis $m y'' + c y' + k y = F(t)$ dan $L q'' + R q' + \frac{1}{C} q = E(t)$ identik, seluruh sifat resonansi, redaman, dan kestabilan dapat dipindahkan langsung antar kedua bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan parameter: $m \leftrightarrow L$, $c \leftrightarrow R$, $k \leftrightarrow 1/C$, $F_0 \leftrightarrow E_0$.<br>2. Petakan syarat awal: $y(0) \leftrightarrow q(0)$ dan $y'(0) \leftrightarrow I(0)$.<br>3. Terapkan rumus dari Bab 9–11 tanpa menurunkan ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Syarat redaman kritis mekanis $c = 2\sqrt{mk}$ langsung berubah menjadi syarat redaman kritis listrik $R = 2\sqrt{\frac{L}{C}}$. Untuk $L = 1\text{ H}, C = 0{,}04\text{ F}$, $R_{\text{kritis}} = 2\sqrt{25} = 10\,\Omega$.<br><strong>Latihan:</strong> Gunakan analogi mekanis untuk menentukan frekuensi alami $\omega_0$ rangkaian $L = 0{,}25\text{ H}, C = 0{,}01\text{ F}$.<br><strong>Kunci:</strong> $\omega_0 = \sqrt{\frac{k}{m}} = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{0{,}0025}} = \frac{1}{0{,}05} = 20\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi gaya-tegangan ini hanya satu konvensi baku; analogi gaya-arus untuk rangkaian paralel RLC tidak dibahas terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat transfer lintas disiplin antara Bab 9–11 dan Subbab 12C–12F. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memetakan kapasitansi $C$ ke kekakuan $k$ secara langsung, padahal yang sepadan adalah $1/C \leftrightarrow k$.</p>

  </details>

  <details>
  <summary><h3>C. Frekuensi alami rangkaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi alami $\omega_0 = \frac{1}{\sqrt{LC}}$ dan frekuensi osilasi teredam $\mu$ pada rangkaian RLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi alami $\omega_0 = \frac{1}{\sqrt{LC}}$ (rad/s) dan $f_0 = \frac{1}{2\pi\sqrt{LC}}$ (Hz)</li>
    <li>Kuasi-frekuensi $\mu = \sqrt{\frac{1}{LC} - \left(\frac{R}{2L}\right)^2}$ saat $R < 2\sqrt{L/C}$</li>
    <li>Rangkaian LC ideal ($R = 0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rangkaian LC tanpa hambatan ($R = 0$), osilasi muatan dan arus berlangsung kontinu pada frekuensi alami $\omega_0 = \frac{1}{\sqrt{LC}}$. Adanya hambatan $R$ menurunkan frekuensi osilasi menjadi $\mu < \omega_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\omega_0 = \frac{1}{\sqrt{LC}}$.<br>2. Jika $0 < R < 2\sqrt{L/C}$, hitung $\mu = \sqrt{\omega_0^2 - (R/(2L))^2}$.<br>3. Konversikan ke Hertz dengan $f = \frac{\omega}{2\pi}$ bila diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $L = 0{,}5\text{ H}, R = 6\,\Omega, C = 0{,}02\text{ F}$ ($1/C = 50$): $\omega_0 = \sqrt{100} = 10\text{ rad/s}$, sedangkan $R_{\text{kritis}} = 2\sqrt{25} = 10\,\Omega$. Karena $R = 6 < 10$, $\mu = \sqrt{100 - (6/1)^2} = \sqrt{64} = 8\text{ rad/s}$.<br><strong>Latihan:</strong> Hitung frekuensi $f_0$ (Hz) dari rangkaian LC dengan $L = 0{,}1\text{ H}$ dan $C = 10^{-3}\text{ F}$.<br><strong>Kunci:</strong> $\omega_0 = \frac{1}{\sqrt{10^{-4}}} = 100\text{ rad/s}$, sehingga $f_0 = \frac{100}{2\pi} \approx 15{,}92\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Komponen parasitik nyata (hambatan kawat) diabaikan pada model LC ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Subbab 9B dan 10B pada rangkaian listrik. Sumber: Paul's Online Math Notes, <em>Mechanical Vibrations</em> (bagian analogi RLC).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi satuan mikrofarad ($\mu\text{F} = 10^{-6}\text{ F}$) atau milihenry ($\text{mH} = 10^{-3}\text{ H}$) sebelum menghitung $\frac{1}{\sqrt{LC}}$.</p>

  </details>

  <details>
  <summary><h3>D. Tiga jenis tanggapan rangkaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dan menyelesaikan tanggapan bebas (atau terhadap sumber DC konstan) rangkaian RLC untuk kasus teredam kurang, kritis, dan lebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskriminan listrik $R^2 - \frac{4L}{C}$</li>
    <li>Kasus sumber DC $E(t) = E_0$: muatan tetap $q_{\text{ss}} = C E_0$ dan arus tetap $0$</li>
    <li>Penyelesaian $q(t)$ dan $I(t) = q'(t)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $L r^2 + R r + \frac{1}{C} = 0$, tanda $R^2 - \frac{4L}{C}$ menentukan jenis tanggapan transien: teredam kurang ($R^2 < 4L/C$), kritis ($R^2 = 4L/C$), atau lebih ($R^2 > 4L/C$). Dengan sumber DC $E_0$, kapasitor akhirnya terisi penuh hingga $q_{\text{ss}} = C E_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan persamaan karakteristik $L r^2 + R r + \frac{1}{C} = 0$.<br>2. Bila $E(t) = E_0$ konstan, tambahkan $q_p = C E_0$.<br>3. Terapkan $q(0)$ dan $I(0) = q'(0)$, lalu turunkan $q(t)$ untuk memperoleh $I(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $q'' + 12q' + 100q = 0$ dengan $q(0) = 0{,}1\text{ C}, I(0) = 0$: akar $-6 \pm 8i$, jadi $q(t) = e^{-6t}(0{,}1\cos 8t + 0{,}075\sin 8t)\text{ C}$ dan $I(t) = q'(t) = -1{,}25 e^{-6t}\sin(8t)\text{ A}$.<br><strong>Latihan:</strong> Rangkaian $L = 1\text{ H}, R = 4\,\Omega, C = 0{,}25\text{ F}, E(t) = 12\text{ V}$ memiliki $q(0)=0, I(0)=0$. Tentukan $q(t)$.<br><strong>Kunci:</strong> $q'' + 4q' + 4q = 12 \Rightarrow r = -2$ (kritis) dan $q_p = 3$. Dari $q(0)=c_1+3=0 \Rightarrow c_1=-3$ dan $q'(0)=c_2-2c_1=0 \Rightarrow c_2=-6$, jadi $q(t) = 3 - (3 + 6t)e^{-2t}\text{ C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanggapan terhadap sakelar bertahap atau gelombang kotak tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Paralel listrik dari Bab 10B–10D. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil $q(t)$ sebagai arus, padahal arus adalah $I(t) = q'(t)$.</p>

  </details>

  <details>
  <summary><h3>E. Tanggapan rangkaian terhadap sumber berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus tetap (steady-state current) dan impedansi $Z(\omega)$ untuk sumber AC $E(t) = E_0\cos(\omega t)$ atau $E_0\sin(\omega t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaktansi induktif $\omega L$ dan kapasitif $\frac{1}{\omega C}$</li>
    <li>Impedansi total $Z(\omega) = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}$</li>
    <li>Amplitudo arus tetap $I_{\max} = \frac{E_0}{Z(\omega)}$ dan resonansi arus di $\omega = \frac{1}{\sqrt{LC}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $L I'' + R I' + \frac{1}{C} I = E'(t) = -E_0 \omega \sin(\omega t)$ (saat $E(t) = E_0\cos\omega t$), amplitudo arus tetap adalah $I_{\max}(\omega) = \frac{E_0}{\sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}}$. Arus mencapai maksimum $I_{\max} = \frac{E_0}{R}$ tepat ketika $\omega = \omega_0 = \frac{1}{\sqrt{LC}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung reaktansi bersih $X = \omega L - \frac{1}{\omega C}$.<br>2. Hitung impedansi $Z = \sqrt{R^2 + X^2}$.<br>3. Hitung amplitudo arus $I_{\max} = E_0 / Z$ (atau selesaikan $q_p(t)$ lalu turunkan menjadi $I_{\text{ss}}(t) = q_p'(t)$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $L = 1\text{ H}, R = 6\,\Omega, C = 0{,}01\text{ F}$ ($\frac{1}{C} = 100$) dan $E(t) = 50\cos(10t)\text{ V}$: karena $\omega = 10 = \frac{1}{\sqrt{1(0{,}01)}}$, $X = 10 - 10 = 0$, $Z = 6\,\Omega$, dan amplitudo arus resonansinya $I_{\max} = \frac{50}{6} \approx 8{,}333\text{ A}$.<br><strong>Latihan:</strong> Hitung amplitudo arus tetap $I_{\max}$ untuk $L=2\text{ H}, R=8\,\Omega, C=0{,}05\text{ F}$, dan $E(t) = 40\sin(5t)\text{ V}$.<br><strong>Kunci:</strong> $X = 5(2) - \frac{1}{5(0{,}05)} = 10 - 4 = 6\,\Omega$, $Z = \sqrt{8^2 + 6^2} = 10\,\Omega$, sehingga $I_{\max} = \frac{40}{10} = 4\text{ A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis fasor bilangan kompleks AC penuh termasuk daya reaktif menjadi cakupan bidang teknik elektro (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan resonansi mekanik Bab 11 dengan resonansi arus listrik. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Frequency Response</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan amplitudo muatan $q_{\max}$ untuk arus tanpa mengalikan $\omega$, atau lupa membedakan bahwa resonansi arus terjadi tepat di $\omega = \omega_0$ sedangkan resonansi muatan di $\omega < \omega_0$.</p>

  </details>

  <details>
  <summary><h3>F. Memindahkan hasil antara dua model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan satu soal mekanis yang sudah diselesaikan menjadi soal rangkaian RLC ekuivalen (dan sebaliknya) beserta tafsir fisik hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur translasi parameter $(m, c, k, F_0) \leftrightarrow (L, R, 1/C, E_0)$</li>
    <li>Konsistensi dimensi dan satuan SI</li>
    <li>Interpretasi fisis overshoot tegangan kapasitor vs simpangan pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil analitik pada satu model berlaku identik pada model padanannya asalkan koefisien dan syarat awal dipetakan konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan dalam bentuk standar $a y'' + b y' + c y = g(t)$.<br>2. Petakan $a, b, c, g(t)$ ke domain tujuan.<br>3. Salin bentuk solusi $y(t) \to q(t)$ dan tafsirkan besaran turunannya ($y' \to I$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Soal mekanis $2y'' + 8y' + 20y = 24$, $y(0)=0, y'(0)=0$ langsung ekuivalen dengan rangkaian $L=2\text{ H}, R=8\,\Omega, C=0{,}05\text{ F}, E_0=24\text{ V}$ pada kondisi awal mati ($q(0)=0, I(0)=0$).<br><strong>Latihan:</strong> Ubah rangkaian $0{,}5 q'' + 3 q' + 12{,}5 q = 15\cos(5t)$ menjadi sistem pegas-massa setara dan cek apakah terjadi resonansi murni.<br><strong>Kunci:</strong> Ekuivalen dengan $m=0{,}5\text{ kg}, c=3\text{ N}\cdot\text{s/m}, k=12{,}5\text{ N/m}, F(t)=15\cos(5t)$. Karena $c = 3 > 0$, tidak terjadi resonansi murni (amplitudo tetap berhingga).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 sebelum memasuki analisis kestabilan umum di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mensintesis Bab 9–12 sebagai satu kesatuan struktur matematika. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua model yang koefisiennya belum dinormalisasi atau salah menyamakan $y'$ dengan muatan $q$ alih-alih arus $I$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kestabilan dan Perilaku Jangka Panjang Solusi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas kestabilan PDB linear homogen dan tak homogen berkoefisien konstanta berdasarkan letak akar karakteristik di bidang kompleks. Kestabilan Lyapunov untuk sistem tak linear dibahas di cabang Persamaan Diferensial.</p>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan kestabilan asimtotik, kestabilan netral, dan ketidakstabilan, serta mengenalkan syarat koefisien (Routh-Hurwitz sederhana) untuk orde dua dan tiga.</p>

  <details>
  <summary><h3>A. Tiga kemungkinan perilaku jangka panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan solusi homogen menjadi tiga rezim: menuju nol (stabil asimtotik), tetap berbatas tanpa menuju nol (stabil netral), atau tak berbatas (tak stabil).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi stabil asimtotik ($y(t) \to 0$ untuk semua syarat awal)</li>
    <li>Definisi stabil netral ($|y(t)| \le M$ namun tidak menuju $0$)</li>
    <li>Definisi tak stabil ($\limsup |y(t)| = \infty$ untuk suatu syarat awal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan bagian real akar karakteristik $\operatorname{Re}(r_k)$, perilaku jangka panjang $t \to \infty$ terbagi menjadi: (1) stabil asimtotik jika semua $\operatorname{Re}(r_k) < 0$; (2) stabil netral jika $\max \operatorname{Re}(r_k) = 0$ dan seluruh akar berbagian real nol bermultiplisitas $1$; (3) tak stabil jika ada $\operatorname{Re}(r_k) > 0$ atau ada $\operatorname{Re}(r_k) = 0$ bermultiplisitas $\ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari semua akar karakteristik $r_1, \dots, r_n$.<br>2. Periksa $\max_k \operatorname{Re}(r_k)$ dan multiplisitas akar dengan $\operatorname{Re}(r_k) = 0$.<br>3. Tetapkan klasifikasi kestabilannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $y'' + 4y = 0$ memiliki akar $\pm 2i$ (multiplisitas 1) $\Rightarrow$ stabil netral. Sebaliknya $(r^2+4)^2 = 0$ memiliki $\pm 2i$ (multiplisitas 2) $\Rightarrow$ tak stabil karena suku $t\cos 2t$.<br><strong>Latihan:</strong> Klasifikasikan kestabilan dari $y''' + 2y'' + y' = 0$.<br><strong>Kunci:</strong> $r(r+1)^2 = 0$ memberi $r=0$ (multiplisitas 1) dan $r=-1$ (multiplisitas 2). Karena $\max \operatorname{Re}(r) = 0$ berakar tunggal, sistem stabil netral ($y(t) \to c_1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk PDB linear koefisien konstanta; sistem tak linear tidak dapat diklasifikasikan hanya dengan akar konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Subbab 2D dan 4E menjadi kerangka kestabilan formal. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Characteristic Equation</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira akar $r = 0$ selalu menyebabkan ketidakstabilan, padahal akar tunggal $r = 0$ (dengan akar lain negatif) hanya membuat $y(t) \to c_1$ yang berbatas.</p>

  </details>

  <details>
  <summary><h3>B. Kestabilan asimtotik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan syarat kestabilan asimtotik dan menjelaskan dampaknya pada ketahanan sistem terhadap gangguan awal serta kestabilan tanggapan tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $\operatorname{Re}(r_k) < 0$ untuk seluruh $k$</li>
    <li>Hilangnya pengaruh syarat awal saat $t \to \infty$</li>
    <li>Laju konvergensi ditentukan oleh $\sigma = -\max_k \operatorname{Re}(r_k) > 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem linear $L[y] = 0$ stabil asimtotik jika dan hanya jika seluruh akar karakteristik terletak di setengah bidang kiri terbuka ($\operatorname{Re}(r_k) < 0$). Pada kondisi ini, dua solusi dari $L[y] = g(t)$ dengan syarat awal berbeda akan saling mendekati saat $t \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan $\operatorname{Re}(r_k) < 0$ untuk semua $k$.<br>2. Tentukan akar paling kanan $\alpha_{\max} = \max_k \operatorname{Re}(r_k) < 0$.<br>3. Perkirakan skala waktu peluruhan $\tau \approx \frac{1}{|\alpha_{\max}|}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 5y' + 6y = 0$, akar $r = -2, -3$ keduanya negatif sehingga stabil asimtotik dengan skala waktu dominan $\tau = \frac{1}{2} = 0{,}5\text{ s}$.<br><strong>Latihan:</strong> Tentukan apakah $y''' + 4y'' + 5y' + 2y = 0$ stabil asimtotik.<br><strong>Kunci:</strong> $(r+1)^2(r+2) = 0 \Rightarrow r = -1, -1, -2$; seluruh akar negatif sehingga stabil asimtotik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kestabilan input-terbatas output-terbatas (BIBO) secara umum di luar gaya periodik atau konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat dasar rancangan sistem teknik di Bab 14. Sumber: Trench, <em>Elementary Differential Equations</em>, §5.2 & §9.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira akar real berulang $r = -1$ tidak stabil karena ada faktor $t e^{-t}$; kenyataannya $t e^{-t} \to 0$.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakstabilan dan akar positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber ketidakstabilan dari akar $\operatorname{Re}(r_k) > 0$ maupun akar imajiner berulang, serta memberi contoh fisiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan eksponensial $e^{\alpha t}$ saat $\alpha > 0$</li>
    <li>Pertumbuhan polinomial $t^{m-1}\cos(\beta t)$ saat $\alpha = 0, m \ge 2$</li>
    <li>Contoh: redaman negatif (flutter/self-excited oscillation)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan satu saja akar dengan $\operatorname{Re}(r_k) > 0$ membuat hampir semua solusi tumbuh tak terbatas, meskipun akar-akar lainnya sangat negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada akar bernilai positif atau berbagian real positif.<br>2. Jika tidak ada, periksa apakah ada akar $\operatorname{Re}(r) = 0$ dengan multiplisitas $\ge 2$.<br>3. Jika salah satu terpenuhi, nyatakan sistem tak stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $y'' - 2y' + 5y = 0$ (redaman negatif $c = -2$), akar $r = 1 \pm 2i$ memberi $y(t) = e^t(c_1\cos 2t + c_2\sin 2t)$ yang berosilasi dengan amplitudo meledak secara eksponensial.<br><strong>Latihan:</strong> Tentukan untuk nilai konstanta $a$ berapa persamaan $y'' + a y' + 4y = 0$ menjadi tak stabil.<br><strong>Kunci:</strong> Untuk $a < 0$, jumlah akar $r_1 + r_2 = -a > 0$ sehingga minimal satu akar memiliki $\operatorname{Re}(r) > 0$ (tak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Kestabilan struktural dan bifurkasi tak linear di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap Subbab 13B. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Characteristic Equation</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem stabil hanya karena bagian real salah satu akarnya negatif, padahal akar lainnya positif.</p>

  </details>

  <details>
  <summary><h3>D. Kasus batas: akar berbagian real nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kasus batas yang tetap berbatas (stabil netral) dan yang tumbuh tak terbatas (tak stabil) ketika $\max \operatorname{Re}(r_k) = 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar $r = 0$ tunggal vs berulang ($y = c_1 + c_2 t$)</li>
    <li>Akar $\pm i\beta$ tunggal vs berulang ($t\cos \beta t$)</li>
    <li>Sensitivitas kasus batas terhadap gangguan parameter kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di garis $\operatorname{Re}(r) = 0$, sistem sangat sensitif: akar tunggal menghasilkan solusi berbatas ($1$, $\cos \beta t$, $\sin \beta t$), sedangkan akar berulang menghasilkan faktor $t$ yang menumbuhkan solusi tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh akar pada sumbu imajiner ($\operatorname{Re}(r) = 0$).<br>2. Hitung multiplisitas masing-masing.<br>3. Multiplisitas $1$ untuk semua (dan $\operatorname{Re} < 0$ sisanya) $\Rightarrow$ stabil netral; multiplisitas $\ge 2$ $\Rightarrow$ tak stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $y'' = 0$ ($r = 0$ ganda) memberi $y(t) = c_1 + c_2 t$ yang tak stabil bila $c_2 \neq 0$, sedangkan $y'' + y' = 0$ ($r = 0, -1$) memberi $y(t) = c_1 + c_2 e^{-t}$ yang stabil netral.<br><strong>Latihan:</strong> Tentukan apakah $y^{(4)} + 4y'' = 0$ stabil netral atau tak stabil.<br><strong>Kunci:</strong> $r^2(r^2+4) = 0$ memiliki $r = 0$ bermultiplisitas $2$, sehingga menghasilkan suku $c_2 t$ (tak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan perilaku akibat perturbasi parameter kecil dibahas pada kestabilan sistem di Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum klasifikasi Subbab 13A. Sumber: Trench, <em>Elementary Differential Equations</em>, §9.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua persamaan tanpa akar positif pasti stabil netral, padahal akar ganda $r=0$ atau $\pm i\beta$ menyebabkan pertumbuhan linear terhadap $t$.</p>

  </details>

  <details>
  <summary><h3>E. Membaca kestabilan dari koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kestabilan asimtotik orde dua dan orde tiga langsung dari tanda koefisien tanpa memfaktorkan polinomial karakteristik (kriteria Routh-Hurwitz dasar).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde dua $ay'' + by' + cy = 0$ ($a>0$): stabil asimtotik $\iff b > 0$ dan $c > 0$</li>
    <li>Orde tiga $y''' + a_2 y'' + a_1 y' + a_0 y = 0$: stabil asimtotik $\iff a_2 > 0, a_1 > 0, a_0 > 0$ dan $a_2 a_1 > a_0$</li>
    <li>Pengecekan cepat koefisien bernilai nol atau negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polinomial monik orde dua $r^2 + a_1 r + a_0 = 0$, syarat perlu dan cukup kedua akar berbagian real negatif adalah $a_1 > 0$ dan $a_0 > 0$. Untuk orde tiga $r^3 + a_2 r^2 + a_1 r + a_0 = 0$, syarat perlu dan cukupnya adalah $a_2 > 0, a_0 > 0$, dan $a_2 a_1 > a_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi koefisien turunan tertinggi menjadi $+1$.<br>2. Periksa apakah semua koefisien positif; jika ada yang $\le 0$, pasti tidak stabil asimtotik.<br>3. Untuk orde tiga, uji ketaksamaan $a_2 a_1 > a_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y''' + 2y'' + 3y' + 10y = 0$, semua koefisien positif tetapi $a_2 a_1 = 2(3) = 6 < a_0 = 10$, sehingga pasti ada akar berbagian real positif (tak stabil). Memang $(r+2)(r^2+5)=0$? Tidak, $(r+2)$ memberi $8-8+6+10 \neq 0$, namun oleh Routh-Hurwitz ada sepasang akar dengan $\operatorname{Re}(r) > 0$.<br><strong>Latihan:</strong> Tentukan rentang $k > 0$ agar $y''' + 3y'' + 4y' + k y = 0$ stabil asimtotik.<br><strong>Kunci:</strong> Syarat $a_2 > 0, k > 0$, dan $a_2 a_1 > a_0 \Rightarrow 3(4) > k \Rightarrow 0 < k < 12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria Routh-Hurwitz orde empat ke atas hanya disebut sebagai perluasan dan tidak diturunkan lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi alat diagnosa cepat sebelum memfaktorkan persamaan orde tiga di Bab 14 dan Bab 18. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Characteristic Equation</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh koefisien positif pada orde tiga sudah cukup menjamin kestabilan, padahal tetap bisa tak stabil jika $a_2 a_1 \le a_0$.</p>

  </details>

  <details>
  <summary><h3>F. Kestabilan pada model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep kestabilan pada sistem fisik nyata (pegas-massa, RLC, dan kontrol proporsional-derivatif sederhana).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna fisik $m, c, k > 0$ dan $L, R, C > 0$ menjamin kestabilan asimtotik</li>
    <li>Pengaruh penguatan balik (feedback) negatif vs positif</li>
    <li>Tanggapan tetap terikat bila sistem homogen stabil asimtotik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem pasif ($m, c, k > 0$ atau $L, R, C > 0$) otomatis memenuhi $a_1 > 0, a_0 > 0$ sehingga selalu stabil asimtotik. Ketidakstabilan muncul bila terdapat sumber energi aktif yang bertindak sebagai redaman negatif ($c_{\text{efektif}} < 0$) atau kekakuan negatif ($k_{\text{efektif}} < 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis PDB model terapan dan identifikasi koefisien efektif.<br>2. Terapkan syarat kestabilan Subbab 13E terhadap parameter fisik/kontrol.<br>3. Tafsirkan batas parameter aman bagi operasi sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem kendali posisi $y'' + (2 - K)y' + 9y = 0$ stabil asimtotik hanya jika $2 - K > 0 \Rightarrow K < 2$.<br><strong>Latihan:</strong> Tentukan syarat parameter $K$ agar $y''' + 5y'' + 6y' + K y = 0$ stabil asimtotik.<br><strong>Kunci:</strong> Harus $K > 0$ dan $5(6) > K \Rightarrow 0 < K < 30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kendali umpan balik multi-simpal dan diagram Nyquist termasuk bidang rekayasa sistem lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar ke aplikasi teknik Bab 14. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat batas bawah $K > 0$ sehingga mengizinkan $K \le 0$ yang menghasilkan akar positif atau nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Teknik: Sistem Mekanis dan Struktural</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas aplikasi PDB orde dua hingga orde empat pada perancangan teknik dasar (suspensi, balok Euler-Bernoulli). Analisis elemen hingga (FEA) dan dinamika struktur non-linear berada di luar cakupan.</p>

<p><strong>Catatan:</strong> Bab ini menjembatani teori PDB orde tinggi ke praktik perancangan teknik: menerjemahkan spesifikasi menjadi parameter, memilih redaman, memodelkan lendutan balok orde empat, dan memverifikasi model terhadap data.</p>

  <details>
  <summary><h3>A. Dari spesifikasi menjadi model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan spesifikasi teknik (frekuensi kerja, batas simpangan statis, waktu redaman) menjadi nilai parameter $m, c, k$ dan PDB-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan $k$ dari defleksi statis atau frekuensi target</li>
    <li>Penentuan $c$ dari rasio redaman $\zeta$ atau waktu tuntas $t_s$</li>
    <li>Penyusunan MNA dari skenario beban kejut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam perancangan mekanis, spesifikasi sering dinyatakan melalui frekuensi alami $f_0$ ($\omega_0 = 2\pi f_0$), rasio redaman $\zeta = \frac{c}{2\sqrt{mk}}$, dan perpindahan awal. Dari sana parameter PDB dihitung secara mundur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan seluruh spesifikasi ke satuan SI dasar.<br>2. Hitung $k = m \omega_0^2$ dari target frekuensi alami atau $k = F_{\text{statis}}/\delta_{\text{statis}}$.<br>3. Hitung $c = 2\zeta\sqrt{mk}$ dari target rasio redaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk instrumen bermassa $m = 2\text{ kg}$ dengan target $f_0 = \frac{5}{\pi}\text{ Hz}$ ($\omega_0 = 10\text{ rad/s}$) dan $\zeta = 0{,}5$: diperoleh $k = 2(10^2) = 200\text{ N/m}$ dan $c = 2(0{,}5)\sqrt{2(200)} = 20\text{ N}\cdot\text{s/m}$, sehingga PDB-nya $2y'' + 20y' + 200y = 0$.<br><strong>Latihan:</strong> Tentukan $k$ dan $c$ untuk massa $4\text{ kg}$ agar memiliki $\omega_0 = 5\text{ rad/s}$ dan teredam kritis ($\zeta = 1$).<br><strong>Kunci:</strong> $k = 4(25) = 100\text{ N/m}$ dan $c = 2(1)\sqrt{4(100)} = 40\text{ N}\cdot\text{s/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan model satu derajat kebebasan (SDOF); sistem multi-massa dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah alur Bab 9–10 dari analisis menjadi sintesis desain. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Applications</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan frekuensi $f_0$ (Hz) langsung sebagai $\omega_0$ (rad/s) tanpa faktor $2\pi$.</p>

  </details>

  <details>
  <summary><h3>B. Memilih redaman untuk perancangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kompromi (trade-off) pemilihan rasio redaman $\zeta$ antara kecepatan respons, overshoot, dan peredaman getaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Overshoot pada $\zeta < 1$ vs kelambatan pada $\zeta > 1$</li>
    <li>Estimasi waktu tuntas (settling time) $t_s \approx \frac{4}{\zeta \omega_0}$ untuk $\zeta < 1$</li>
    <li>Kriteria suspensi kendaraan ($\zeta \approx 0{,}2\text{--}0{,}4$) vs instrumen ukur ($\zeta \approx 0{,}7\text{--}1{,}0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Redaman kritis ($\zeta = 1$) menghilangkan overshoot namun sedikit lebih lambat mencapai batas toleransi kecil dibanding sistem sedikit teredam kurang ($\zeta \approx 0{,}7$) yang mengizinkan overshoot $< 5\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung laju peluruhan amplop $\sigma = \zeta \omega_0 = \frac{c}{2m}$.<br>2. Perkirakan waktu agar amplop turun ke $e^{-4} \approx 1{,}8\%$ dengan $t_s \approx \frac{4}{\sigma}$.<br>3. Pilih $\zeta$ sesuai toleransi overshoot aplikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari instrumen Subbab 14A ($\omega_0 = 10, \zeta = 0{,}5$), laju peluruhan $\sigma = 5\text{ s}^{-1}$ sehingga perkiraan waktu tuntas $t_s \approx \frac{4}{5} = 0{,}8\text{ s}$.<br><strong>Latihan:</strong> Jika massa $1\text{ kg}$, $k = 100\text{ N/m}$, dan diinginkan amplop $e^{-\frac{c}{2m}t}$ menyusut menjadi $e^{-4}$ dalam $t = 1\text{ s}$, berapa nilai $c$ yang diperlukan?<br><strong>Kunci:</strong> $\frac{c}{2(1)}(1) = 4 \Rightarrow c = 8\text{ N}\cdot\text{s/m}$ ($\zeta = 0{,}4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis domain frekuensi penuh untuk isolator getaran berada di bidang teknik mesin (Bidang 02).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam perbandingan Subbab 10E ke keputusan teknik nyata. Sumber: Trench, <em>Elementary Differential Equations</em>, §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $\zeta$ sangat besar dengan harapan getaran cepat hilang, padahal akar lambat $r_1$ justru memperpanjang waktu tuntas.</p>

  </details>

  <details>
  <summary><h3>C. Balok dan lendutan sebagai persamaan orde empat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan lendutan statis balok Euler-Bernoulli $EI y^{(4)} = q(x)$ dan menyelesaikannya dengan integrasi beruntun serta syarat batas tumpuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan lentur balok $EI \frac{d^4 y}{dx^4} = q(x)$</li>
    <li>Makna fisis turunan: $y$ (lendutan), $y'$ (kemiringan), $EI y''$ (momen lentur), $EI y'''$ (gaya geser)</li>
    <li>Syarat batas jepit ($y=0, y'=0$), sendi ($y=0, y''=0$), dan bebas ($y''=0, y'''=0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada teori balok Euler-Bernoulli berpenampang seragam ($EI$ konstan) dengan beban terdistribusi $q(x)$, lendutan $y(x)$ memenuhi PDB linear orde empat $EI y^{(4)} = q(x)$. Empat konstanta integrasi ditentukan oleh dua syarat batas di masing-masing ujung balok ($x = 0$ dan $x = L$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Integralkan $EI y^{(4)} = q(x)$ empat kali terhadap $x$ untuk memperoleh $y(x)$ dengan $c_1, c_2, c_3, c_4$.<br>2. Tuliskan empat syarat batas sesuai jenis tumpuan di $x = 0$ dan $x = L$.<br>3. Selesaikan keempat konstanta dan hitung lendutan maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Balok kantilever panjang $L$ (terjepit di $x=0$: $y(0)=0, y'(0)=0$; bebas di $x=L$: $y''(L)=0, y'''(L)=0$) menahan beban merata $q(x) = q_0$. Integrasi memberi $EI y''' = q_0 x + c_1 \Rightarrow c_1 = -q_0 L$; $EI y'' = \frac{1}{2}q_0 x^2 - q_0 L x + c_2 \Rightarrow c_2 = \frac{1}{2}q_0 L^2$; dan $y(0)=y'(0)=0$ memberi $c_3=c_4=0$. Jadi $y(x) = \frac{q_0 x^2}{24 EI}(x^2 - 4Lx + 6L^2)$ dengan lendutan ujung $y(L) = \frac{q_0 L^4}{8 EI}$.<br><strong>Latihan:</strong> Tentukan keempat syarat batas untuk balok bertumpuan sederhana (sendi-rol) di $x = 0$ dan $x = L$.<br><strong>Kunci:</strong> $y(0) = 0, y''(0) = 0, y(L) = 0, y''(L) = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas balok statis linear berdefleksi kecil dengan $EI$ konstan; tekuk kolom (buckling) dan analisis struktur lanjut termasuk Bidang 10 (Teknik Sipil).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan PDB orde empat (Bab 4) pada masalah nilai batas struktural. Sumber: Trench, <em>Elementary Differential Equations</em>, §9.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $y'(L) = 0$ pada ujung bebas balok kantilever, padahal ujung bebas memiliki kemiringan tak nol dan syaratnya adalah momen dan geser nol ($y''(L) = y'''(L) = 0$).</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil model bagi keputusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah solusi model memenuhi ambang batas desain teknik (faktor keamanan lendutan, batas percepatan, atau penghindaran pita resonansi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi kriteria batas: $|y_{\max}| \le y_{\text{izin}}$</li>
    <li>Pita larangan frekuensi operasi $|\omega - \omega_0| > \Delta\omega$</li>
    <li>Analisis sensitivitas perubahan beban terhadap output</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil analitik PDB bukan sekadar rumus akhir, melainkan dasar keputusan kelayakan: apakah lendutan maksimum balok melampaui $L/360$, atau apakah frekuensi putaran mesin terlalu dekat dengan $\omega_0$ struktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai ekstrem $|y_{\max}|$ atau $R(\omega_{\text{operasi}})$ dari solusi PDB.<br>2. Bandingkan dengan batas izin desain.<br>3. Jika melanggar, tentukan parameter mana ($k, c, EI$) yang paling efektif diubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika balok kantilever Subbab 14C memiliki $L = 2\text{ m}, q_0 = 300\text{ N/m}, EI = 1{,}2 \times 10^5\text{ N}\cdot\text{m}^2$, maka $y(L) = \frac{300(16)}{8(1{,}2 \times 10^5)} = 0{,}005\text{ m} = 5\text{ mm}$. Jika batas izin $L/300 = 6{,}67\text{ mm}$, desain dinyatakan aman.<br><strong>Latihan:</strong> Sebuah mesin bekerja pada $\omega = 10\text{ rad/s}$ di atas dudukan $m = 5\text{ kg}, k = 500\text{ N/m}, c = 5\text{ N}\cdot\text{s/m}$. Mengapa desain ini berbahaya, dan ke arah mana $k$ sebaiknya diubah?<br><strong>Kunci:</strong> $\omega_0 = \sqrt{500/5} = 10\text{ rad/s} = \omega$ dengan redaman kecil ($\zeta = 0{,}05$), memicu resonansi besar. Kekakuan $k$ harus dijauhkan (misalnya dinaikkan drastis atau diturunkan agar $\omega_0 \ll \omega$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar kode bangunan spesifik (SNI/Eurocode), hanya prinsip matematis batas izin.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil kuantitatif Bab 11 dan 14C ke pengambilan keputusan rekayasa. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $y(t)$ rata-rata alih-alih nilai puncak ekstrem $|y_{\max}|$ saat memeriksa batas keamanan.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi model terhadap data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan prediksi solusi PDB dengan data pengukuran (periode terukur, rasio dua puncak berurutan) untuk mengkalibrasi atau menguji asumsi model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi $\omega_0$ atau $\mu$ dari periode ukur $T_{\text{ukur}}$</li>
    <li>Estimasi $c$ dari rasio penyusutan dua puncak berurutan $\frac{y(t_1)}{y(t_1 + T_d)} = e^{\frac{c}{2m} T_d}$</li>
    <li>Deteksi penyimpangan non-linearitas atau redaman kering</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari pengamatan getaran bebas teredam, rasio dua puncak berurutan yang berjarak satu kuasi-periode $T_d$ bersifat konstan: $\frac{y(t_1)}{y(t_1 + T_d)} = e^{\frac{c}{2m}T_d}$. Jika data menunjukkan selisih amplitudo menyusut secara linear (bukan eksponensial), model redaman viskos tidak memadai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur kuasi-periode $T_d$ dan dua amplitudo puncak berurutan $y_1, y_2$.<br>2. Hitung $\delta_{\text{log}} = \ln(y_1 / y_2)$ dan koefisien redaman $\frac{c}{2m} = \frac{\delta_{\text{log}}}{T_d}$.<br>3. Uji apakah puncak ketiga mengikuti rasio yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Massa $m = 2\text{ kg}$ berosilasi dengan $T_d = 0{,}5\text{ s}$, puncak pertama $10\text{ cm}$ dan puncak kedua $3{,}68\text{ cm}$ ($e^{-1}$). Maka $\ln(10/3{,}68) \approx 1{,}00$, sehingga $\frac{c}{2(2)} = \frac{1{,}00}{0{,}5} = 2 \Rightarrow c \approx 8\text{ N}\cdot\text{s/m}$.<br><strong>Latihan:</strong> Dalam suatu uji getaran teredam dengan $m = 1\text{ kg}$ dan $T_d = 2\text{ s}$, puncak pertama $8\text{ cm}$ dan puncak kedua $4\text{ cm}$. Perkirakan nilai $c$.<br><strong>Kunci:</strong> $\frac{c}{2(1)} = \frac{\ln(8/4)}{2} = \frac{\ln 2}{2} \Rightarrow c = \ln 2 \approx 0{,}693\text{ N}\cdot\text{s/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode regresi kuadrat terkecil penuh untuk derau pengukuran dibahas dalam statistika/komputasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Subbab 10B dengan validasi empiris. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Damped Oscillators</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma basis 10 ($\log_{10}$) alih-alih logaritma natural ($\ln$) saat menghitung eksponen peluruhan $e^{\alpha T_d}$.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun laporan singkat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hasil pemodelan PDB orde tinggi secara terstruktur: asumsi, persamaan, solusi, uji verifikasi, dan rekomendasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima komponen laporan teknis: formulasi, solusi analitik, parameter kunci, uji batas, kesimpulan</li>
    <li>Kejelasan satuan dan domain keberlakuan</li>
    <li>Pernyataan asumsi penyederhanaan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan teknis pemodelan PDB orde tinggi harus menyajikan persamaan lengkap dengan satuan, memisahkan $y_h$ dan $y_p$, mencantumkan verifikasi syarat awal/batas, serta menyatakan batasan asumsi (linearitas, koefisien konstan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan model PDB beserta definisi peubah dan satuannya.<br>2. Sajikan solusi homogen, khusus, dan solusi MNA/MNB.<br>3. Laporkan metrik kunci ($\omega_0, \zeta, R_{\max}, y_{\max}$) beserta hasil substitusi cek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ringkasan model pegas-peredam: 'Model $2y'' + 8y' + 40y = 0$ ($y(0)=0{,}1\text{ m}, y'(0)=0$) memiliki akar $-2 \pm 4i$ (teredam kurang, $\zeta \approx 0{,}447$, $T_d = \frac{\pi}{2}\text{ s}$) dengan solusi $y(t) = e^{-2t}(0{,}1\cos 4t + 0{,}05\sin 4t)\text{ m}$; lolos uji $y(0)=0{,}1$ dan $y'(0)=0$.'<br><strong>Latihan:</strong> Susun pernyataan kesimpulan terverifikasi untuk model balok Subbab 14D ($y_{\max} = 5\text{ mm}$, batas izin $6{,}67\text{ mm}$).<br><strong>Kunci:</strong> 'Berdasarkan model Euler-Bernoulli $EI y^{(4)} = 300$, lendutan ujung maksimum balok adalah $5\text{ mm}$ ($25\%$ di bawah batas izin $6{,}67\text{ mm}$), sehingga struktur memenuhi syarat kekakuan statis dalam rezim elastis linear.'</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum masuk ke diagnosis kesalahan umum di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan standar pelaporan yang dipakai kembali pada Bab 20 (Studi Kasus). Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan rumus simbolik akhir tanpa mencantumkan satuan, syarat awal yang dipakai, atau hasil pemeriksaan batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum PDB Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini memfokuskan diri pada enam jebakan paling sering muncul dalam penyelesaian PDB linear orde tinggi serta cara diagnosis cepatnya; tidak membahas galat pembulatan numerik (yang merupakan materi komputasi numerik).</p>

<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan khas pada akar kompleks, tumpang tindih solusi khusus, penerapan syarat awal, jumlah konstanta, bentuk Euler-Cauchy, dan pembacaan kestabilan.</p>

  <details>
  <summary><h3>A. Menulis akar kompleks secara keliru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan penulisan solusi real dari akar kompleks $r = \alpha \pm i\beta$ (seperti membiarkan $i$, menukar $\alpha$ dan $\beta$, atau memakai $\cos(\alpha t)$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan tepat bagian real $\alpha$ (eksponen) dan imajiner $\beta$ (argumen trigonometri)</li>
    <li>Penghapusan satuan imajiner $i$ dari basis solusi real</li>
    <li>Contoh tandingan untuk $r = -2 \pm 3i$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $r = \alpha \pm i\beta$ ($\beta > 0$), faktor $e^{\alpha t}$ selalu menempel di luar tanda kurung dan $\beta$ berada di dalam $\cos(\beta t), \sin(\beta t)$. Satuan $i$ tidak pernah muncul dalam solusi umum real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan $\alpha = \operatorname{Re}(r)$ dan $\beta = |\operatorname{Im}(r)| > 0$.<br>2. Periksa bahwa eksponen hanya memuat $\alpha t$ dan fungsi trigonometri hanya memuat $\beta t$.<br>3. Substitusikan salah satu suku, misalnya $e^{\alpha t}\cos(\beta t)$, ke PDB homogen untuk verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 4y' + 13y = 0$ ($r = -2 \pm 3i$), penulisan keliru $e^{-2it}(c_1\cos 3t + c_2\sin 3t)$ atau $e^{3t}(c_1\cos 2t + c_2\sin 2t)$ harus diperbaiki menjadi $e^{-2t}(c_1\cos 3t + c_2\sin 3t)$.<br><strong>Latihan:</strong> Temukan dan perbaiki kesalahan pada solusi yang diklaim untuk $y'' - 6y' + 10y = 0$: $y(t) = e^{3t}(c_1\cos(i t) + c_2\sin(i t))$.<br><strong>Kunci:</strong> Akar $r = 3 \pm i$ memiliki $\alpha = 3, \beta = 1$; satuan $i$ tidak boleh masuk ke argumen trigonometri, sehingga bentuk benarnya $y(t) = e^{3t}(c_1\cos t + c_2\sin t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk solusi bernilai real; representasi fasor kompleks digunakan hanya sebagai alat bantu perantara.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ulang materi Bab 3A–3D. Sumber: Paul's Online Math Notes, <em>Complex Roots</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil $\beta = -3$ lalu menulis $\sin(-3t)$ atau membiarkan $\pm i$ pada eksponen $e^{(-2+3i)t}$ sebagai solusi akhir real.</p>

  </details>

  <details>
  <summary><h3>B. Solusi khusus yang tumpang tindih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kegagalan sistem persamaan koefisien tak tentu akibat $y_p$ tumpang tindih dengan $y_h$ serta memperbaikinya dengan faktor $t^s$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala tumpang tindih: ruas kiri menghasilkan $0 = C \neq 0$</li>
    <li>Kewajiban menyelesaikan $y_h$ terlebih dahulu sebelum menebak $y_p$</li>
    <li>Penentuan multiplisitas $s$ yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika suku pada tebakan $y_p$ sudah menjadi solusi persamaan homogen ($L[y_p] = 0$), substitusi menghasilkan persamaan mustahil $0 = g(t)$. Mengalikan tebakan dengan $t^s$ (di mana $s$ adalah multiplisitas akar karakteristik terkait) mengatasi kebuntuan ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu cari akar karakteristik dari $L[y] = 0$ sebelum menulis $y_p$.<br>2. Cocokkan eksponen/frekuensi $g(t)$ dengan akar karakteristik.<br>3. Kalikan blok tebakan yang cocok dengan $t^s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $y'' - 4y = 12e^{2t}$, tebakan $A e^{2t}$ memberi $(4-4)A e^{2t} = 0 \neq 12e^{2t}$. Karena $r=2$ berakar tunggal ($s=1$), ubah tebakan menjadi $y_p = A t e^{2t}$ yang menghasilkan $4A e^{2t} = 12e^{2t} \Rightarrow y_p = 3t e^{2t}$.<br><strong>Latihan:</strong> Perbaiki tebakan keliru $y_p = A\cos t + B\sin t$ untuk $y'' + y = 4\cos t$ dan hitung $y_p(t)$ yang benar.<br><strong>Kunci:</strong> Karena $\pm i$ akar karakteristik ($s=1$), pakai $y_p = t(A\cos t + B\sin t)$, diperoleh $-2A\sin t + 2B\cos t = 4\cos t \Rightarrow B = 2, A = 0$, jadi $y_p(t) = 2t\sin t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada metode koefisien tak tentu; variasi parameter tidak memerlukan pengecekan tumpang tindih manual.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ulang Bab 5C dan Bab 6C. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan suku $\cos t$ dengan $t$ tanpa mengalikan suku $\sin t$ dalam pasangan trigonometri.</p>

  </details>

  <details>
  <summary><h3>C. Menerapkan syarat awal pada solusi yang salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesalahan akibat menerapkan syarat awal pada $y_h(t)$ saja sebelum menambahkan $y_p(t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan wajib: $y = y_h + y_p$ dulu, baru syarat awal</li>
    <li>Selisih nilai $y_p(t_0)$ dan $y_p'(t_0)$ yang terabaikan</li>
    <li>Uji substitusi akhir pada $y(t_0)$ dan $y'(t_0)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $y(t_0) = y_h(t_0) + y_p(t_0)$ dan $y'(t_0) = y_h'(t_0) + y_p'(t_0)$, menetapkan $c_1, c_2$ dari $y_h(t_0) = y_0$ hanya benar jika kebetulan $y_p(t_0) = y_p'(t_0) = 0$. Secara umum, kedua syarat awal wajib diterapkan pada solusi lengkap $y(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis $y(t) = y_h(t) + y_p(t)$ lengkap beserta koefisien $y_p$ yang sudah bernilai angka.<br>2. Turunkan $y(t)$ menjadi $y'(t) = y_h'(t) + y_p'(t)$.<br>3. Selesaikan sistem untuk $c_1, c_2$, lalu cek ulang $y(t_0)$ dan $y'(t_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + y = 5$, $y(0) = 2, y'(0) = 0$: cara salah ($y_h(0)=2$) memberi $y = 2\cos t + 5$ sehingga $y(0) = 7 \neq 2$. Cara benar: $c_1\cos 0 + 5 = 2 \Rightarrow c_1 = -3$, sehingga $y(t) = -3\cos t + 5$.<br><strong>Latihan:</strong> Diketahui $y_h = c_1 e^{-t} + c_2 e^{-2t}$ dan $y_p = 3e^t$. Tentukan solusi yang memenuhi $y(0) = 4, y'(0) = 1$.<br><strong>Kunci:</strong> $c_1 + c_2 + 3 = 4 \Rightarrow c_1 + c_2 = 1$, dan $-c_1 - 2c_2 + 3 = 1 \Rightarrow -c_1 - 2c_2 = -2$. Diperoleh $c_2 = 1, c_1 = 0$, jadi $y(t) = e^{-2t} + 3e^t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan ini tidak terjadi pada persamaan homogen karena $y_p \equiv 0$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ulang Bab 1E dan Bab 5D. Sumber: Paul's Online Math Notes, <em>Undetermined Coefficients</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan hanya $y_h(t)$ saat mencari $y'(0)$ dan melupakan kontribusi $y_p'(0)$.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan jumlah konstanta yang diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi solusi umum yang kurang konstanta (terutama pada akar berulang atau orde $\ge 3$) maupun kelebihan konstanta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian dimensi: orde $n \iff$ tepat $n$ konstanta bebas</li>
    <li>Deteksi konstanta palsu yang dapat digabungkan ($c_1 e^t + c_2 e^t$)</li>
    <li>Kelengkapan basis pada faktor $(r^2 + \omega^2)^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum PDB linear orde $n$ yang kekurangan konstanta tidak mampu memenuhi $n$ syarat awal sebarang, sedangkan kelebihan konstanta berarti mengandung fungsi yang bukan solusi atau saling bergantung linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung orde PDB ($n$).<br>2. Hitung jumlah konstanta tak tentu pada $y_h(t)$ setelah menyederhanakan suku sejenis.<br>3. Pastikan jumlah konstanta tepat $n$ dan tidak ada dua suku yang sebanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y''' - 2y'' + y' = 0$ ($n=3$), menulis $y = c_1 + c_2 e^t$ hanya memiliki $2$ konstanta karena melupakan akar $r=1$ berulang ($c_3 t e^t$). Bentuk lengkapnya $y = c_1 + (c_2 + c_3 t)e^t$.<br><strong>Latihan:</strong> Periksa apakah $y(t) = c_1 e^t + c_2 e^{t+3} + c_3 e^{-t}$ merupakan solusi umum yang sah untuk $y''' - y'' - y' + y = 0$.<br><strong>Kunci:</strong> Tidak sah; $c_2 e^{t+3} = (c_2 e^3)e^t$ bergantung linear dengan $c_1 e^t$, sehingga hanya ada $2$ suku bebas linear (kurang suku $t e^t$ dari akar $r=1$ berulang).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk PDB linear; solusi singular persamaan tak linear di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ulang Bab 4D. Sumber: Trench, <em>Elementary Differential Equations</em>, §9.1–§9.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $e^{t+3}$ bebas linear terhadap $e^t$, padahal $e^{t+3} = e^3 \cdot e^t$.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada Euler-Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki tiga kesalahan khas Euler-Cauchy: memakai $a r^2 + br + c = 0$, memakai faktor pengali $t$ alih-alih $\ln t$, dan memakai $\cos(\beta t)$ alih-alih $\cos(\beta\ln t)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan indikatif benar: $a r(r-1) + b r + c = 0$</li>
    <li>Akar berulang: $(c_1 + c_2 \ln t)t^r$ (bukan $t^{r+1}$)</li>
    <li>Akar kompleks: $t^\alpha[c_1\cos(\beta\ln t) + c_2\sin(\beta\ln t)]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kekeliruan tersebut muncul karena mencampuradukkan aturan koefisien konstanta ($e^{rt}$) dengan aturan Euler-Cauchy ($t^r = e^{r \ln t}$). Mengingat substitusi $x = \ln t$ seketika memulihkan aturan yang benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah koefisien berbentuk $a t^2, b t, c$.<br>2. Jika ya, tulis $a r(r-1) + b r + c = 0$.<br>3. Dalam seluruh bentuk solusi, ganti peran $t$ pada koefisien konstan menjadi $\ln t$ dan $e^{rt}$ menjadi $t^r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $t^2 y'' + t y' + y = 0$ ($a=1, b=1, c=1$): indikatifnya $r(r-1) + r + 1 = r^2 + 1 = 0 \Rightarrow r = \pm i$, sehingga solusi benarnya $y(t) = c_1\cos(\ln t) + c_2\sin(\ln t)$ ($t>0$), bukan $c_1\cos t + c_2\sin t$.<br><strong>Latihan:</strong> Perbaiki solusi keliru $y(t) = (c_1 + c_2 t)t^3$ untuk $t^2 y'' - 5t y' + 9y = 0$ ($t > 0$).<br><strong>Kunci:</strong> $r(r-1)-5r+9 = (r-3)^2 = 0$; solusi benarnya adalah $y(t) = (c_1 + c_2 \ln t)t^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk Euler-Cauchy; persamaan koefisien variabel lain tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ulang Bab 8A–8D. Sumber: Paul's Online Math Notes, <em>Euler Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaplikasikan rumus koefisien konstanta tanpa menyertakan $-a r$ pada persamaan indikatif.</p>

  </details>

  <details>
  <summary><h3>F. Membaca kestabilan secara tergesa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan membaca kestabilan, seperti mengabaikan akar imajiner berulang atau menyamakan semua koefisien positif pada orde tiga dengan stabil asimtotik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jebakan $\operatorname{Re}(r) = 0$ berulang (tak stabil)</li>
    <li>Jebakan orde tiga: koefisien positif tetapi $a_2 a_1 \le a_0$</li>
    <li>Pengecekan seluruh akar pada polinomial orde tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penilaian kestabilan yang tergesa sering gagal pada dua kasus: (1) akar $\pm i\beta$ berulang dianggap stabil netral, padahal menghasilkan $t\cos(\beta t)$ yang tak berbatas; (2) $r^3 + a_2 r^2 + a_1 r + a_0 = 0$ dengan semua $a_i > 0$ dianggap stabil tanpa mengecek $a_2 a_1 > a_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk orde dua, cukup cek semua koefisien bertanda sama dan tak nol.<br>2. Untuk orde tiga, wajib cek $a_2 a_1 > a_0$.<br>3. Jika ada akar $\operatorname{Re}(r) = 0$, wajib cek multiplisitasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $y''' + y'' + 2y' + 8y = 0$ memiliki koefisien positif semua, tetapi $a_2 a_1 = 1(2) = 2 < 8 = a_0$. Memang $(r+2)(r^2 - r + 4) = 0$ memiliki akar $r = \frac{1}{2} \pm i\frac{\sqrt{15}}{2}$ dengan bagian real $+\frac{1}{2} > 0$ (tak stabil).<br><strong>Latihan:</strong> Periksa klaim bahwa $y^{(4)} + 2y'' + y = 0$ stabil netral karena seluruh akarnya imajiner murni.<br><strong>Kunci:</strong> Klaim salah; $(r^2+1)^2 = 0$ memiliki akar $\pm i$ bermultiplisitas $2$, menghasilkan $t\cos t$ dan $t\sin t$ yang tak terbatas (tak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum memasuki dua bab latihan terpadu (Bab 16–17).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ulang Bab 13A–13E. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Characteristic Equation</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kestabilan sistem tak homogen hanya dari $y_p(t)$ tanpa memeriksa apakah $y_h(t)$ stabil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Persamaan Karakteristik dan Solusi Khusus</h2></summary>

<p><strong>Batas bab:</strong> Bab ini memfokuskan diri pada latihan analitik bertingkat untuk menyelesaikan PDB linear koefisien konstan dan Euler-Cauchy secara utuh beserta kunci jawaban terverifikasi.</p>

<p><strong>Catatan:</strong> Bab ini melatih alur lengkap penyelesaian PDB orde tinggi dari awal hingga verifikasi akhir, mencakup kombinasi akar real, kompleks, gaya polinomial, sinus, resonansi, dan Euler-Cauchy.</p>

  <details>
  <summary><h3>A. Alur penyelesaian lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur baku 5 langkah secara disiplin untuk menyelesaikan MNA PDB linear tak homogen orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Bentuk standar dan identifikasi tipe (konstan vs Euler-Cauchy)</li>
    <li>Langkah 2: Solusi homogen $y_h$ dan pengecekan tumpang tindih</li>
    <li>Langkah 3–5: Solusi khusus $y_p$, penerapan syarat awal pada $y_h+y_p$, dan uji substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur penyelesaian lengkap memastikan tidak ada langkah yang tertukar: identifikasi tipe $\to y_h \to y_p \text{ (cek overlap)} \to y = y_h + y_p \to \text{syarat awal} \to \text{verifikasi}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis $y_h(t)$ dan catat semua akar karakteristik.<br>2. Tentukan bentuk $y_p(t)$ sesuai keluarga $g(t)$ dan cek overlap.<br>3. Hitung koefisien $y_p(t)$ lalu bentuk $y = y_h + y_p$.<br>4. Terapkan syarat awal untuk menentukan $c_1, \dots, c_n$ dan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' - y' - 2y = 4t$, $y(0)=1, y'(0)=0$. (1) $r^2-r-2=0 \Rightarrow y_h = c_1 e^{2t} + c_2 e^{-t}$. (2) $y_p = At+B \Rightarrow -A - 2(At+B) = 4t \Rightarrow A=-2, B=1$. (3) $y = c_1 e^{2t} + c_2 e^{-t} - 2t + 1$. (4) $c_1 + c_2 + 1 = 1 \Rightarrow c_1 + c_2 = 0$ dan $2c_1 - c_2 - 2 = 0 \Rightarrow 2c_1 - c_2 = 2$, diperoleh $c_1 = \frac{2}{3}, c_2 = -\frac{2}{3}$.<br><strong>Latihan:</strong> Jalankan alur 5 langkah untuk $y'' + 3y' + 2y = 4$, $y(0) = 3, y'(0) = 1$.<br><strong>Kunci:</strong> $y_h = c_1 e^{-t} + c_2 e^{-2t}$, $y_p = 2$. Dari $c_1+c_2+2=3 \Rightarrow c_1+c_2=1$ dan $-c_1-2c_2=1$, diperoleh $c_2 = -2, c_1 = 3$, jadi $y(t) = 3e^{-t} - 2e^{-2t} + 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk PDB linear yang dapat diselesaikan secara tertutup dengan teknik Bab 2–8.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh prosedur Bab 1–8 sebelum latihan spesifik Subbab 16B–16E. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.1–§7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah 1 (pengecekan overlap) atau langkah 5 (verifikasi akhir).</p>

  </details>

  <details>
  <summary><h3>B. Latihan akar real dan gaya polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNA PDB orde dua dan tiga berakar real (termasuk $r=0$ berulang) dengan gaya polinomial secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi akar real berbeda/berulang dan gaya polinomial</li>
    <li>Kasus $r=0$ sebagai akar karakteristik (pengalian $t^s$)</li>
    <li>Latihan orde tiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi akar real dan gaya polinomial melatih ketelitian penentuan faktor $t^s$ saat suku $y$ (atau $y'$) absen dari PDB serta aljabar pencocokan koefisien polinomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan polinomial karakteristik untuk mencari $y_h$ (cek apakah $r=0$ muncul).<br>2. Tetapkan $y_p = t^s P_m(t)$.<br>3. Selesaikan koefisien $y_p$, gabungkan dengan $y_h$, lalu terapkan syarat awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' - 2y' = 6t - 2$, $y(0) = 1, y'(0) = 2$. Akar $r(r-2)=0 \Rightarrow y_h = c_1 + c_2 e^{2t}$ ($r=0$ tunggal, $s=1$). Tebakan $y_p = t(At+B) = At^2 + Bt \Rightarrow 2A - 2(2At+B) = 6t - 2 \Rightarrow -4A = 6 \Rightarrow A = -\frac{3}{2}$ dan $2A - 2B = -2 \Rightarrow -3 - 2B = -2 \Rightarrow B = -\frac{1}{2}$. Jadi $y(t) = c_1 + c_2 e^{2t} - \frac{3}{2}t^2 - \frac{1}{2}t$. Syarat awal: $c_1 + c_2 = 1$ dan $2c_2 - \frac{1}{2} = 2 \Rightarrow c_2 = \frac{5}{4}, c_1 = -\frac{1}{4}$.<br><strong>Latihan:</strong> Selesaikan $y''' - y' = 4t$, $y(0) = 0, y'(0) = 0, y''(0) = 0$.<br><strong>Kunci:</strong> $r(r-1)(r+1)=0 \Rightarrow y_h = c_1 + c_2 e^t + c_3 e^{-t}$, $y_p = t(At+B) = At^2 + Bt \Rightarrow -2At - B = 4t \Rightarrow A = -2, B = 0 \Rightarrow y_p = -2t^2$. Dari syarat awal: $c_1+c_2+c_3=0$, $c_2-c_3=0$, $c_2+c_3-4=0 \Rightarrow c_2=c_3=2, c_1=-4$, jadi $y(t) = -4 + 2e^t + 2e^{-t} - 2t^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan gaya eksponensial atau trigonometri (dibahas di Subbab 16C).</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terfokus atas Bab 2, 4, dan 5. Sumber: Paul's Online Math Notes, <em>Undetermined Coefficients</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan suku konstanta $B t$ pada $y_p = t(At + B)$ saat $g(t) = 4t$.</p>

  </details>

  <details>
  <summary><h3>C. Latihan akar kompleks dan gaya sinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNA PDB berakar kompleks konjugat dengan gaya pemaksa sinus/kosinus dan memisahkan bagian sesaat serta tetapnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar kompleks $r = \alpha \pm i\beta$</li>
    <li>Sistem $2\times 2$ untuk $A\cos(\omega t) + B\sin(\omega t)$</li>
    <li>Penerapan syarat awal pada solusi lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini memadukan rumus Euler (Bab 3) dengan tebakan pasangan sinus-kosinus (Bab 6B) pada masalah nilai awal lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari $y_h = e^{\alpha t}(c_1\cos\beta t + c_2\sin\beta t)$.<br>2. Pastikan $\omega \neq \beta$ atau $\alpha \neq 0$, lalu cari $y_p = A\cos\omega t + B\sin\omega t$.<br>3. Terapkan $y(0)$ dan $y'(0)$ pada $y_h + y_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' + 2y' + 2y = 5\sin t$, $y(0) = 0, y'(0) = 0$. $r = -1 \pm i \Rightarrow y_h = e^{-t}(c_1\cos t + c_2\sin t)$. Substitusi $y_p = A\cos t + B\sin t$ memberi $(A + 2B)\cos t + (-2A + B)\sin t = 5\sin t \Rightarrow A = -2, B = 1$. Syarat awal: $c_1 - 2 = 0 \Rightarrow c_1 = 2$, dan $-c_1 + c_2 + 1 = 0 \Rightarrow c_2 = 1$, jadi $y(t) = e^{-t}(2\cos t + \sin t) - 2\cos t + \sin t$.<br><strong>Latihan:</strong> Selesaikan $y'' + 4y = 6\cos t$ dengan $y(0) = 3, y'(0) = 2$.<br><strong>Kunci:</strong> $y_h = c_1\cos 2t + c_2\sin 2t$, $y_p = 2\cos t$. Syarat awal: $c_1 + 2 = 3 \Rightarrow c_1 = 1$ dan $2c_2 = 2 \Rightarrow c_2 = 1$, jadi $y(t) = \cos 2t + \sin 2t + 2\cos t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus resonansi $\omega = \beta$ ketika $\alpha = 0$ dilatihkan terpisah di Subbab 16D.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terfokus atas Bab 3 dan Bab 6B. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Forced Second Order</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku $\cos t$ dari tebakan $y_p$ pada persamaan yang memiliki suku redaman $+2y'$.</p>

  </details>

  <details>
  <summary><h3>D. Latihan resonansi dengan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNA kasus resonansi murni dan resonansi teredam dengan aturan modifikasi tebakan $t$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Resonansi murni $y'' + \omega_0^2 y = F_0\cos(\omega_0 t)$</li>
    <li>Tebakan $y_p = t(A\cos\omega_0 t + B\sin\omega_0 t)$</li>
    <li>Diferensiasi $y_p$ dan penerapan syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi murni, $y_p'(t)$ memuat aturan hasil kali sehingga $y_p'(0) = A$ (bukan nol!). Oleh karena itu, kontribusi $A$ harus ikut dihitung saat menerapkan $y'(0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kesamaan frekuensi $\omega = \omega_0$ pada kasus tanpa redaman.<br>2. Hitung $y_p = t(A\cos\omega_0 t + B\sin\omega_0 t)$.<br>3. Turunkan $y = y_h + y_p$ dengan cermat dan terapkan syarat awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $y'' + 4y = 4\sin(2t)$ dengan $y(0)=1, y'(0)=2$. $y_h = c_1\cos 2t + c_2\sin 2t$, dan $y_p = t(A\cos 2t + B\sin 2t)$ memberi $-4A\sin 2t + 4B\cos 2t = 4\sin 2t \Rightarrow A = -1, B = 0$, jadi $y_p = -t\cos(2t)$. Turunannya $y_p' = -\cos 2t + 2t\sin 2t \Rightarrow y_p'(0) = -1$. Maka $y(0) = c_1 = 1$ dan $y'(0) = 2c_2 - 1 = 2 \Rightarrow c_2 = \frac{3}{2}$, jadi $y(t) = \cos(2t) + \frac{3}{2}\sin(2t) - t\cos(2t)$.<br><strong>Latihan:</strong> Selesaikan $y'' + 16y = 8\cos(4t)$ dengan $y(0) = 2, y'(0) = 4$.<br><strong>Kunci:</strong> $y_p = t(A\cos 4t + B\sin 4t) \Rightarrow -8A\sin 4t + 8B\cos 4t = 8\cos 4t \Rightarrow B = 1, A = 0 \Rightarrow y_p = t\sin(4t)$ ($y_p(0)=0, y_p'(0)=0$). Syarat awal memberi $c_1=2, c_2=1$, jadi $y(t) = 2\cos(4t) + \sin(4t) + t\sin(4t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Resonansi pada gaya eksponensial atau polinomial mengikuti prinsip serupa (Subbab 5C, 6A).</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terfokus atas Bab 6C dan Bab 11D. Sumber: Paul's Online Math Notes, <em>Mechanical Vibrations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $y_p'(0)$ selalu $0$ pada $y_p = -t\cos(2t)$, padahal $\frac{d}{dt}(-t\cos 2t)\big|_{t=0} = -1$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Euler-Cauchy dan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNA Euler-Cauchy untuk ketiga jenis akar indikatif beserta penentuan domain selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MNA di $t_0 = 1$ (memanfaatkan $\ln 1 = 0$)</li>
    <li>MNA di $t_0 > 0$ umum atau $t_0 < 0$ (memakai $|t|$)</li>
    <li>Penulisan selang keabsahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal pada persamaan Euler-Cauchy hampir selalu diberikan di $t_0 \neq 0$ (sering $t_0 = 1$) karena $t = 0$ adalah titik singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk $a r(r-1) + b r + c = 0$ dan tentukan jenis akar.<br>2. Tulis solusi umum sesuai domain ($t > 0$ atau $t < 0$).<br>3. Hitung $y'(t)$, substitusikan $t_0$, dan selesaikan untuk $c_1, c_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selesaikan $t^2 y'' - 3t y' + 4y = 0$, $y(1) = 2, y'(1) = 5$ ($t > 0$). Indikatif: $r^2 - 4r + 4 = (r-2)^2 = 0 \Rightarrow y = (c_1 + c_2 \ln t)t^2$. Turunan: $y' = 2t(c_1 + c_2 \ln t) + c_2 t$. Di $t=1$: $y(1) = c_1 = 2$ dan $y'(1) = 2c_1 + c_2 = 5 \Rightarrow c_2 = 1$. Jadi $y(t) = (2 + \ln t)t^2$ untuk $t > 0$.<br><strong>Latihan:</strong> Selesaikan $t^2 y'' + 2t y' - 6y = 0$ dengan $y(1) = 5, y'(1) = 0$ ($t > 0$).<br><strong>Kunci:</strong> $r(r-1)+2r-6 = r^2+r-6 = (r-2)(r+3)=0 \Rightarrow y = c_1 t^2 + c_2 t^{-3}$. Dari $c_1+c_2=5$ dan $2c_1-3c_2=0$, diperoleh $c_1 = 3, c_2 = 2$, jadi $y(t) = 3t^2 + 2t^{-3}$ ($t > 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Euler-Cauchy tak homogen dapat diselesaikan dengan substitusi $t = e^x$ dan tidak dilatihkan panjang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terfokus atas Bab 8. Sumber: Trench, <em>Elementary Differential Equations</em>, §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan suku $\ln t$ dengan aturan hasil kali pada $t^r \ln t$.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa jawaban latihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit jawaban latihan sendiri melalui 3 uji: orde/konstanta, substitusi balik PDB, dan substitusi syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi jumlah konstanta</li>
    <li>Uji substitusi $L[y_{\text{akhir}}] = g(t)$</li>
    <li>Uji nilai batas $y(t_0), y'(t_0)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap solusi MNA bersifat tunggal; jika solusi akhir memenuhi PDB dan seluruh syarat awal pada domainnya, maka solusi tersebut pasti benar secara matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Turunkan solusi akhir $y(t)$ hingga orde tertinggi $n$.<br>2. Substitusikan ke ruas kiri PDB dan pastikan sama dengan $g(t)$.<br>3. Evaluasi $y(t_0), y'(t_0), \dots$ dan pastikan cocok dengan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Uji hasil Subbab 16E $y(t) = 3t^2 + 2t^{-3}$: $y' = 6t - 6t^{-4}$, $y'' = 6 + 24t^{-5}$, maka $t^2 y'' + 2t y' - 6y = (6t^2 + 24t^{-3}) + (12t^2 - 12t^{-3}) - (18t^2 + 12t^{-3}) = 0$, dan $y(1)=5, y'(1)=6-6=0$ (terverifikasi).<br><strong>Latihan:</strong> Periksa apakah $y(t) = \cos(2t) + \sin(2t) + 2\cos t$ memenuhi $y'' + 4y = 6\cos t$, $y(0)=3, y'(0)=2$.<br><strong>Kunci:</strong> $y'' = -4\cos 2t - 4\sin 2t - 2\cos t \Rightarrow y'' + 4y = 6\cos t$; $y(0) = 1+0+2 = 3$; $y'(0) = 2+0 = 2$ (lolos semua uji).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum beralih ke latihan aplikasi fisika dan teknik di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kebiasaan verifikasi mandiri dari Bab 5E. Sumber: Paul's Online Math Notes, <em>Differential Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $y(t_0)$ tanpa mengecek $y'(t_0)$ atau tanpa menyubstitusikan kembali ke PDB.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Aplikasi Fisika dan Teknik</h2></summary>

<p><strong>Batas bab:</strong> Bab ini berisi soal aplikasi terhitung pada pegas-massa (bebas, teredam, resonansi), rangkaian RLC, dan lentur balok orde empat dalam satuan SI yang konsisten.</p>

<p><strong>Catatan:</strong> Bab ini melatih pembaca menerjemahkan soal cerita fisika dan teknik menjadi model PDB orde tinggi, menyelesaikannya, serta menafsirkan angka hasilnya.</p>

  <details>
  <summary><h3>A. Soal getaran tanpa redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal pegas-massa tanpa redaman mulai dari penentuan $k$, penyusunan MNA, hingga bentuk amplitudo-fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi satuan (gram ke kg, cm ke m)</li>
    <li>Penentuan $k = mg/L$ dan $\omega_0 = \sqrt{k/m}$</li>
    <li>Perhitungan amplitudo $R$, periode $T$, dan posisi pada waktu $t$ tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal getaran bebas tanpa redaman, langkah krusial pertama adalah menyeragamkan satuan ke SI ($\text{kg}, \text{m}, \text{s}$) sebelum menghitung $k$ dan $\omega_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah massa ke $\text{kg}$ dan regangan/simpangan ke $\text{m}$.<br>2. Hitung $k = mg/L$ (pakai $g = 9{,}8\text{ m/s}^2$ atau $10\text{ m/s}^2$ sesuai soal).<br>3. Selesaikan $y'' + \omega_0^2 y = 0$ dan tuliskan $y(t) = R\cos(\omega_0 t - \delta)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Massa $500\text{ g}$ ($0{,}5\text{ kg}$) meregangkan pegas sejauh $10\text{ cm}$ ($0{,}1\text{ m}$) dengan $g = 9{,}8\text{ m/s}^2$, lalu ditarik $5\text{ cm}$ ke bawah dan dilepas tanpa kecepatan awal. Maka $k = \frac{0{,}5(9{,}8)}{0{,}1} = 49\text{ N/m}$, $\omega_0 = \sqrt{49/0{,}5} = \sqrt{98} = 7\sqrt{2}\text{ rad/s}$, dan $y(t) = 0{,}05\cos(7\sqrt{2}t)\text{ m}$.<br><strong>Latihan:</strong> Massa $2\text{ kg}$ pada pegas $k = 50\text{ N/m}$ dilepas dari posisi $y(0) = 0{,}12\text{ m}$ dengan kecepatan awal $v(0) = -0{,}8\text{ m/s}$. Tentukan $y(t)$ dan amplitudo $R$.<br><strong>Kunci:</strong> $\omega_0 = \sqrt{50/2} = 5\text{ rad/s}$; $c_1 = 0{,}12, c_2 = -0{,}8/5 = -0{,}16$; $R = \sqrt{0{,}12^2 + 0{,}16^2} = 0{,}20\text{ m}$, $y(t) = 0{,}12\cos(5t) - 0{,}16\sin(5t)\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan gaya gesek atau gaya luar.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terapan atas Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $y(0) = 5\text{ cm}$ dan $k = 49\text{ N/m}$ bersamaan tanpa mengubah cm ke m.</p>

  </details>

  <details>
  <summary><h3>B. Soal getaran teredam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan dan menyelesaikan soal pegas-massa teredam serta menentukan apakah massa melewati titik setimbang atau tidak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan jenis redaman ($c^2 - 4mk$)</li>
    <li>Penyelesaian MNA untuk teredam kurang/kritis/lebih</li>
    <li>Penentuan waktu lintas nol $y(t) = 0$ bila ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal getaran teredam menguji kemampuan menggabungkan identifikasi rezim redaman dengan aljabar MNA serta menafsirkan waktu melintas nol atau peluruhan amplop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun $my'' + cy' + ky = 0$ dalam SI.<br>2. Hitung $\Delta = c^2 - 4mk$ untuk memilih rumus solusi.<br>3. Terapkan $y(0), y'(0)$ dan jawab pertanyaan fisik (waktu lintas nol atau amplop pada waktu $t$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Massa $1\text{ kg}$, $c = 6\text{ N}\cdot\text{s/m}$, $k = 8\text{ N/m}$ dilepas dari $y(0)=1\text{ m}$ dengan $y'(0) = -6\text{ m/s}$. Karakteristik $r^2 + 6r + 8 = (r+2)(r+4) = 0$ (teredam lebih). Sistem $c_1 + c_2 = 1$ dan $-2c_1 - 4c_2 = -6$ memberi $c_2 = 2, c_1 = -1$, jadi $y(t) = -e^{-2t} + 2e^{-4t}$. Massa melewati $y=0$ saat $2e^{-4t} = e^{-2t} \Rightarrow e^{2t} = 2 \Rightarrow t = \frac{\ln 2}{2} \approx 0{,}347\text{ s}$.<br><strong>Latihan:</strong> Massa $2\text{ kg}$, $c = 8\text{ N}\cdot\text{s/m}$, $k = 40\text{ N/m}$ dengan $y(0) = 0{,}2\text{ m}, y'(0) = 0$. Tentukan $y(t)$ dan kuasi-periodenya.<br><strong>Kunci:</strong> $y'' + 4y' + 20y = 0 \Rightarrow r = -2 \pm 4i$ (teredam kurang). $c_1 = 0{,}2$ dan $-2(0{,}2) + 4c_2 = 0 \Rightarrow c_2 = 0{,}1$, jadi $y(t) = e^{-2t}(0{,}2\cos 4t + 0{,}1\sin 4t)\text{ m}$ dengan $T_d = \frac{2\pi}{4} = \frac{\pi}{2}\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gaya redaman linear konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terapan atas Bab 10. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan bahwa sistem teredam lebih pasti tidak pernah melewati $y=0$ padahal kecepatan awal cukup besar menuju arah berlawanan.</p>

  </details>

  <details>
  <summary><h3>C. Soal rangkaian RLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal rangkaian seri RLC untuk mencari muatan $q(t)$, arus $I(t)$, dan arus tetap AC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi $\text{mH} \to \text{H}$ dan $\mu\text{F} \to \text{F}$</li>
    <li>Penyelesaian MNA untuk $q(t)$ dan penurunan $I(t) = q'(t)$</li>
    <li>Perhitungan impedansi dan arus tetap AC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal RLC menggabungkan ketelitian konversi satuan ($1\text{ mH} = 10^{-3}\text{ H}, 1\,\mu\text{F} = 10^{-6}\text{ F}$) dengan penyelesaian PDB orde dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi $L, R, C, E(t)$ ke satuan dasar SI.<br>2. Tulis $Lq'' + Rq' + \frac{1}{C}q = E(t)$.<br>3. Cari $q(t)$ dengan $q(0), q'(0)=I(0)$, lalu turunkan untuk memperoleh $I(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rangkaian $L = 0{,}1\text{ H}, R = 20\,\Omega, C = 10^{-3}\text{ F}$, $E(t) = 0$, $q(0) = 0{,}05\text{ C}, I(0) = 0$. Persamaan $0{,}1 q'' + 20 q' + 1000 q = 0 \Rightarrow q'' + 200q' + 10000q = 0$. Akar ganda $r = -100$ (kritis), sehingga $q(t) = (0{,}05 + 5t)e^{-100t}\text{ C}$ dan $I(t) = q'(t) = -500 t e^{-100t}\text{ A}$.<br><strong>Latihan:</strong> Tentukan arus tetap $I_{\text{ss}}(t)$ dan amplitudonya untuk $L = 1\text{ H}, R = 4\,\Omega, C = 0{,}05\text{ F}$ dengan $E(t) = 20\cos(4t)\text{ V}$.<br><strong>Kunci:</strong> $q'' + 4q' + 20q = 20\cos(4t)$. Tebakan $q_p = A\cos 4t + B\sin 4t$ memberi $(4A+16B)\cos 4t + (-16A+4B)\sin 4t = 20\cos 4t \Rightarrow B = 4A, 68A = 20 \Rightarrow A = \frac{5}{17}, B = \frac{20}{17}$. Maka $I_{\text{ss}}(t) = q_p'(t) = \frac{80}{17}\cos(4t) - \frac{20}{17}\sin(4t)\text{ A}$ dengan amplitudo $I_{\max} = \frac{20}{\sqrt{4^2 + (4 - 5)^2}} = \frac{20}{\sqrt{17}}\text{ A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus rangkaian seri satu simpal.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terapan atas Bab 12. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab muatan $q(t)$ padahal soal menanyakan arus $I(t) = q'(t)$.</p>

  </details>

  <details>
  <summary><h3>D. Soal balok dan syarat batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan lentur balok $EI y^{(4)} = q(x)$ untuk beban merata atau beban linear beserta syarat batas tumpuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi empat kali $EI y^{(4)} = q(x)$</li>
    <li>Identifikasi syarat batas jepit, sendi-rol, atau bebas</li>
    <li>Penentuan lokasi dan nilai lendutan maksimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada balok bertumpuan sederhana (sendi-rol) dengan beban merata $q_0$, syarat simetri membantu memverifikasi bahwa lendutan maksimum terjadi di tengah bentang $x = L/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Integralkan $EI y^{(4)} = q(x)$ empat kali.<br>2. Terapkan dua syarat batas di $x = 0$ dan dua di $x = L$.<br>3. Cari titik ekstrem $y'(x) = 0$ di dalam $(0, L)$ untuk menemukan lendutan maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Balok sendi-rol panjang $L$ ($y(0)=y''(0)=0, y(L)=y''(L)=0$) dengan beban merata $q(x) = q_0$: integrasi memberi $EI y'' = \frac{1}{2}q_0 x^2 - \frac{1}{2}q_0 L x$ dan $EI y(x) = \frac{q_0 x}{24}(x^3 - 2Lx^2 + L^3)$. Di $x = L/2$, lendutan maksimumnya $y_{\max} = \frac{5 q_0 L^4}{384 EI}$.<br><strong>Latihan:</strong> Hitung lendutan maksimum (dalam mm) balok sendi-rol jika $L = 4\text{ m}, q_0 = 240\text{ N/m}$, dan $EI = 1{,}0 \times 10^5\text{ N}\cdot\text{m}^2$.<br><strong>Kunci:</strong> $y_{\max} = \frac{5(240)(4^4)}{384(10^5)} = \frac{1200 \times 256}{384 \times 10^5} = \frac{307200}{38400000} = 0{,}008\text{ m} = 8\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas balok prismatik ($EI$ konstan) dalam rezim elastis linear.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terapan atas Bab 14C. Sumber: Trench, <em>Elementary Differential Equations</em>, §9.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan $EI$ saat menghitung angka akhir lendutan.</p>

  </details>

  <details>
  <summary><h3>E. Soal resonansi pada sistem nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kondisi resonansi, kecepatan kritis mesin, dan batas aman simpangan pada sistem nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan putaran mesin (RPM) ke frekuensi sudut $\omega = \frac{2\pi \cdot \text{RPM}}{60}$</li>
    <li>Deteksi kedekatan $\omega$ terhadap $\omega_0$ atau $\omega_{\text{res}}$</li>
    <li>Perhitungan rasio pembesaran amplitudo</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak soal resonansi teknik memberikan frekuensi gangguan dalam RPM (putaran per menit) atau Hertz, yang wajib dikonversi menjadi rad/s sebelum dimasukkan ke rumus $R(\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan RPM ke $\omega = \frac{2\pi \cdot \text{RPM}}{60}$ rad/s.<br>2. Hitung $\omega_0 = \sqrt{k/m}$ dan cek $\omega_{\text{res}}$.<br>3. Hitung $R(\omega)$ serta bandingkan dengan toleransi simpangan izin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Motor berputar pada $300\text{ RPM}$ ($\omega = \frac{2\pi(300)}{60} = 10\pi \approx 31{,}42\text{ rad/s}$) di atas dudukan $m = 10\text{ kg}, k = 10000\text{ N/m}, c = 40\text{ N}\cdot\text{s/m}$ dengan gaya ketidakseimbangan $F_0 = 80\text{ N}$. Diperoleh $\omega_0 = \sqrt{1000} \approx 31{,}62\text{ rad/s} \approx \omega$, sehingga $k - m\omega^2 = 10000 - 1000\pi^2 \approx 130{,}4$, $c\omega \approx 1256{,}6$, dan $R \approx \frac{80}{1263{,}4} \approx 0{,}0633\text{ m} = 63{,}3\text{ mm}$.<br><strong>Latihan:</strong> Konversikan $180\text{ RPM}$ menjadi frekuensi sudut $\omega$ (rad/s) dan tentukan kekakuan $k$ agar $\omega_0 = 2\omega$ untuk massa $m = 5\text{ kg}$.<br><strong>Kunci:</strong> $\omega = \frac{2\pi(180)}{60} = 6\pi\text{ rad/s}$; agar $\omega_0 = 12\pi\text{ rad/s}$, diperlukan $k = m\omega_0^2 = 5(144\pi^2) = 720\pi^2 \approx 7106{,}1\text{ N/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 sebelum masuk ke peta tinjauan terpadu di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terapan atas Bab 11 dan 14D. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Frequency Response</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka RPM langsung sebagai $\omega$ tanpa mengalikannya dengan $\frac{2\pi}{60}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Tinjauan Terpadu PDB Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini berfungsi sebagai sintesis dan peta keputusan cepat untuk seluruh metode dalam buku; tidak memperkenalkan teknik integrasi baru.</p>

<p><strong>Catatan:</strong> Bab ini menyusun diagram keputusan pemilihan metode, ringkasan akar karakteristik, peta tebakan koefisien tak tentu, peta kestabilan, serta daftar periksa penyelesaian soal.</p>

  <details>
  <summary><h3>A. Peta keputusan memilih metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode penyelesaian paling efisien dalam waktu singkat berdasarkan struktur PDB orde tinggi yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: Linear vs tak linear (bila tak linear tanpa $y$ atau tanpa $t$ $\rightarrow$ Bab 7)</li>
    <li>Uji 2: Koefisien konstan (Bab 2–6) vs Euler-Cauchy (Bab 8)</li>
    <li>Uji 3: Homogen vs tak homogen (koefisien tak tentu vs variasi parameter)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi struktural yang tepat di awal menghemat waktu dan mencegah jalan buntu aljabar. Urutan pemeriksaan selalu: kelinearan $\to$ jenis koefisien $\to$ orde $\to$ suku ruas kanan $g(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kelinearan terhadap $y, y', \dots, y^{(n)}$.<br>2. Jika linear dan koefisien konstanta $\rightarrow$ karakteristik + (koefisien tak tentu / variasi parameter).<br>3. Jika koefisien $a_k t^k$ $\rightarrow$ Euler-Cauchy.<br>4. Jika tak linear namun tanpa $y$ atau tanpa $t$ $\rightarrow$ reduksi Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $t^2 y'' - 2t y' + 2y = 0$, peta langsung menunjuk Euler-Cauchy ($y = t^r$). Untuk $y'' + 4y = \tan(2t)$, peta menunjuk karakteristik homogen + variasi parameter (bukan koefisien tak tentu).<br><strong>Latihan:</strong> Tentukan metode tepat untuk: (a) $y''' - 4y' = 8t$, (b) $y'' + (y')^2 = 1$, (c) $t^2 y'' + 3t y' + y = 0$.<br><strong>Kunci:</strong> (a) Karakteristik orde 3 + koefisien tak tentu dengan faktor $t$; (b) Reduksi $v(t) = y'$ (tanpa $y$); (c) Euler-Cauchy akar berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode deret pangkat, transformasi Laplace, dan metode numerik berada di luar peta buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum alur keputusan Bab 1–8. Sumber: Paul's Online Math Notes, <em>Differential Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memaksakan metode karakteristik pada persamaan Euler-Cauchy atau pada persamaan tak linear.</p>

  </details>

  <details>
  <summary><h3>B. Peta akar karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan setiap jenis akar (real tunggal, real berulang, kompleks konjugat, kompleks berulang) ke blok basis solusi homogen yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok koefisien konstan ($e^{rt}, t^k e^{rt}, t^k e^{\alpha t}\cos\beta t, t^k e^{\alpha t}\sin\beta t$)</li>
    <li>Blok Euler-Cauchy ($t^r, (\ln t)^k t^r, t^\alpha\cos(\beta\ln t), t^\alpha\sin(\beta\ln t)$)</li>
    <li>Pengecekan jumlah total suku bebas linear $= n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta akar karakteristik merangkum seluruh aturan pembentukan $y_h(t)$ untuk sebarang orde $n$ dalam satu tabel korespondensi satu-ke-satu antara faktor polinomial dan fungsi basis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan polinomial karakteristik/indikatif secara lengkap.<br>2. Petakan tiap faktor ke blok basisnya menurut tabel.<br>3. Verifikasi total konstanta bebas tepat sama dengan orde PDB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Polinomial $(r+1)^2 (r^2 + 9)^2 = 0$ berderajat $6$ langsung dipetakan menjadi $y_h = (c_1 + c_2 t)e^{-t} + (c_3 + c_4 t)\cos(3t) + (c_5 + c_6 t)\sin(3t)$ dengan tepat $6$ konstanta.<br><strong>Latihan:</strong> Tuliskan $y_h(t)$ untuk polinomial karakteristik $(r-2)^3 (r^2 - 2r + 5) = 0$.<br><strong>Kunci:</strong> $r=2$ (multiplisitas 3) dan $r = 1 \pm 2i$, sehingga $y_h(t) = (c_1 + c_2 t + c_3 t^2)e^{2t} + e^t(c_4\cos 2t + c_5\sin 2t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk polinomial berkoefisien real.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2, 3, 4, dan 8. Sumber: Trench, <em>Elementary Differential Equations</em>, §9.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor pengali $t^k$ untuk akar berulang Euler-Cauchy alih-alih $(\ln t)^k$.</p>

  </details>

  <details>
  <summary><h3>C. Peta gaya dan tebakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tebakan $y_p(t)$ yang tepat (termasuk faktor modifikasi $t^s$) untuk seluruh kombinasi polinomial, eksponen, dan sinus/kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel tebakan dasar untuk $P_m(t)$, $C e^{kt}$, $e^{\alpha t}\cos(\beta t)$</li>
    <li>Aturan perkalian $P_m(t)e^{\alpha t}(A\cos\beta t + B\sin\beta t)$</li>
    <li>Penyesuaian $t^s$ per komponen yang tumpang tindih dengan $y_h$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta gaya dan tebakan mencegah kesalahan paling sering dalam koefisien tak tentu: kurang suku derajat bawah pada polinomial, lupa pasangan $\cos/\sin$, atau lupa faktor $t^s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah $g(t)$ menjadi komponen penjumlahan bebas.<br>2. Tulis tebakan dasar terluas dari tiap komponen.<br>3. Kalikan tiap komponen dengan $t^s$ jika akarnya muncul $s$ kali di $y_h$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 4y' + 4y = 3t e^{-2t} + 5\cos t$: komponen $3t e^{-2t}$ memiliki $k=-2$ yang merupakan akar ganda ($s=2$), sehingga tebakannya $t^2(At+B)e^{-2t}$; komponen $5\cos t$ tidak overlap, sehingga tebakannya $C\cos t + D\sin t$.<br><strong>Latihan:</strong> Tuliskan bentuk tebakan $y_p(t)$ (tanpa menghitung koefisien) untuk $y''' - y'' = 4t + 2e^t$.<br><strong>Kunci:</strong> Karena $r^2(r-1)=0$ ($r=0$ ganda $s=2$; $r=1$ tunggal $s=1$), tebakannya $y_p(t) = t^2(At + B) + C t e^t = At^3 + Bt^2 + C t e^t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gaya di luar kombinasi polinomial-eksponen-trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 5 dan Bab 6. Sumber: Paul's Online Math Notes, <em>Undetermined Coefficients</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $y_p$ untuk $3t e^{-2t}$ cukup $A t^3 e^{-2t}$ tanpa suku $B t^2 e^{-2t}$.</p>

  </details>

  <details>
  <summary><h3>D. Peta kestabilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan letak akar karakteristik di bidang kompleks ke rezim kestabilan dan perilaku fisis sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setengah bidang kiri ($\operatorname{Re}(r) < 0$): stabil asimtotik</li>
    <li>Sumbu imajiner ($\operatorname{Re}(r) = 0$): tunggal $\to$ netral, berulang $\to$ tak stabil</li>
    <li>Setengah bidang kanan ($\operatorname{Re}(r) > 0$): tak stabil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta kestabilan menghubungkan geometri letak akar di bidang kompleks dengan dinamika waktu nyata serta syarat koefisien Routh-Hurwitz orde dua dan tiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tanda koefisien (atau Routh-Hurwitz orde 3) terlebih dahulu.<br>2. Bila perlu, hitung akar dan plot secara mental di bidang kompleks.<br>3. Simpulkan stabil asimtotik, netral, atau tak stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem dengan akar $-1, -2 \pm 3i$ seluruhnya berada di setengah bidang kiri $\Rightarrow$ stabil asimtotik dengan osilasi meluruh. Sistem dengan akar $0, -3$ berada di sumbu imajiner (tunggal) dan kiri $\Rightarrow$ stabil netral.<br><strong>Latihan:</strong> Tentukan status kestabilan sistem berakar $-2, -2, 0, \pm 4i$.<br><strong>Kunci:</strong> Semua akar pada $\operatorname{Re}(r) = 0$ ($0, +4i, -4i$) berbeda dan bermultiplisitas $1$, sisanya negatif, sehingga sistem stabil netral.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk sistem linear koefisien konstanta.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 13 dan mempersiapkan jembatan ke kestabilan matriks di Bab 19. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Characteristic Equation</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberadaan dua akar $\operatorname{Re}(r) = 0$ berbeda (misalnya $0$ dan $+4i$) sebagai akar berulang yang tak stabil.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan dengan model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan satu struktur matematika yang sama melintasi model pegas-massa, rangkaian RLC, dan kontrol sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesatuan bentuk $a y'' + b y' + c y = g(t)$</li>
    <li>Kamus parameter mekanis $\leftrightarrow$ listrik</li>
    <li>Interpretasi seragam untuk $\omega_0, \zeta, R(\omega)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh konsep matematika di Bab 2–13 memiliki tafsir langsung di dua domain terapan utama buku ini (mekanika dan listrik), memudahkan transfer intuisi fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali bentuk $a y'' + b y' + c y = g(t)$.<br>2. Terjemahkan koefisien ke parameter fisik domain.<br>3. Tafsirkan solusi homogen sebagai respons alami dan solusi khusus sebagai respons paksa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Persamaan $y'' + 0{,}2y' + 100y = 50\cos(10t)$ bermakna sistem beresonansi mendekati puncak ($\%\zeta = 0{,}01$, $\omega = \omega_0 = 10$), baik berupa pegas ringan teredam maupun rangkaian RLC berfaktor kualitas tinggi ($Q = 50$).<br><strong>Latihan:</strong> Sebutkan arti fisis $\frac{c}{2m}$ pada sistem mekanis dan padanannya pada rangkaian RLC.<br><strong>Kunci:</strong> Laju peluruhan amplop eksponensial osilasi bebas; padanannya pada rangkaian seri RLC adalah $\frac{R}{2L}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model terapan orde empat (balok) bersifat spasial ($x$) sehingga tidak memakai padanan waktu RLC.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 9–14. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan variabel bebas waktu $t$ pada getaran dengan variabel ruang $x$ pada lentur balok.</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa sebelum menutup soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan daftar periksa 6 poin sebelum menyatakan penyelesaian suatu soal PDB orde tinggi selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: Satuan SI & bentuk standar</li>
    <li>Cek 2: Jumlah konstanta $= n$ & bebas linear</li>
    <li>Cek 3–6: Cek overlap $y_p$, syarat awal pada $y_h+y_p$, substitusi balik, dan tafsir fisik/domain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa penutup memastikan nol cacat mekanis maupun konseptual sebelum beralih ke sistem PDB atau studi kasus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan satuan konsisten dan bentuk standar benar.<br>2. Hitung jumlah konstanta $y_h$ harus tepat $n$.<br>3. Pastikan $y_p$ bebas overlap dan tanpa konstanta bebas.<br>4. Terapkan syarat awal pada $y_h + y_p$.<br>5. Uji substitusi balik ke PDB dan MNA.<br>6. Nyatakan domain dan satuan jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada soal MNA Euler-Cauchy, cek poin 6 memaksa penulisan syarat '$t > 0$' (atau '$t < 0$') bersama solusi akhir $(2 + \ln t)t^2$.<br><strong>Latihan:</strong> Sebutkan dua pemeriksaan paling krusial untuk soal $y'' + 9y = 6\cos(3t)$, $y(0)=1, y'(0)=0$.<br><strong>Kunci:</strong> (1) Cek overlap $\omega = 3 = \omega_0$ agar memakai $y_p = t(A\cos 3t + B\sin 3t)$; (2) Uji substitusi $y'' + 9y$ dan $y(0)=1, y'(0)=0$ pada solusi akhir $y(t) = \cos(3t) + t\sin(3t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 18 sebelum masuk ke jembatan menuju sistem PDB (Buku 37) di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan seluruh standar kendali mutu buku. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.1–§17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap soal sudah selesai begitu rumus $y(t)$ tertulis tanpa melakukan uji cepat pada $t_0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Jembatan ke Sistem PDB: Fase dan Kestabilan Bersama</h2></summary>

<p><strong>Batas bab:</strong> Bab ini hanya berfungsi sebagai pengantar transisi menuju Buku 37: menunjukkan cara mengubah PDB orde tinggi menjadi sistem orde satu serta kesepadanan akar karakteristik dengan nilai eigen matriks $2\times 2$. Analisis bidang fase penuh, nilai eigen kompleks lanjut, dan sistem tak linear menjadi milik Buku 37.</p>

<p><strong>Catatan:</strong> Bab ini menjembatani PDB orde tinggi ke sistem PDB orde satu multivariabel yang menjadi pokok bahasan Buku 37.</p>

  <details>
  <summary><h3>A. Mengubah persamaan orde tinggi menjadi sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah sebarang PDB orde $n$ menjadi sistem $n$ PDB orde satu dengan mendefinisikan peubah keadaan $x_1 = y, x_2 = y', \dots, x_n = y^{(n-1)}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi peubah keadaan $(x_1, x_2) = (y, y')$ untuk orde dua</li>
    <li>Penulisan bentuk matriks $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$</li>
    <li>Perluasan ke orde $n$ dengan $n$ persamaan orde satu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap PDB orde $n$ berbentuk $y^{(n)} = F(t, y, y', \dots, y^{(n-1)})$ dapat ditulis ulang secara ekuivalen sebagai sistem orde satu dengan menetapkan $x_1 = y, x_2 = y', \dots, x_n = y^{(n-1)}$, sehingga $x_1' = x_2, \dots, x_{n-1}' = x_n, x_n' = F(t, x_1, \dots, x_n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan $x_1 = y, x_2 = y', \dots, x_n = y^{(n-1)}$.<br>2. Turunkan tiap peubah untuk memperoleh $x_k' = x_{k+1}$ ($k < n$).<br>3. Nyatakan $x_n' = y^{(n)}$ menggunakan $x_1, \dots, x_n$ dan susun matriks $A$ bila linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 3y' + 2y = 0$, tetapkan $x_1 = y, x_2 = y'$. Maka $x_1' = x_2$ dan $x_2' = -2x_1 - 3x_2$, atau $\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}' = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}$.<br><strong>Latihan:</strong> Ubah $y''' - 4y'' + 5y' - 2y = 0$ menjadi sistem tiga persamaan orde satu dalam bentuk matriks.<br><strong>Kunci:</strong> Dengan $x_1=y, x_2=y', x_3=y''$: $x_1'=x_2, x_2'=x_3, x_3'=2x_1 - 5x_2 + 4x_3$, matriks $A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 2 & -5 & 4 \end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekadar konversi representasi; teknik penyelesaian sistem dengan vektor eigen dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh materi Buku 36 dengan Bab 2 Buku 37. Sumber: Trench, <em>Elementary Differential Equations</em>, §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membalik tanda koefisien saat memindahkan suku $b y'$ dan $c y$ ke ruas kanan persamaan $x_2'$.</p>

  </details>

  <details>
  <summary><h3>B. Membaca titik tetap dari sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik keseimbangan (titik tetap) dari sistem hasil konversi dengan menyelesaikan $\mathbf{x}' = \mathbf{0}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keseimbangan $x_1' = 0$ dan $x_2' = 0$</li>
    <li>Makna fisis: kecepatan $y' = 0$ dan percepatan $y'' = 0$</li>
    <li>Ketunggalan titik tetap $(0, 0)$ saat $c \neq 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tetap (titik keseimbangan) sistem $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ adalah keadaan konstan di mana seluruh laju perubahan nol. Untuk sistem dari $ay'' + by' + cy = 0$, syarat $x_1' = x_2 = 0$ dan $x_2' = 0$ memberikan $-\frac{c}{a}x_1 = 0$, sehingga jika $c \neq 0$, satu-satunya titik tetap adalah $(0, 0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan seluruh ruas kiri turunan $x_1' = 0, x_2' = 0, \dots$.<br>2. Dari $x_2 = 0, \dots, x_n = 0$, substitusikan ke persamaan terakhir.<br>3. Selesaikan untuk posisi kesetimbangan $x_1 = y_{\text{eq}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem dari $y'' + 2y' + 5y = 10$ adalah $x_1' = x_2, x_2' = -5x_1 - 2x_2 + 10$. Syarat $x_1'=0 \Rightarrow x_2 = 0$ dan $x_2'=0 \Rightarrow -5x_1 + 10 = 0 \Rightarrow x_1 = 2$, jadi titik tetapnya $(y, y') = (2, 0)$.<br><strong>Latihan:</strong> Tentukan titik tetap dari sistem yang berasal dari $2y'' + 4y' + 12y = 36$.<br><strong>Kunci:</strong> $x_2 = 0$ dan $-6x_1 + 18 = 0 \Rightarrow x_1 = 3$, jadi titik tetapnya $(3, 0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi jenis titik tetap (simpul, spiral, pelana) secara mendalam menjadi cakupan Buku 37 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi tetap konstan dengan konsep kesetimbangan di Buku 37. Sumber: Paul's Online Math Notes, <em>Systems of Differential Equations</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa syarat $x_2 = y' = 0$ saat menafsirkan keseimbangan fisik, sehingga mengira titik dengan $y = 2$ dan $y' \neq 0$ sebagai keseimbangan.</p>

  </details>

  <details>
  <summary><h3>C. Kesepadanan akar dan kestabilan sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa nilai eigen matriks pendamping $A$ tepat sama dengan akar persamaan karakteristik PDB orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial karakteristik matriks $\det(A - \lambda I) = 0$</li>
    <li>Identitas $\lambda^2 + \frac{b}{a}\lambda + \frac{c}{a} = 0$</li>
    <li>Kesetaraan mutlak kriteria kestabilan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks pendamping $A = \begin{pmatrix} 0 & 1 \\ -c/a & -b/a \end{pmatrix}$, determinan $\det(A - \lambda I) = (-\lambda)(-\frac{b}{a} - \lambda) + \frac{c}{a} = \lambda^2 + \frac{b}{a}\lambda + \frac{c}{a} = 0$ identik dengan persamaan karakteristik $a r^2 + b r + c = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk matriks $A$ dari PDB homogen.<br>2. Hitung $\det(A - \lambda I) = 0$.<br>3. Verifikasi bahwa akar $\lambda$ sama persis dengan akar $r$, sehingga kriteria kestabilan $\operatorname{Re}(\lambda) < 0$ identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 5y' + 6y = 0$, $A = \begin{pmatrix} 0 & 1 \\ -6 & -5 \end{pmatrix}$ memiliki $\det(A - \lambda I) = \lambda(\lambda + 5) + 6 = \lambda^2 + 5\lambda + 6 = 0$, memberi nilai eigen $\lambda = -2, -3$ yang sama persis dengan akar karakteristiknya.<br><strong>Latihan:</strong> Hitung nilai eigen matriks $A$ hasil konversi $y'' + 2y' + 10y = 0$ dan bandingkan dengan akar karakteristiknya.<br><strong>Kunci:</strong> $A = \begin{pmatrix} 0 & 1 \\ -10 & -2 \end{pmatrix}$, $\det(A - \lambda I) = \lambda^2 + 2\lambda + 10 = 0 \Rightarrow \lambda = -1 \pm 3i$, identik dengan akar karakteristiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan vektor eigen dan eksponensial matriks $e^{At}$ dibahas penuh di Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan konsep Bab 13 dengan metode nilai eigen di Buku 37. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit IV: Linear Systems</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem matriks memiliki syarat kestabilan berbeda dari persamaan orde tinggi asalnya.</p>

  </details>

  <details>
  <summary><h3>D. Gambar fase sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca arah lintasan sederhana $(y(t), y'(t))$ di bidang fase untuk osilator tak teredam (elips/lingkaran) dan teredam (spiral menuju asal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal $y$ dan sumbu vertikal $v = y'$</li>
    <li>Arah gerak selalu ke kanan di setengah bidang atas ($v > 0$) dan ke kiri di bawah ($v < 0$)</li>
    <li>Kurva tertutup untuk $c = 0$ vs spiral masuk untuk $c > 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $y' = v$, setiap titik dengan $v > 0$ bergerak ke kanan ($y$ bertambah) dan dengan $v < 0$ bergerak ke kiri ($y$ berkurang). Untuk $y'' + \omega_0^2 y = 0$, kekekalan $\frac{1}{2}v^2 + \frac{1}{2}\omega_0^2 y^2 = E$ menghasilkan lintasan elips searah jarum jam; untuk $c > 0$, lintasan berpilin menuju $(0, 0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar sumbu $y$ (mendatar) dan $v = y'$ (tegak).<br>2. Tandai arah panah: ke kanan pada kuadran I–II ($v > 0$), ke kiri pada kuadran III–IV ($v < 0$).<br>3. Cocokkan bentuk kurva dengan jenis akar (elips untuk $\pm i\omega_0$, spiral masuk untuk $\alpha \pm i\beta$ dengan $\alpha < 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $y'' + 4y = 0$ dengan $(y(0), y'(0)) = (1, 0)$, energi $v^2 + 4y^2 = 4$ membentuk elips berpotongan di $(\pm 1, 0)$ dan $(0, \pm 2)$ yang berputar searah jarum jam.<br><strong>Latihan:</strong> Jelaskan bentuk lintasan di bidang fase $(y, y')$ dan arah putarannya untuk $y'' + 2y' + 10y = 0$.<br><strong>Kunci:</strong> Karena akar $-1 \pm 3i$ memiliki $\alpha = -1 < 0$, lintasan berupa spiral masuk menuju titik tetap $(0, 0)$ searah jarum jam (karena $y'=v > 0$ menggerakkan $y$ ke kanan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual saja; konstruksi potret fase lengkap (nullcline, garis eigen, titik pelana) dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kurva $(y, v)$ pada Bab 7B dengan potret fase Buku 37. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar arah putaran osilator harmonik berlawanan arah jarum jam pada bidang $(y, y')$, padahal saat $y' > 0$, $y$ harus bertambah (ke kanan).</p>

  </details>

  <details>
  <summary><h3>E. Apa yang dilanjutkan di Buku 37</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan batas kompetensi yang sudah tuntas di Buku 36 dan topik lanjutan yang akan dipelajari di Buku 37.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tuntas di Buku 36: PDB linear tunggal orde $n$, koefisien konstanta, Euler-Cauchy, aplikasi SDOF</li>
    <li>Dilanjutkan di Buku 37: sistem multivariabel saling terkait, metode matriks/nilai eigen, bidang fase lengkap, interaksi spesies dan pegas ganda</li>
    <li>Posisi cabang Persamaan Diferensial lanjut (deret Frobenius, Laplace penuh, PDP)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 36 membekali penyelesaian eksak PDB tunggal orde tinggi dan interpretasi fisisnya. Buku 37 memperluasnya ke sistem beberapa peubah tak bebas yang berevolusi bersama, baik linear maupun analisis kualitatif tak linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi penguasaan 3 pilar Buku 36 (karakteristik/Euler-Cauchy, tak homogen, aplikasi/kestabilan).<br>2. Identifikasi soal yang melibatkan dua atau lebih benda/simpal saling terkopel.<br>3. Alihkan soal terkopel ke kerangka sistem PDB di Buku 37.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Satu pegas-massa ($m y'' + c y' + k y = F(t)$) diselesaikan tuntas di Buku 36, sedangkan dua kereta terhubung tiga pegas ($m_1 y_1'' = \dots, m_2 y_2'' = \dots$) memerlukan sistem orde satu $4\times 4$ atau sistem orde dua terkopel di Buku 37.<br><strong>Latihan:</strong> Kelompokkan mana yang menjadi cakupan Buku 36 dan mana yang berlanjut ke Buku 37: (a) rangkaian seri satu simpal RLC, (b) dua tangki garam saling memompa, (c) balok kantilever beban merata.<br><strong>Kunci:</strong> (a) dan (c) tuntas di Buku 36; (b) merupakan sistem dua peubah saling terkopel sehingga masuk ke Buku 37.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 19 sebagai jembatan formal ke buku berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan ketat antara Buku 36 dan Buku 37. Sumber: Trench, <em>Elementary Differential Equations</em>, §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mereduksi sistem dua peubah terkopel secara paksa dengan rumus Buku 36 tanpa menyusun sistem matriks terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menganalisis dan Menafsirkan Solusi Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini memfokuskan diri pada satu alur studi kasus komprehensif berbasis model PDB linear orde dua berkoefisien konstanta (getaran teredam dengan gaya luar periodik), dari formulasi hingga simpulan terverifikasi.</p>

<p><strong>Catatan:</strong> Bab penutup ini mendemonstrasikan penyelesaian ujung-ke-ujung satu masalah terapan orde tinggi secara auditabel untuk memperkuat kesiapan pembaca memproduksi analisis serupa.</p>

  <details>
  <summary><h3>A. Merumuskan persoalan dan parameternya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan skenario sistem nyata lengkap dengan parameter SI, asumsi linearitas, dan masalah nilai awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario sistem peredam kejut mesin: $m, c, k, F_0, \omega$</li>
    <li>Penetapan syarat awal $(y(0), y'(0))$</li>
    <li>Pernyataan asumsi dan batas berlakunya model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan sebuah komponen bermassa $m = 1\text{ kg}$ bertumpu pada pegas $k = 10\text{ N/m}$ dan peredam $c = 2\text{ N}\cdot\text{s/m}$, menerima gaya getar $F(t) = 16\cos(2t)\text{ N}$ dari keadaan setimbang diam $y(0) = 0\text{ m}, y'(0) = 0\text{ m/s}$. Modelnya adalah $y'' + 2y' + 10y = 16\cos(2t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan seluruh parameter beserta satuannya ($m, c, k, F_0, \omega$).<br>2. Tulis persamaan gerak lengkap beserta syarat awal.<br>3. Catat asumsi: pegas elastis linear, redaman viskos murni, satu derajat kebebasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Model studi kasus: $y'' + 2y' + 10y = 16\cos(2t)$, $y(0) = 0, y'(0) = 0$, dengan $\omega_0 = \sqrt{10} \approx 3{,}162\text{ rad/s}$ dan $\omega = 2\text{ rad/s}$.<br><strong>Latihan:</strong> Hitung nilai redaman kritis $c_{\text{kritis}}$ dan rasio redaman $\zeta$ dari sistem studi kasus di atas.<br><strong>Kunci:</strong> $c_{\text{kritis}} = 2\sqrt{1(10)} = 2\sqrt{10} \approx 6{,}325\text{ N}\cdot\text{s/m}$, sehingga $\zeta = \frac{2}{2\sqrt{10}} = \frac{1}{\sqrt{10}} \approx 0{,}3162$ (teredam kurang).</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus dibatasi pada satu model SDOF linear; gangguan acak atau non-linear tidak dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengawali studi kasus terpadu menggunakan kerangka Bab 14A dan 14F. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai perhitungan solusi tanpa menuliskan definisi arah positif simpangan $y(t)$ dan kondisi awalnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan dan mengklasifikasikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung solusi homogen $y_h(t)$, solusi khusus $y_p(t)$, dan solusi lengkap $y(t)$ untuk studi kasus Bab 20A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar karakteristik $r = -1 \pm 3i$ ($\alpha = -1, \mu = 3$)</li>
    <li>Koefisien tak tentu $y_p = A\cos(2t) + B\sin(2t)$</li>
    <li>Penentuan $c_1, c_2$ dari $y(0)=0, y'(0)=0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $r^2 + 2r + 10 = 0$, diperoleh $r = -1 \pm 3i$ sehingga $y_h = e^{-t}(c_1\cos 3t + c_2\sin 3t)$. Substitusi $y_p = A\cos 2t + B\sin 2t$ memberi $(6A + 4B)\cos 2t + (-4A + 6B)\sin 2t = 16\cos 2t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan sistem $6A + 4B = 16$ dan $-4A + 6B = 0 \Rightarrow B = \frac{2}{3}A$, sehingga $(6 + \frac{8}{3})A = 16 \Rightarrow A = \frac{48}{26} = \frac{24}{13}$ dan $B = \frac{16}{13}$.<br>2. Bentuk $y(t) = e^{-t}(c_1\cos 3t + c_2\sin 3t) + \frac{24}{13}\cos 2t + \frac{16}{13}\sin 2t$.<br>3. Terapkan $y(0)=0 \Rightarrow c_1 = -\frac{24}{13}$ dan $y'(0)=0 \Rightarrow -c_1 + 3c_2 + \frac{32}{13} = 0 \Rightarrow 3c_2 = -\frac{56}{13} \Rightarrow c_2 = -\frac{56}{39}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Solusi lengkap eksak studi kasus adalah $y(t) = e^{-t}\left(-\frac{24}{13}\cos 3t - \frac{56}{39}\sin 3t\right) + \frac{24}{13}\cos 2t + \frac{16}{13}\sin 2t$.<br><strong>Latihan:</strong> Verifikasikan bahwa rumus $R(\omega) = \frac{F_0}{\sqrt{(k-m\omega^2)^2 + c^2\omega^2}}$ menghasilkan amplitudo tanggapan tetap yang sama dengan $\sqrt{A^2 + B^2}$.<br><strong>Kunci:</strong> $\sqrt{A^2+B^2} = \frac{\sqrt{24^2 + 16^2}}{13} = \frac{8\sqrt{13}}{13} = \frac{8}{\sqrt{13}}$; sedangkan $R(2) = \frac{16}{\sqrt{(10-4)^2 + 4^2}} = \frac{16}{\sqrt{52}} = \frac{16}{2\sqrt{13}} = \frac{8}{\sqrt{13}}$ (identik).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan pecahan eksak dipertahankan hingga akhir sebelum pembulatan desimal pada Subbab 20C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, Bab 6B, dan Bab 11B–11C pada satu kasus nyata. Sumber: MIT OpenCourseWare 18.03SC, <em>Unit II: Forced Second Order</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $A = \frac{24}{13}$ terlalu dini menjadi $1{,}8$ sehingga menimbulkan galat kumulatif pada $c_1, c_2$ dan uji $y'(0)$.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung besaran yang bermakna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung metrik kinerja teknik dari solusi studi kasus: amplitudo tetap, waktu tuntas transien, kuasi-periode, dan puncak resonansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo steady-state $R_{\text{ss}} = \frac{8}{\sqrt{13}} \approx 2{,}219\text{ m}$</li>
    <li>Skala waktu peluruhan transien $\tau = 1\text{ s}$ dan $t_s \approx 4\text{ s}$</li>
    <li>Frekuensi resonansi sistem $\omega_{\text{res}} = \sqrt{8} \approx 2{,}828\text{ rad/s}$ dan $R_{\max} = \frac{16}{6} \approx 2{,}667\text{ m}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Angka pecahan simbolik diterjemahkan menjadi besaran fisik terukur: kuasi-periode transien $T_d = \frac{2\pi}{3} \approx 2{,}094\text{ s}$, waktu tuntas transien $t_s \approx \frac{4}{|\alpha|} = 4\text{ s}$ (saat $e^{-4} \approx 0{,}0183$), dan amplitudo tetap $R_{\text{ss}} \approx 2{,}219\text{ m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R_{\text{ss}} = \sqrt{A^2 + B^2}$ dan sudut fase tetap $\phi = \arctan(B/A)$.<br>2. Hitung $t_s \approx 4/|\alpha|$ dan $T_d = 2\pi/\mu$.<br>3. Hitung $\omega_{\text{res}} = \sqrt{\omega_0^2 - \frac{c^2}{2m^2}}$ dan $R_{\max}$ untuk mengetahui jarak dari bahaya resonansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk studi kasus ini, $R_{\text{ss}} = \frac{8}{\sqrt{13}} \approx 2{,}219\text{ m}$, sudut keterlambatan fase $\phi = \arctan(16/24) = \arctan(2/3) \approx 0{,}588\text{ rad}$, dan pada $t = 4\text{ s}$ amplop transien sudah menyusut menjadi $1{,}83\%$ dari nilai awalnya.<br><strong>Latihan:</strong> Hitunglah rasio pembesaran terhadap simpangan statis $R_{\text{ss}} / (F_0/k)$ untuk studi kasus ini.<br><strong>Kunci:</strong> Simpangan statis $F_0/k = 16/10 = 1{,}6\text{ m}$, sehingga faktor pembesaran dinamisnya $\frac{2{,}2188}{1{,}6} = \frac{5}{\sqrt{13}} \approx 1{,}387$ kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan nilai puncak maksimum absolut selama masa transien dapat memerlukan evaluasi numerik $y'(t) = 0$ dan dibatasi pada estimasi analitik amplop.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 11C, 11E, dan 14B pada data studi kasus. Sumber: Trench, <em>Elementary Differential Equations</em>, §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\omega_0$ alih-alih $\omega_{\text{res}}$ saat melaporkan amplitudo maksimum sistem teredam terhadap variasi frekuensi.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan hasil secara fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan arti fisis setiap suku pada solusi lengkap $y(t)$ dalam konteks transien, steady-state, kestabilan, dan keselamatan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran suku transien $e^{-t}(\dots)$ menyesuaikan kondisi awal diam</li>
    <li>Peran suku tetap $\frac{8}{\sqrt{13}}\cos(2t - 0{,}588)$ mengikuti frekuensi gaya luar</li>
    <li>Kestabilan asimtotik menjamin sistem tak meledak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara fisik, meski sistem memiliki frekuensi alami $\sqrt{10} \approx 3{,}162\text{ rad/s}$, dalam jangka panjang ($t > 4\text{ s}$) sistem dipaksa berosilasi tepat pada frekuensi gaya luar $\omega = 2\text{ rad/s}$ dengan keterlambatan fase $0{,}588\text{ rad}$ ($33{,}7^\circ$) akibat redaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jelaskan bagaimana suku transien berangsur lenyap setelah $\approx 4\text{ s}$.<br>2. Jelaskan keterlambatan fase $\phi$ terhadap gaya luar $16\cos(2t)$.<br>3. Evaluasi jarak frekuensi kerja $\omega = 2$ terhadap $\omega_{\text{res}} \approx 2{,}828\text{ rad/s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Karena $\omega = 2\text{ rad/s}$ masih di bawah $\omega_{\text{res}} = 2{,}828\text{ rad/s}$, kenaikan frekuensi putaran motor menuju $2{,}83\text{ rad/s}$ akan memperbesar amplitudo dari $2{,}22\text{ m}$ menjadi $2{,}67\text{ m}$.<br><strong>Latihan:</strong> Apa yang terjadi secara fisik pada amplitudo tetap jika redaman $c$ digandakan dari $2$ menjadi $4\text{ N}\cdot\text{s/m}$ sementara $\omega = 2$ tetap?<br><strong>Kunci:</strong> $R(2) = \frac{16}{\sqrt{6^2 + (4\cdot 2)^2}} = \frac{16}{\sqrt{36 + 64}} = \frac{16}{10} = 1{,}6\text{ m}$ (amplitudo tetap menyusut $27{,}9\%$, tepat sama dengan simpangan statis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelelahan material akibat siklus beban berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil analitik dengan pemahaman rekayasa Bab 14D. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen berfrekuensi $\mu = 3\text{ rad/s}$ akan tetap terdengar/terukur selamanya, padahal komponen tersebut bagian dari transien yang meluruh.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dan simpulan studi kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit akhir menyeluruh terhadap solusi studi kasus dan menuliskan simpulan teknis yang ringkas serta dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi $y'' + 2y' + 10y = 16\cos(2t)$ untuk $y_p$ dan $y_h$</li>
    <li>Verifikasi $y(0) = 0$ dan $y'(0) = 0$</li>
    <li>Simpulan akhir terstruktur siap lapor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi akhir memastikan seluruh angka pada studi kasus konsisten secara internal: substitusi $y_p$ menghasilkan $16\cos(2t)$, $y_h$ menghasilkan $0$, syarat awal terpenuhi eksak, dan metrik fisis selaras dengan batas desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji $y(0) = -\frac{24}{13} + \frac{24}{13} = 0$.<br>2. Hitung $y'(0) = (-(-\frac{24}{13}) + 3(-\frac{56}{39})) + \frac{32}{13} = \frac{24 - 56 + 32}{13} = 0$.<br>3. Rangkum temuan utama dan rekomendasi desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Audit studi kasus: 'Model $y'' + 2y' + 10y = 16\cos(2t)$ ($y(0)=0, y'(0)=0$) bersifat stabil asimtotik ($r = -1 \pm 3i$, $\zeta \approx 0{,}316$), memiliki transien yang tuntas dalam $\approx 4\text{ s}$, dan tanggapan tetap beramplitudo $2{,}219\text{ m}$ pada frekuensi $2\text{ rad/s}$. Seluruh uji MNA ($y(0)=0, y'(0)=0$) dan rumus amplitudo terverifikasi eksak.'<br><strong>Latihan:</strong> Jika batas aman simpangan steady-state sistem adalah $1{,}8\text{ m}$, simpulkan apakah desain awal ($c=2$) layak atau perlu diubah (misalnya ke $c=4$ dari Subbab 20D).<br><strong>Kunci:</strong> Desain awal ($c=2$) tidak layak karena $R_{\text{ss}} \approx 2{,}219\text{ m} > 1{,}8\text{ m}$; menaikkan redaman menjadi $c=4\text{ N}\cdot\text{s/m}$ menurunkan $R_{\text{ss}}$ menjadi $1{,}6\text{ m} \le 1{,}8\text{ m}$ sehingga memenuhi syarat aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 36 sebelum transisi ke Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 36 dengan verifikasi auditabel yang mengikat seluruh bab 1–20. Sumber: Stewart, Clegg, & Watson, <em>Calculus: Early Transcendentals</em> 9e (2021), §17.1–§17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup studi kasus tanpa memverifikasi ulang turunan awal $y'(0)$, yang paling sering menjadi sumber kesalahan hitung tersembunyi.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 3</em> (Chapter 7: Second-Order Differential Equations, &sect;7.1&#8211;7.3). OpenStax, Rice University. <a href="https://openstax.org/books/calculus-volume-3/pages/7-1-second-order-linear-equations">https://openstax.org/books/calculus-volume-3/pages/7-1-second-order-linear-equations</a></li>
  <li>Stewart, J., Clegg, D. K., &amp; Watson, S. (2021). <em>Calculus: Early Transcendentals</em> (9th ed., Chapter 17: Second-Order Differential Equations, &sect;17.1&#8211;17.3). Cengage Learning.</li>
  <li>Dawkins, P. <em>Paul&#39;s Online Math Notes: Differential Equations</em> (Second Order DE&#39;s &amp; Higher Order DE&#39;s). Lamar University. <a href="https://tutorial.math.lamar.edu/classes/de/introsecondorder.aspx">https://tutorial.math.lamar.edu/classes/de/introsecondorder.aspx</a> dan <a href="https://tutorial.math.lamar.edu/classes/de/introhigherorder.aspx">https://tutorial.math.lamar.edu/classes/de/introhigherorder.aspx</a></li>
  <li>Trench, W. F. (2013). <em>Elementary Differential Equations with Boundary Value Problems</em> (Chapters 4, 5, 7, 9, &amp; 10). Trinity University / OpenTextBookStore. <a href="https://www.opentextbookstore.com/details.php?id=20">https://www.opentextbookstore.com/details.php?id=20</a></li>
  <li>MIT OpenCourseWare. (2011). <em>18.03SC Differential Equations</em> (Unit II: Second Order Constant Coefficient Linear Equations &amp; Unit IV: Linear Systems). Massachusetts Institute of Technology. <a href="https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/">https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/</a></li>
</ul>
