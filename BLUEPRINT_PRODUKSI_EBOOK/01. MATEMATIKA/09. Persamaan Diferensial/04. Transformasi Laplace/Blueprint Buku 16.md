<h1>Penyelesaian Sistem Linier dengan Transformasi Laplace</h1>

<p><strong>Identitas Buku:</strong> Bidang 01 Matematika | Cabang 09. Persamaan Diferensial | Rumpun 04. Transformasi Laplace | Buku 16 | Total: 18 Bab, 91 Subbab.</p>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Blueprint ini merancang pembahasan lengkap penyelesaian sistem persamaan diferensial linier koefisien konstan (dua dan tiga peubah) menggunakan transformasi Laplace, meliputi transformasi matriks $(sI-A)\mathbf{X}(s) = \mathbf{x}_0 + \mathbf{F}(s)$, sistem orde dua terkopel, sistem kaskade dan tertutup, eliminasi, aturan Cramer, invers matriks resolven, sistem berpembebanan luar (konstan, sinusoid, resonansi, langkah, impuls), pemisahan respon masukan-nol dan keadaan-nol, matriks fungsi transfer MIMO $G(s) = C(sI-A)^{-1}B + D$, konversi ODE orde tinggi ke sistem orde satu, penafsiran ranah waktu (layangan, beda fasa, nilai puncak), perilaku jangka panjang, hubungan dengan matriks eksponensial $e^{At}$, serta kajian kasus dua tangki dan dua loop rangkaian tergandeng. Transformasi dasar menjadi milik Buku 13; fungsi langkah dan impuls pada ODE tunggal menjadi milik Buku 14; konvolusi SISO menjadi milik Buku 15; sedangkan metode ruang fasa dan nilai eigen menjadi milik Rumpun 05.</p>

<details>
<summary><h2>Bab 1: Gagasan sistem diselesaikan dengan transformasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan mengubah sistem persamaan diferensial linier berpasangan (terkopel) menjadi sistem persamaan aljabar linier simultan di domain $s$, lengkap dengan syarat berlakunya dan perbandingan terhadap metode eliminasi maupun ruang fasa.</p>

  <details>
  <summary><h3>A. Dua persamaan simultan dalam satu langkah aljabar</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana sepasang ODE terkopel $x'(t), y'(t)$ berubah menjadi dua persamaan aljabar linier dalam $X(s), Y(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah sistem dua persamaan diferensial orde satu berpasangan menjadi bentuk aljabar linier di domain $s$ dan menjelaskan mengapa kedua peubah harus ditransformasi serentak [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pengertian sistem terkopel (coupled); transformasi serentak kedua persamaan; pengumpulan koefisien $X(s)$ dan $Y(s)$ di ruas kiri; pemindahan syarat awal dan gaya luar ke ruas kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem linier koefisien konstan dua peubah menggunakan notasi $X(s) = \mathcal{L}\{x(t)\}$ dan $Y(s) = \mathcal{L}\{y(t)\}$ dengan syarat awal $x(0) = x_0, y(0) = y_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sistem $x' = ax + by + f(t)$, $y' = cx + dy + g(t)$ bertransformasi menjadi $(s-a)X(s) - bY(s) = x_0 + F(s)$ dan $-cX(s) + (s-d)Y(s) = y_0 + G(s)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x' = 2x + y$ dan $y' = x + 2y$ dengan $x(0)=1, y(0)=0$. Transformasi memberi $(s-2)X - Y = 1$ dan $-X + (s-2)Y = 0$. Persamaan kedua langsung memberi $X = (s-2)Y$. Latihan: tuliskan sistem aljabar domain $s$ untuk $x' = -3x + 2y + 1$ dan $y' = x - 2y$ dengan $x(0)=0, y(0)=4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sistem linier berkoefisien konstan; sistem nonlinier tidak dapat diselesaikan langsung melalui aljabar Laplace.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan keterampilan transformasi turunan dari Buku 13 dan MNA tunggal dari Buku 14 menuju multi-peubah.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan persamaan pertama sendirian tanpa mentransformasi persamaan kedua, padahal $Y(s)$ tetap muncul sebagai peubah tak diketahui.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa Laplace unggul pada sistem bersyarat awal dan gaya luar</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan efisiensi metode transformasi Laplace terhadap metode eliminasi klasik dan metode nilai eigen untuk masalah nilai awal bersumber diskontinu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode paling tepat antara Laplace, eliminasi, dan nilai eigen berdasarkan ada tidaknya gaya luar diskontinu serta jumlah peubah [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Kelebihan Laplace: syarat awal otomatis masuk, gaya langkah/impuls langsung masuk, tidak perlu mencari konstanta integrasi di akhir; kelebihan ruang fasa/eigen: intuisi geometris lintasan (milik Rumpun 05).</p>
  <h4>Definisi &amp; notasi</h4><p>Laplace menghasilkan solusi <strong>khusus</strong> langsung dari syarat awal $(x_0, y_0)$, sedangkan metode eigen menghasilkan solusi <strong>umum</strong> dengan konstanta bebas $(c_1, c_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur perbandingan: $\text{ODE sistem} \xrightarrow{\mathcal{L}} \text{SPL aljabar} \xrightarrow{\text{Cramer/eliminasi}} (X(s), Y(s)) \xrightarrow{\mathcal{L}^{-1}} (x(t), y(t))$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem dua loop listrik yang diberi tegangan pulsa $10[u_1(t) - u_3(t)]$, metode Laplace menyelesaikan keduanya sekaligus dalam satu kali jalan, sedangkan metode eigen menuntut pemecahan tiga selang terpisah. Latihan: identifikasi metode terbaik untuk (a) sketsa potret fasa homogen; (b) sistem 2 tangki dengan katup buka-tutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi potret fasa atau analisis vektor eigen ruang waktu (menjadi milik Rumpun 05).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan Buku 16 sejak Bab 1 sehingga tidak tumpang tindih dengan Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Memakai Laplace untuk mencari solusi umum berparameter bebas padahal metode ini paling efisien untuk masalah nilai awal (MNA) tertentu.</p>
  </details>

  <details>
  <summary><h3>C. Syarat keberadaan dan keterpecahan unik sistem aljabar</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa determinan karakteristik $\Delta(s) = \det(sI - A)$ agar sistem aljabar memiliki solusi tunggal $(X(s), Y(s))$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung determinan polinomial $\Delta(s)$ dan memastikan bahwa sistem memiliki derajat polinomial yang sesuai dengan orde total sistem [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Definisi $\Delta(s) = (s-a)(s-d) - bc$; mengapa $\Delta(s)$ selalu berupa polinomial monik berderajat $2$ (untuk dua peubah orde satu) sehingga tidak pernah identik nol; makna akar $\Delta(s) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan sistem $\Delta(s) = \det\begin{pmatrix} s-a & -b \\ -c & s-d \end{pmatrix}$ identik dengan polinomial karakteristik matriks $A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta(s) = s^2 - (a+d)s + (ad - bc) = s^2 - \operatorname{tr}(A)s + \det(A)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $x' = 2x + y, y' = x + 2y$, $\Delta(s) = (s-2)^2 - 1 = s^2 - 4s + 3 = (s-1)(s-3)$. Nilai eigen implisitnya adalah $s = 1$ dan $s = 3$ (sama persis dengan akar $\Delta(s)$!). Latihan: hitung $\Delta(s)$ dan periksa akarnya untuk $x' = -x - 4y$ dan $y' = x - y$.</p>
  <h4>Batas Cakupan</h4><p>Teori aljabar ruang vektor dan diagonalisasi matriks $A$ mendalam dibahas di Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aljabar determinan dengan lokasi kutub fungsi transfer Buku 15 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada diagonal samping determinan (menulis $+bc$ alih-alih $-bc$).</p>
  </details>

  <details>
  <summary><h3>D. Konvensi notasi matriks dan vektor Laplace</h3></summary>

  <p><strong>Catatan:</strong> Menyiapkan notasi vektor $\mathbf{X}(s)$ dan matriks koefisien $(sI - A)$ agar penulisan sistem dua maupun tiga peubah tetap ringkas dan konsisten.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang sistem diferensial dalam bentuk ringkas $(sI - A)\mathbf{X}(s) = \mathbf{x}_0 + \mathbf{F}(s)$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Vektor keadaan $\mathbf{x}(t) = [x(t), y(t)]^T$; transformasi komponen-per-komponen $\mathbf{X}(s) = \mathcal{L}\{\mathbf{x}(t)\}$; matriks identitas $I$; vektor syarat awal $\mathbf{x}_0$ dan gaya $\mathbf{F}(s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi transformasi Laplace pada vektor dilakukan terhadap setiap elemennya secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{x}' = A\mathbf{x} + \mathbf{f}(t) \xrightarrow{\mathcal{L}} (sI - A)\mathbf{X}(s) = \mathbf{x}_0 + \mathbf{F}(s)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $x' = -2x + y + e^{-t}$ dan $y' = 3x - 4y$, tulis $A = \begin{pmatrix}-2 & 1 \\ 3 & -4\end{pmatrix}$, $sI - A = \begin{pmatrix}s+2 & -1 \\ -3 & s+4\end{pmatrix}$, $\mathbf{F}(s) = \begin{pmatrix}1/(s+1) \\ 0\end{pmatrix}$. Latihan: tulis bentuk $(sI - A)\mathbf{X}(s)$ untuk sistem 2 peubah dengan syarat awal $x(0)=2, y(0)=-1$.</p>
  <h4>Batas Cakupan</h4><p>Notasi matriks digunakan sekadar untuk kerapian aljabar domain $s$; tidak menghitung matriks eksponensial $e^{At}$ secara ruang waktu di bab ini (singgung ringkas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penulisan aturan Cramer di Bab 3 dan matriks fungsi transfer di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menulis matriks $A - sI$ di ruas kiri tetapi membiarkan $+\mathbf{x}_0$ di ruas kanan tanpa membalik tanda.</p>
  </details>

  <details>
  <summary><h3>E. Alur lima langkah penyelesaian sistem Laplace</h3></summary>

  <p><strong>Catatan:</strong> Merangkum SOP lima langkah baku dari sistem ODE hingga verifikasi substitusi kedua persamaan awal dan kedua syarat awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan protokol lima langkah (tulis matriks, transformasi, pecahkan aljabar, invers tiap peubah, verifikasi silang) secara disiplin [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Langkah 1: rapikan peubah ke ruas kiri; Langkah 2: transformasi semua persamaan; Langkah 3: selesaikan $X(s), Y(s)$; Langkah 4: invers terpisah; Langkah 5: cek $x(0), y(0)$ dan kedua ODE.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi wajib: jika $x(t)$ benar tetapi $y(t)$ salah, uji substitusi ke persamaan <strong>kedua</strong> langsung membongkar ketidakcocokan koefisien.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji mandiri: substitusikan $(x(t), y(t))$ ke kedua ODE sekaligus cek batas $x(0) = x_0$ dan $y(0) = y_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 1A, $(s-2)X-Y=1$ dan $-X+(s-2)Y=0$ memberi $Y(s) = \frac{1}{(s-1)(s-3)} = \frac{1}{2}(\frac{1}{s-3}-\frac{1}{s-1}) \implies y(t) = \frac{1}{2}(e^{3t}-e^t)$ dan $x(t) = \frac{1}{2}(e^{3t}+e^t)$. Cek: $x(0)=1, y(0)=0$; $x' = \frac{3}{2}e^{3t}+\frac{1}{2}e^t = 2x+y$ (benar!). Latihan: cek juga persamaan kedua $y' = x + 2y$.</p>
  <h4>Batas Cakupan</h4><p>Menjadi kerangka kerja standar untuk seluruh bab penyelesaian berikutnya (Bab 2 hingga Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan langsung melangkah ke detail transformasi sistem dua peubah di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa syarat awal $x(0)$ dan $y(0)$ tanpa menguji kopling silang $x' = ax + by$ dan $y' = cx + dy$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Mentransformasi sistem dua peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas seluruh bentuk sistem dua peubah yang umum dijumpai: sistem orde satu standar, sistem yang memuat turunan kedua ($x'', y''$), sistem dengan turunan silang ($x', y'$ di satu persamaan), serta sistem degenerasi.</p>

  <details>
  <summary><h3>A. Sistem orde satu normal dan penataan suku</h3></summary>

  <p><strong>Catatan:</strong> Melatih penataan ulang persamaan tercampur seperti $2x' - y + 3x = y' + 4$ menjadi bentuk baku $p_{11}(s)X(s) + p_{12}(s)Y(s) = R_1(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ulang setiap persamaan dua peubah orde satu menjadi matriks polinomial $2\times 2$ yang bersih tanpa kesalahan tanda [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pindahkan semua suku $x, x', y, y'$ ke ruas kiri dan semua fungsi waktu bebas ke ruas kanan; transformasi setiap suku; kumpulkan koefisien $X(s)$ dan $Y(s)$; kumpulkan konstanta syarat awal di ruas kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk operator umum sistem $2\times 2$ adalah $p_{11}(s)X + p_{12}(s)Y = R_1(s)$ dan $p_{21}(s)X + p_{22}(s)Y = R_2(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika persamaan memuat $a x' + b y' + c x + d y = f(t)$, maka transformasinya $(as+c)X(s) + (bs+d)Y(s) = F(s) + a x(0) + b y(0)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $2x' + y' + 3x = 4$ dan $x' - y' + 2y = 0$ dengan $x(0)=1, y(0)=-1$. Persamaan 1: $(2s+3)X + sY = \frac{4}{s} + 2(1) + 1(-1) = \frac{4}{s} + 1$. Persamaan 2: $sX + (-s+2)Y = 1(1) - 1(-1) = 2$. Latihan: susun bentuk $2\times 2$ untuk $x' + 2y' + x - y = e^{-t}$ dan $3x' + y' + 2y = 0$, syarat awal nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya melakukan transformasi ke domain $s$; penyelesaian aljabar dilakukan pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 1A ke kasus ketika kedua persamaan mengandung turunan silang $x'$ dan $y'$.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku syarat awal $-y(0)$ saat ada $-y'$ di dalam persamaan pertama.</p>
  </details>

  <details>
  <summary><h3>B. Sistem dua peubah orde dua (dua pegas tergandeng)</h3></summary>

  <p><strong>Catatan:</strong> Mentransformasi sistem dua persamaan orde dua seperti $m_1 x'' = -k_1 x + k_2(y-x)$ dan $m_2 y'' = -k_2(y-x) - k_3 y$ ke domain $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mentransformasi sistem orde dua berpasangan dengan empat syarat awal ($x_0, x'_0, y_0, y'_0$) dan memperoleh determinan berderajat empat [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Rumus $\mathcal{L}\{x''\} = s^2 X - s x_0 - x'_0$ dan $\mathcal{L}\{y''\} = s^2 Y - s y_0 - y'_0$; penyusunan matriks kuadratik $(m_1 s^2 + k_1 + k_2)X - k_2 Y = R_1(s)$; pemfaktoran $\Delta(s)$ menjadi dua mode normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem dua massa tergandeng tak teredam, determinan $\Delta(s)$ adalah polinomial kuadrat dalam $s^2$ (berderajat $4$ dalam $s$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$(m_1 s^2 + k_1 + k_2)X - k_2 Y = m_1(sx_0 + x'_0) + F_1(s)$ dan $-k_2 X + (m_2 s^2 + k_2 + k_3)Y = m_2(sy_0 + y'_0) + F_2(s)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua massa simetris $m_1 = m_2 = 1, k_1 = k_2 = k_3 = 1$ ($x_0=1, y_0=0, x'_0=y'_0=0$): $(s^2+2)X - Y = s$ dan $-X + (s^2+2)Y = 0$. Determinan: $\Delta(s) = (s^2+2)^2 - 1 = (s^2+1)(s^2+3)$ (dua frekuensi alami: $\omega_1 = 1$ dan $\omega_2 = \sqrt{3}$!). Latihan: tuliskan matriks $2\times 2$ dan $\Delta(s)$ untuk $x'' = 2(y-x)$ dan $y'' = -2(y-x)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembentukan matriks $2\times 2$; penyelesaian invers dua mode normal diselesaikan penuh di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan pegas Buku 14 ke kasus dua derajat kebebasan (2-DOF).</p>
  <h4>Kesalahan umum</h4><p>Menulis koefisien $-k_2(y-x)$ terbalik tanda sehingga menghasilkan mode tak stabil palsu pada sistem pegas pasif.</p>
  </details>

  <details>
  <summary><h3>C. Sistem berpasangan asimetris dan turunan orde campuran</h3></summary>

  <p><strong>Catatan:</strong> Menangani sistem di mana satu persamaan berorde dua dan persamaan lainnya berorde satu (seperti model RLC atau motor DC dengan beban termal).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan derajat total sistem dari determinan $\Delta(s)$ ketika orde masing-masing persamaan berbeda [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Contoh sistem $x'' + 2x' + y = f(t)$ dan $y' + 3y - x' = 0$; pengenalan orde total $= 3$ (bukan $4$); pengecekan kecocokan jumlah syarat awal yang dibutuhkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah syarat awal yang diperlukan selalu tepat sama dengan derajat polinomial determinan $\Delta(s)$ (asalkan sistem tak singular).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk orde campuran $2$ dan $1$: $\Delta(s) = \det\begin{pmatrix} s^2+2s & 1 \\ -s & s+3 \end{pmatrix} = s^3 + 5s^2 + 7s$ (derajat $3$) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $x(0)=0, x'(0)=1, y(0)=0$: persamaan 1 memberi $(s^2+2s)X + Y = 1$, persamaan 2 memberi $-sX + (s+3)Y = 0$. Terlihat tepat $3$ syarat awal masuk ke ruas kanan. Latihan: hitung derajat $\Delta(s)$ dan banyaknya syarat awal yang dibutuhkan untuk $x'' + y' = 0$ dan $y' + x = 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem DAE (differential-algebraic equations) indeks tinggi yang memiliki $\Delta(s)$ berderajat lebih rendah dari jumlah turunan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan Bab 2A-2B untuk pemodelan teknik lintas fisika.</p>
  <h4>Kesalahan umum</h4><p>Memberikan syarat awal $y'(0)$ palsu pada persamaan kedua yang sebenarnya hanya memuat turunan pertama $y'$.</p>
  </details>

  <details>
  <summary><h3>D. Sistem degenerasi dan kasus determinan turun derajat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus khusus ketika koefisien turunan saling bergantung linier (mis. $x' + y' = f$ dan $x' + y' + x = g$) sehingga memunculkan kendala aljabar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali sistem degenerasi dari turunnya derajat $\Delta(s)$ dan memeriksa syarat konsistensi nilai awal [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Pengertian ketergantungan linier baris turunan tertinggi; munculnya fungsi impuls $\delta(t)$ bila syarat awal melanggar kendala aljabar; kasus khusus $\Delta(s) \equiv 0$ (sistem tak unik/inkonsisten).</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu sistem dikatakan degenerasi jika $\deg\Delta(s)$ lebih kecil daripada jumlah orde tertinggi tiap persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $x' + y' = f(t)$ dan $x + y = g(t)$: perhatikan $f(t)$ harus sama dengan $g'(t)$ agar konsisten [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x' + y' + x = 1$ dan $x' + y' + y = 0$ ($x(0)=0, y(0)=0$). Kurangkan kedua persamaan: $x - y = 1$, sehingga pada $t=0$ seharusnya $x(0)-y(0)=1$, bertentangan dengan syarat awal nol! Transformasi Laplace otomatis mengungkap ketakkonsistenan ini melalui suku konstanta di $X(s)$ dan $Y(s)$ (muncul $\delta(t)$). Latihan: hitung $\Delta(s)$ untuk $x' + y' = 0$ dan $2x' + 2y' + x = 1$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teori DAE formal berada di luar cakupan buku; fokus pada deteksi dini kesalahan pemodelan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kewaspadaan aljabar sebelum melangkah ke aturan Cramer di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontradiksi syarat awal dan terus menghitung pecahan parsial dari sistem degenerasi.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi dimensi dan kopling sebelum solusi aljabar</h3></summary>

  <p><strong>Catatan:</strong> Membuat daftar periksa tiga langkah (cek satuan tiap baris, cek tanda syarat awal, cek kopling silang) sebelum menghitung $X(s)$ dan $Y(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit kebenaran sistem aljabar domain $s$ dalam satu menit untuk menghindari kesalahan hitung panjang di Bab 3 dan 4 [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Pengecekan bahwa seluruh suku dalam satu baris matriks memiliki satuan identik; uji cepat bahwa saat parameter kopling dinolkan, sistem terpecah menjadi dua ODE independen yang dikenal.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat kopling $b = c = 0$, matriks $(sI - A)$ menjadi diagonal dan $\Delta(s) = (s - a)(s - d)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kopling nol: tetapkan $p_{12} = p_{21} = 0$, maka harus kembali ke $X(s) = R_1(s)/p_{11}(s)$ dan $Y(s) = R_2(s)/p_{22}(s)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 2B, bila pegas tengah diputus ($k_2 = 0$), persamaan langsung terpisah menjadi $(m_1 s^2 + k_1)X = R_1$ dan $(m_2 s^2 + k_3)Y = R_2$ (dua osilator bebas!). Latihan: lakukan uji kopling nol pada Contoh 2A.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi substitusi akhir di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan jaminan mutu sebelum menyelesaikan sistem aljabar pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan aturan Cramer pada matriks yang salah tanda sejak tahap transformasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menyelesaikan aljabar keluaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tiga metode aljabar untuk mengisolasi $X(s)$ dan $Y(s)$ dari sistem $2\times 2$: eliminasi-substitusi, aturan Cramer, dan invers matriks $2\times 2$, termasuk strategi penyederhanaan pembilang.</p>

  <details>
  <summary><h3>A. Metode eliminasi dan substitusi langsung</h3></summary>

  <p><strong>Catatan:</strong> Mengisolasi salah satu peubah dari persamaan terpendek lalu menyubstitusikannya ke persamaan lainnya untuk memperoleh $X(s)$ atau $Y(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan eliminasi paling cepat pada sistem $2\times 2$ agar menghindari ekspansi polinomial yang tak perlu [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Kapan eliminasi lebih cepat daripada Cramer (ketika salah satu koefisien bernilai $1$, $-1$, atau $0$); mendapatkan peubah kedua lewat hubungan aljabar sederhana dibanding menghitung ulang determinan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem $2\times 2$, setelah satu peubah $X(s)$ ditemukan, peubah kedua $Y(s)$ selalu dapat dihitung dari satu persamaan asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $-cX + (s-d)Y = R_2$, maka setelah $X(s)$ diketahui, $Y(s) = \frac{R_2 + cX(s)}{s - d}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(s+2)X - Y = 1$ dan $-X + (s+2)Y = 0$. Dari persamaan kedua, $X = (s+2)Y$. Substitusi ke persamaan pertama: $[(s+2)^2 - 1]Y = 1 \implies Y(s) = \frac{1}{(s+1)(s+3)}$ dan langsung $X(s) = \frac{s+2}{(s+1)(s+3)}$. Latihan: selesaikan $(s+3)X - 2Y = 2$ dan $X + sY = 1/s$ dengan eliminasi.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem $3\times 3$ yang padat, aturan Cramer atau eliminasi Gauss lebih sistematis (Bab 5).</p>
  <h4>Keterkaitan</h4><p>Memakai langsung hasil matriks Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Melakukan invers penuh $Y(s)$ lebih dahulu lalu menyubstitusikan fungsi waktu $y(t)$ ke persamaan lain, atau melakukan kesalahan pembagian $(s-d)$ di akhir.</p>
  </details>

  <details>
  <summary><h3>B. Aturan Cramer untuk sistem dua peubah</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan determinan pembilang $\Delta_X(s), \Delta_Y(s)$ dan determinan penyebut $\Delta(s)$ untuk menulis $X(s) = \Delta_X/\Delta$ dan $Y(s) = \Delta_Y/\Delta$ secara sistematis.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan Cramer $2\times 2$ secara cepat dan memfaktorkan faktor bersama jika muncul pembatalan [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pembentukan matriks pengganti kolom 1 (untuk $X$) dan kolom 2 (untuk $Y$) dengan vektor ruas kanan $\mathbf{R}(s)$; pemeliharaan penyebut sama $\Delta(s)$ bagi kedua peubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan Cramer untuk $P(s)\mathbf{X}(s) = \mathbf{R}(s)$ menyatakan $X(s) = \Delta_X(s)/\Delta(s)$ dan $Y(s) = \Delta_Y(s)/\Delta(s)$ dengan $\Delta(s) = \det P(s) \ne 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta_X = \det\begin{pmatrix} R_1 & p_{12} \\ R_2 & p_{22} \end{pmatrix}$, $\Delta_Y = \det\begin{pmatrix} p_{11} & R_1 \\ p_{21} & R_2 \end{pmatrix}$, $X = \frac{\Delta_X}{\Delta}$, $Y = \frac{\Delta_Y}{\Delta}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(s+1)X - 2Y = 1$ dan $-X + (s+2)Y = 3$. $\Delta = (s+1)(s+2) - 2 = s^2 + 3s = s(s+3)$. $\Delta_X = 1(s+2) - (-2)(3) = s + 8$. $\Delta_Y = (s+1)(3) - (-1)(1) = 3s + 4$. Maka $X(s) = \frac{s+8}{s(s+3)}$ dan $Y(s) = \frac{3s+4}{s(s+3)}$. Latihan: terapkan aturan Cramer pada Contoh 2B.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem persegi $2\times 2$; perluasan $3\times 3$ dikerjakan di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat aljabar utama bagi pembentukan matriks fungsi transfer di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Salah mengganti kolom saat menyusun $\Delta_Y$ (menukar vektor $\mathbf{R}$ ke kolom pertama alih-alih kolom kedua).</p>
  </details>

  <details>
  <summary><h3>C. Invers matriks $2\times 2$ dan pemisahan kontribusi sumber</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan rumus invers eksplisit $P(s)^{-1} = \frac{1}{\Delta(s)} \operatorname{adj}(P(s))$ untuk memisahkan pengaruh syarat awal dan masing-masing gaya luar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P(s)^{-1}$ dan menggunakannya untuk melihat secara transparan bagaimana tiap syarat awal dan input memengaruhi $X(s)$ dan $Y(s)$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Rumus adjoin $2\times 2$; perkalian matriks $\mathbf{X}(s) = P(s)^{-1}[\mathbf{x}_0 + \mathbf{F}(s)]$; keunggulan ketika gaya luar $\mathbf{F}(s)$ diganti-ganti berulang kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $P = \begin{pmatrix} p_{11} & p_{12} \\ p_{21} & p_{22} \end{pmatrix}$, inversnya adalah $P^{-1} = \frac{1}{\Delta}\begin{pmatrix} p_{22} & -p_{12} \\ -p_{21} & p_{11} \end{pmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\begin{pmatrix} X(s) \\ Y(s) \end{pmatrix} = \frac{1}{\Delta(s)}\begin{pmatrix} p_{22} & -p_{12} \\ -p_{21} & p_{11} \end{pmatrix}\begin{pmatrix} x_0 + F_1(s) \\ y_0 + F_2(s) \end{pmatrix}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari Bab 3B ($p_{11}=s+1, p_{12}=-2, p_{21}=-1, p_{22}=s+2$), $P^{-1} = \frac{1}{s(s+3)}\begin{pmatrix} s+2 & 2 \\ 1 & s+1 \end{pmatrix}$. Cek perkalian $P P^{-1} = I$. Ini langsung memperlihatkan bahwa jika $x_0 = 1, y_0 = 0$, maka $X = \frac{s+2}{s(s+3)}$ dan $Y = \frac{1}{s(s+3)}$. Latihan: hitung $P^{-1}$ untuk sistem $x' = -2x + y, y' = -5x + 2y$.</p>
  <h4>Batas Cakupan</h4><p>Hanya efisien untuk ukuran $2\times 2$; untuk $3\times 3$ lihat Bab 5 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi definisi matriks fungsi transfer $G(s) = C(sI-A)^{-1}B$ di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa menukar elemen diagonal utama $(p_{11}, p_{22})$ atau lupa membalik tanda elemen diagonal samping $(p_{12}, p_{21})$.</p>
  </details>

  <details>
  <summary><h3>D. Memanfaatkan struktur blok dan pemfaktoran $\Delta(s)$</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan penyebut bersama $\Delta(s)$ melalui pemfaktoran dan memeriksa apakah ada faktor persekutuan dengan $\Delta_X$ atau $\Delta_Y$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan $\Delta(s)$ derajat dua hingga empat serta menyederhanakan faktor bersama sebelum melakukan pecahan parsial [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran $(s-r_1)(s-r_2)$ dan pelengkapan kuadrat; pembatalan faktor umum pada sistem simetris; pemisahan suku syarat awal dan suku eksponensial $e^{-cs}$ di pembilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila suatu gaya luar hanya masuk ke persamaan pertama dengan faktor $e^{-cs}$, pisahkan blok tanpa tunda dari blok $e^{-cs}$ di dalam $\Delta_X$ dan $\Delta_Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemisahan blok wajib: $X(s) = \frac{N_{X,0}(s)}{\Delta(s)} + e^{-cs}\frac{N_{X,c}(s)}{\Delta(s)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem simetris Bab 2B, $(s^2+2)X - Y = s$ dan $-X + (s^2+2)Y = 0$: $\Delta = (s^2+1)(s^2+3)$. Pecahan parsial langsung memakai $u = s^2$: $\frac{1}{(u+1)(u+3)} = \frac{1}{2}(\frac{1}{u+1} - \frac{1}{u+3})$, sehingga dengan $\Delta_Y = s$ diperoleh langsung $Y(s) = \frac{s}{2}\left(\frac{1}{s^2+1} - \frac{1}{s^2+3}\right)$. Latihan: faktorkan $\Delta(s) = s^4 + 5s^2 + 4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani pembatalan yang aman; untuk sistem tak stabil, tetap tandai akar yang dibatalkan sesuai peringatan Buku 15 Bab 13D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aljabar Bab 3A-3C dengan dekomposisi invers di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Tidak memfaktorkan $\Delta(s)$ dengan substitusi $u = s^2$ pada sistem pegas simetris sehingga melakukan pecahan parsial derajat empat yang jauh lebih panjang.</p>
  </details>

  <details>
  <summary><h3>E. Uji nilai awal dan nilai akhir langsung pada $X(s), Y(s)$</h3></summary>

  <p><strong>Catatan:</strong> Menguji aljabar $X(s)$ dan $Y(s)$ sebelum melakukan invers memakai $\lim_{s\to\infty} s X(s) = x(0)$ dan $\lim_{s\to\infty} s Y(s) = y(0)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangkap kesalahan aljabar Cramer atau eliminasi dalam hitungan detik menggunakan Teorema Nilai Awal [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Uji $\lim_{s\to\infty} s X(s) = x_0$ dan $\lim_{s\to\infty} s Y(s) = y_0$; uji keseimbangan akhir $A\mathbf{x}_{ss} + \mathbf{f}_{ss} = 0$ jika seluruh akar $\Delta(s)$ di separuh bidang kiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji wajib sebelum pecahan parsial: pastikan derajat pembilang $\Delta_X$ lebih kecil tepat satu daripada $\Delta$ (bila $x_0 \ne 0$) dengan rasio koefisien tertinggi sama dengan $x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib lulus: $\lim_{s\to\infty} s X(s) = x_0$ dan $\lim_{s\to\infty} s Y(s) = y_0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji Bab 3B ($x_0 = 1, y_0 = 3$): $X(s) = \frac{s+8}{s(s+3)} \implies \lim s X(s) = 1 = x_0$ (lulus!). $Y(s) = \frac{3s+4}{s(s+3)} \implies \lim s Y(s) = 3 = y_0$ (lulus!). Jika salah tanda di determinan menghasilkan $3s-4$, batasnya tetap $3$, namun uji kedua $x'(0) = -x_0 + 2y_0 = 5$ dari $\lim s[sX(s)-x_0] = 8 - 3 = 5$ (lulus!). Latihan: cek $x(0)$ dan $y(0)$ pada $X = \frac{s^2+2s}{s^4+4s^2+3}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai saringan kesalahan aljabar sebelum proses invers di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjamin $X(s), Y(s)$ bebas kesalahan sebelum diinvers di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Meneruskan perhitungan pecahan parsial yang panjang padahal uji sederhana $s X(s) \to x_0$ sudah gagal sejak awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Invers untuk tiap peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pemulihan $x(t)$ dan $y(t)$ dari $X(s)$ dan $Y(s)$ dengan dua strategi utama: menginvers keduanya via pecahan parsial atau menginvers satu peubah lalu menurunkan peubah kedua memakai persamaan asal.</p>

  <details>
  <summary><h3>A. Invers paralel melalui pecahan parsial</h3></summary>

  <p><strong>Catatan:</strong> Melakukan dekomposisi pecahan parsial untuk $X(s)$ dan $Y(s)$ secara terpisah ketika keduanya berbagi penyebut $\Delta(s)$ yang sama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan faktorisasi penyebut yang sama untuk menginvers kedua peubah untuk kasus akar real berbeda, berulang, dan kompleks [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Berbagi kerangka pecahan parsial; penyelesaian untuk $X(s)$ dan $Y(s)$ di Contoh 3B; perbandingan koefisien mode eksponensial/osilasi pada kedua peubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $X(s)$ dan $Y(s)$ berbagi penyebut $\Delta(s)$ (saat tak ada gaya luar), keduanya memuat mode-mode waktu yang persis sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh umum: jika $X(s) = \frac{A_1}{s+r_1} + \frac{A_2}{s+r_2}$ dan $Y(s) = \frac{B_1}{s+r_1} + \frac{B_2}{s+r_2}$, maka kedua solusi adalah kombinasi linier dari $e^{-r_1 t}$ dan $e^{-r_2 t}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh dari Bab 3B: $X(s) = \frac{s+8}{s(s+3)} = \frac{8/3}{s} - \frac{5/3}{s+3} \implies x(t) = \frac{8}{3} - \frac{5}{3}e^{-3t}$. $Y(s) = \frac{3s+4}{s(s+3)} = \frac{4/3}{s} + \frac{5/3}{s+3} \implies y(t) = \frac{4}{3} + \frac{5}{3}e^{-3t}$. Cek di $t=0$: $x(0)=1, y(0)=3$. Latihan: invers $X(s) = \frac{s+2}{(s+1)(s+3)}$ dan $Y(s) = \frac{1}{(s+1)(s+3)}$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan teknik pecahan parsial murni dari Buku 13; bila ada faktor $e^{-cs}$ terapkan pergeseran waktu Buku 14.</p>
  <h4>Keterkaitan</h4><p>Langsung mengeksekusi hasil aljabar Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis penyebut yang berbeda saat menghitung pecahan parsial $Y(s)$ padahal penyebutnya tetap $\Delta(s)$.</p>
  </details>

  <details>
  <summary><h3>B. Trik hemat: invers satu peubah lalu substitusi ke ODE</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menghemat separuh pekerjaan pecahan parsial dengan hanya menginvers $x(t)$ lalu menghitung $y(t)$ langsung dari $y = \frac{1}{b}(x' - ax - f(t))$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih peubah paling sederhana untuk diinvers lebih dulu lalu menurunkan peubah pasangannya menggunakan aljabar diferensial [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pemilihan peubah dengan pembilang paling pendek; substitusi $x(t)$ dan $x'(t)$ ke persamaan yang memuat $y$ tanpa $y'$; verifikasi dengan persamaan kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika persamaan pertama berbentuk $x' = ax + by + f(t)$ dengan $b \ne 0$, maka $y(t) = \frac{1}{b}[x'(t) - a x(t) - f(t)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh dari Contoh 3B ($x' + x - 2y = 0$): cukup invers $x(t) = \frac{8}{3} - \frac{5}{3}e^{-3t}$, hitung $x'(t) = 5e^{-3t}$, lalu $y(t) = \frac{1}{2}(x' + x) = \frac{1}{2}(\frac{8}{3} + \frac{10}{3}e^{-3t}) = \frac{4}{3} + \frac{5}{3}e^{-3t}$ (cocok 100%!) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem pegas simetris Bab 3D, $Y(s) = \frac{s}{2}(\frac{1}{s^2+1}-\frac{1}{s^2+3}) \implies y(t) = \frac{1}{2}(\cos t - \cos\sqrt{3}t)$. Dari $x = y'' + 2y$: $x(t) = \frac{1}{2}(-\cos t + 3\cos\sqrt{3}t) + (\cos t - \cos\sqrt{3}t) = \frac{1}{2}(\cos t + \cos\sqrt{3}t)$. Jauh lebih cepat! Latihan: gunakan trik ini pada sistem $x' = 2x - y, y' = 4x - 2y$, $x(0)=1, y(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Trik ini kurang aman bila $f(t)$ memuat impuls $\delta(t)$ atau lonjakan yang memunculkan turunan distribusi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan efisiensi tinggi dibandingkan menginvers kedua peubah secara terpisah.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan trik turunan pada $x(t)$ ketika koefisien $b$ bernilai nol atau ketika ada $y'$ yang tidak dapat diisolasi secara aljabar.</p>
  </details>

  <details>
  <summary><h3>C. Invers kasus akar kompleks (osilasi terkopel)</h3></summary>

  <p><strong>Catatan:</strong> Menginvers $X(s)$ dan $Y(s)$ ketika $\Delta(s)$ memuat pasangan akar kompleks konjugat $(s+\alpha)^2 + \omega^2$ sehingga kedua peubah berosilasi dengan beda fasa.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pelengkapan kuadrat untuk kedua peubah secara konsisten dan menentukan beda fasa antara $x(t)$ dan $y(t)$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Pelengkapan kuadrat pada $\Delta(s)$; pemisahan bagian $(s+\alpha)$ (cosinus) dan konstanta (sinus); interpretasi selisih fasa antara dua gelombang teredam.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua peubah dengan penyebut $(s+\alpha)^2 + \omega^2$ berosilasi pada frekuensi $\omega$ dan selubung $e^{-\alpha t}$ yang sama, namun umumnya berbeda amplitudo dan fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $H_c(s) = \frac{A(s+\alpha) + B\omega}{(s+\alpha)^2 + \omega^2}$: inversnya $e^{-\alpha t}[A\cos(\omega t) + B\sin(\omega t)]$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x' = -x - 2y$, $y' = 2x - y$ dengan $x(0)=1, y(0)=0$. $(s+1)X + 2Y = 1$, $-2X + (s+1)Y = 0$. $\Delta = (s+1)^2 + 4$. Maka $X = \frac{s+1}{(s+1)^2+4} \implies x(t) = e^{-t}\cos(2t)$ dan $Y = \frac{2}{(s+1)^2+4} \implies y(t) = e^{-t}\sin(2t)$ (beda fasa $90^\circ$). Latihan: selesaikan $x' = -2x + y, y' = -5x + 2y$, $x(0)=1, y(0)=1$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada invers aljabar domain $s$; sketsa lintasan spiral $(x(t), y(t))$ pada bidang fasa adalah materi Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pelengkapan kuadrat Buku 13 dengan trik Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengubah hanya salah satu peubah dengan pergeseran $(s+\alpha)$ sementara peubah pasangannya lupa dikalikan $e^{-\alpha t}$.</p>
  </details>

  <details>
  <summary><h3>D. Invers kasus akar kembar dan kemunculan suku $t e^{-rt}$</h3></summary>

  <p><strong>Catatan:</strong> Menangani sistem cacat (defective matrix) dengan akar karakteristik kembar $(s+r)^2$ yang menghasilkan suku $t e^{-rt}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendekomposisi $X(s)$ dan $Y(s)$ berpenyebut $(s+r)^2$ dengan tepat dan memverifikasi bahwa koefisien $t e^{-rt}$ muncul di salah satu atau kedua peubah [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Ekspansi $\frac{A}{s+r} + \frac{B}{(s+r)^2}$; mengapa transformasi Laplace tidak membutuhkan pencarian vektor eigen tergeneralisasi (generalized eigenvector) seperti metode ruang fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila matriks $A$ berakar kembar $-r$ dan tak dapat didiagonalisasi, Laplace secara otomatis memunculkan suku $\frac{B}{(s+r)^2} \mapsto B t e^{-rt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem $x' = 3x - y, y' = x + y$ ($x_0=1, y_0=0$): $\Delta = (s-2)^2$, $X = \frac{s-1}{(s-2)^2} = \frac{1}{s-2} + \frac{1}{(s-2)^2}$, $Y = \frac{1}{(s-2)^2}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh lanjutan: langsung diperoleh $x(t) = (1 + t)e^{2t}$ dan $y(t) = t e^{2t}$. Cek: $x(0)=1, y(0)=0$; $x' = (1+2+2t)e^{2t} = (3+2t)e^{2t} = 3x - y$ (cocok!). Latihan: selesaikan $x' = -x + y, y' = -y$ dengan $x(0)=0, y(0)=2$.</p>
  <h4>Batas Cakupan</h4><p>Keunggulan praktis Laplace atas teori Jordan canonical form; teori ruang fasa Jordan tetap milik Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan menyeluruh Laplace pada kasus akar berulang orde dua.</p>
  <h4>Kesalahan umum</h4><p>Menganggap akar kembar $(s-2)^2$ pasti hanya menghasilkan $e^{2t}$ dan lupa suku orde kedua $\frac{B}{(s-2)^2}$.</p>
  </details>

  <details>
  <summary><h3>E. Uji silang substitusi penuh pada kedua persamaan</h3></summary>

  <p><strong>Catatan:</strong> Membangun kebiasaan memeriksa solusi akhir $(x(t), y(t))$ dengan menyubstitusikannya ke kedua persamaan diferensial asli dan kedua syarat awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi pasangan solusi $(x(t), y(t))$ secara mandiri hingga tingkat keyakinan penuh tanpa kunci jawaban [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Checklist 4 titik uji: $x(0)=x_0$, $y(0)=y_0$, ODE 1 terpenuhi identitasnya, ODE 2 terpenuhi identitasnya; contoh menangkap kesalahan tanda koefisien silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji substitusi merupakan syarat cukup untuk membuktikan kebenaran mutlak solusi MNA sistem linier (berkat teorema ketunggalan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib cek empat persamaan: (1) $x(0)=x_0$; (2) $y(0)=y_0$; (3) $x'(t) \equiv ax+by+f$; (4) $y'(t) \equiv cx+dy+g$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi solusi Contoh 4C ($x = e^{-t}\cos 2t, y = e^{-t}\sin 2t$): $x(0)=1, y(0)=0$. $x' = -e^{-t}\cos 2t - 2e^{-t}\sin 2t = -x - 2y$ (benar!). $y' = -e^{-t}\sin 2t + 2e^{-t}\cos 2t = 2x - y$ (benar!). Latihan: lakukan 4 uji pada hasil Latihan 4D.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum memperluas dimensi sistem menjadi tiga peubah pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjamin seluruh hasil sistem dua peubah valid sebelum masuk ke sistem tiga peubah (Bab 5) dan pembebanan luar (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa ODE 1 dan mengasumsikan ODE 2 otomatis benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem tiga peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas transformasi Laplace ke sistem linier $3\times 3$ ($x, y, z$), menekankan struktur jarang (sparse), aturan Sarrus untuk determinan $3\times 3$, dan pemanfaatan substitusi berantai untuk menghemat perhitungan.</p>

  <details>
  <summary><h3>A. Menyusun matriks $3\times 3$ di domain $s$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah sistem tiga ODE orde satu ($x', y', z'$) menjadi persamaan matriks $(sI - A)\mathbf{X}(s) = \mathbf{x}_0 + \mathbf{F}(s)$ berukuran $3\times 3$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis matriks polinomial $3\times 3$ dengan tanda yang tepat pada seluruh sembilan elemennya [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Penataan kolom $(X, Y, Z)$; pemetaan elemen diagonal $(s - a_{ii})$ dan luar diagonal $(-a_{ij})$; penyusunan vektor kanan $[x_0+F_1, y_0+F_2, z_0+F_3]^T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks $P(s) = sI - A$ berukuran $3\times 3$ menghasilkan polinomial karakteristik $\Delta(s)$ berderajat $3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$(sI - A)\begin{pmatrix} X \\ Y \\ Z \end{pmatrix} = \begin{pmatrix} x_0 + F_1(s) \\ y_0 + F_2(s) \\ z_0 + F_3(s) \end{pmatrix}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem tiga tangki berantai $x' = -x$, $y' = x - y$, $z' = y - z$ dengan $x_0=1, y_0=0, z_0=0$. Matriks: $(s+1)X = 1$, $-X + (s+1)Y = 0$, $-Y + (s+1)Z = 0$ (matriks segitiga bawah!). Latihan: tuliskan matriks $3\times 3$ untuk $x' = -2x+y$, $y' = x-2y+z$, $z' = y-2z$ dengan $x_0=1, y_0=z_0=0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan matriks $3\times 3$; penyelesaian determinan dan invers di Bab 5B-5D.</p>
  <h4>Keterkaitan</h4><p>Memperluas notasi matriks Bab 1D ke dimensi tiga.</p>
  <h4>Kesalahan umum</h4><p>Melupakan salah satu tanda minus pada elemen di luar diagonal $(-a_{ij})$ saat membentuk $sI - A$.</p>
  </details>

  <details>
  <summary><h3>B. Sistem kaskade (segitiga) dan substitusi berantai</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan sistem $3\times 3$ yang berbentuk segitiga (bawah atau atas) dengan cepat tanpa perlu menghitung determinan $3\times 3$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali struktur segitiga dan menyelesaikan peubah satu per satu secara berantai ($X \to Y \to Z$) [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Pengenalan aliran satu arah ($x$ memengaruhi $y$, $y$ memengaruhi $z$, tanpa umpan balik); solusi berantai berurutan; kemunculan faktor $(s+r)^2$ dan $(s+r)^3$ pada peluruhan radioaktif atau tangki seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks segitiga bawah $3\times 3$, determinan $\Delta(s)$ sama dengan hasil kali ketiga elemen diagonalnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Contoh 5A: $X(s) = \frac{1}{s+1}$, $Y(s) = \frac{1}{(s+1)^2}$, $Z(s) = \frac{1}{(s+1)^3}$, sehingga $x(t) = e^{-t}$, $y(t) = t e^{-t}$, $z(t) = \frac{1}{2} t^2 e^{-t}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh fisis (rantai peluruhan radioaktif $A \to B \to C$): bila laju berbeda $x' = -x, y' = x - 2y, z' = 2y - 3z$ ($x_0=1, y_0=z_0=0$): $X = \frac{1}{s+1}$, $Y = \frac{1}{(s+1)(s+2)} \implies y = e^{-t} - e^{-2t}$, $Z = \frac{2}{(s+1)(s+2)(s+3)} \implies z = e^{-t} - 2e^{-2t} + e^{-3t}$. Cek jumlah massa $x+y+z$: karena $z$ meluruh lagi ke $3z$, total terus turun. Latihan: selesaikan $x' = -2x, y' = 2x - 2y, z' = 2y$ (tanpa bocor di $z$!) dan cek kekekalan $x+y+z=1$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk sistem tanpa umpan balik (asiklis); sistem berumpan balik penuh memakai Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan betapa seringnya struktur segitiga muncul pada kimia (kinetika berantai) dan proses industri.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $2!$ saat menginvers $\frac{1}{(s+1)^3}$ sehingga menghasilkan $t^2 e^{-t}$ alih-alih $\frac{1}{2}t^2 e^{-t}$.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung determinan $3\times 3$ dan aturan Cramer</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan ekspansi kofaktor pada baris/kolom bernol paling banyak atau aturan Sarrus untuk mencari $\Delta(s)$ dan $\Delta_X, \Delta_Y, \Delta_Z$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung determinan polinomial $3\times 3$, memfaktorkannya menjadi akar linier/kuadrat, dan mendapatkan solusi aljabar ketiga peubah [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Ekspansi kofaktor sepanjang baris/kolom dengan elemen $0$; pemfaktoran kubik dengan uji akar rasional; penggunaan trik simetri $X(s)$ dan $Z(s)$ pada sistem simetris tiga kompartemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk matriks $3\times 3$, ekspansi kofaktor di sepanjang baris pertama: $\Delta = p_{11}C_{11} + p_{12}C_{12} + p_{13}C_{13}$ dengan tanda berganti $(+, -, +)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem tiga tangki simetris Bab 5A ($x'=-2x+y, y'=x-2y+z, z'=y-2z$): $\Delta(s) = (s+2)[(s+2)^2 - 1] - (s+2) = (s+2)[(s+2)^2 - 2]$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa akar kubik dari sistem di atas: $s_1 = -2$, $s_{2,3} = -2 \pm \sqrt{2}$. Jika diselesaikan dengan $x_0=1, y_0=0, z_0=0$: $\Delta_Y = (s+2) \implies Y(s) = \frac{1}{(s+2)^2 - 2} = \frac{1}{\sqrt{2}}\frac{\sqrt{2}}{(s+2)^2-2} \implies y(t) = \frac{1}{\sqrt{2}}e^{-2t}\sinh(\sqrt{2}t)$. Latihan: hitung $\Delta(s)$ dan $Y(s)$ untuk sistem $x' = -x+y, y' = x-2y+z, z' = y-z$ (tertutup tanpa bocor!).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem $3\times 3$ yang dapat difaktorkan secara analitik; sistem $4\times 4$ atau lebih besar umumnya memakai perangkat lunak numerik.</p>
  <h4>Keterkaitan</h4><p>Memperluas aturan Cramer Bab 3B ke dimensi tiga.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda kofaktor $(-1)^{i+j}$ pada posisi $(1,2)$, $(2,1)$, $(2,3)$, atau $(3,2)$ sehingga menghasilkan determinan yang salah.</p>
  </details>

  <details>
  <summary><h3>D. Memanfaatkan hukum kekekalan untuk mengecek solusi $3\times 3$</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa solusi sistem tertutup (mis. jumlah kolom matriks $A$ semuanya nol) menggunakan invariansi $x(t) + y(t) + z(t) = x_0 + y_0 + z_0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi keberadaan akar $s = 0$ serta memverifikasi kebenaran solusi ketiga peubah lewat identitas kekekalan jumlah [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Jika jumlah setiap kolom matriks $A$ bernilai $0$, maka $x' + y' + z' = 0$ sehingga $x(t)+y(t)+z(t) = C$ konstan dan $\Delta(s)$ pasti memiliki faktor $s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian linier: jika $\mathbf{1}^T A = \mathbf{0}^T$, maka $\frac{d}{dt}(x+y+z) = 0$ untuk semua $t \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada domain $s$: $s[X(s) + Y(s) + Z(s)] = x_0 + y_0 + z_0 \implies X(s) + Y(s) + Z(s) = \frac{x_0 + y_0 + z_0}{s}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem tertutup $x' = -x+y, y' = x-2y+z, z' = y-z$ ($x_0=3, y_0=0, z_0=0$), jumlah kolom semua nol. Sehingga $X(s)+Y(s)+Z(s) = 3/s$ wajib berlaku! Saat $t \to \infty$, karena ketiga kompartemen terhubung simetris, pasti $x(\infty)=y(\infty)=z(\infty) = 1$. Latihan: buktikan menggunakan penjumlahan ketiga persamaan Laplace bahwa $X+Y+Z = (x_0+y_0+z_0)/s$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem konservatif (tanpa sumber/bocor luar); pada sistem bocor, gunakan ketidaksamaan $x+y+z$ menurun.</p>
  <h4>Keterkaitan</h4><p>Memberikan alat cek cepat berdaya tinggi bagi hasil sistem $3\times 3$ yang panjang.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa sistem tertutup tidak menuju nol melainkan menuju distribusi setimbang konstan.</p>
  </details>

  <details>
  <summary><h3>E. Kombinasi invers satu peubah dan eliminasi pada $3\times 3$</h3></summary>

  <p><strong>Catatan:</strong> Menghemat perhitungan invers dengan hanya menghitung pecahan parsial untuk satu peubah (mis. $y(t)$) lalu menemukan $x(t)$ dan $z(t)$ memakai persamaan asal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih peubah simpul tengah (yang terhubung ke kedua tetangga) untuk diinvers duluan guna memangkas beban hitung [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Contoh sistem rantai $x-y-z$: jika $y(t)$ sudah didapat, maka $x$ dan $z$ masing-masing memenuhi satu ODE orde satu terpisah atau substitusi langsung dari $y'$ dan $y$.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi minimalisasi hitung: selesaikan dahulu komponen yang memiliki pembilang paling sederhana di antara $(X, Y, Z)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Bab 5C: $Y(s) = \frac{1}{(s+2)^2-2}$ berderajat pembilang $0$ (paling mudah diinvers!), baru $X$ dan $Z$ dihitung dari $Y(s)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $y' = x - 2y + z$ dengan $x_0=1, z_0=0$, kedua ujung tidak simetris ($x \ne z$), sehingga diperoleh $(s+2)X = 1 + Y$ dan $(s+2)Z = Y$. Perhatikan $X(s) - Z(s) = \frac{1}{s+2} \implies x(t) - z(t) = e^{-2t}$! Latihan: gunakan selisih $X - Z$ dan $X + Z$ untuk menemukan $x(t)$ dan $z(t)$ dengan cepat.</p>
  <h4>Batas Cakupan</h4><p>Trik simetri $X \pm Z$ hanya berlaku bila parameter sistem kiri-kanan sama.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan teknik efisiensi tinggi sebelum beralih ke sistem berpembebanan luar (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan tiga pecahan parsial derajat tiga secara terpisah tanpa melihat hubungan simetri $X(s) - Z(s)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Sistem dengan pembebanan luar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji penyelesaian sistem linier tak homogen $\mathbf{x}' = A\mathbf{x} + \mathbf{f}(t)$ dengan beragam gaya luar: konstan, eksponensial, sinusoid (termasuk resonansi sistem), langkah satuan $u_c(t)$, serta impuls Dirac.</p>

  <details>
  <summary><h3>A. Pembebanan konstan dan eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan sistem $2\times 2$ dengan gaya luar tetap $f_0$ atau eksponensial $e^{-at}$ dan memisahkan respon transien dari respon tunak.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung solusi sistem tak homogen konstan/eksponensial dan memverifikasi keseimbangan tunak $-A^{-1}\mathbf{f}_0$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Transformasi $\mathbf{F}(s)$ konstan ($f_0/s$) dan eksponensial ($1/(s+a)$); pecahan parsial terhadap $s\Delta(s)$ atau $(s+a)\Delta(s)$; pemisahan bagian tunak vs. transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika seluruh akar $\Delta(s)$ berada di separuh bidang kiri dan $\mathbf{f}(t) = \mathbf{f}_0$ konstan, maka solusi tunak sistem memenuhi $A\mathbf{x}_{ss} + \mathbf{f}_0 = \mathbf{0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{x}_{ss} = -A^{-1} \mathbf{f}_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x' = -2x + y + 3$ dan $y' = x - 2y$ ($x_0=y_0=0$). Cek tunak: $-2x+y = -3, x-2y = 0 \implies x=2y \implies -3y=-3 \implies y_{ss}=1, x_{ss}=2$. Via Laplace: $\Delta = (s+1)(s+3)$, $Y(s) = \frac{3}{s(s+1)(s+3)} = \frac{1}{s} - \frac{3/2}{s+1} + \frac{1/2}{s+3} \implies y(t) = 1 - \frac{3}{2}e^{-t} + \frac{1}{2}e^{-3t}$ (menuju $1$, cocok!). Latihan: selesaikan $x(t)$ dari $x = y' + 2y$ dan cek $x(\infty) = 2$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $\mathbf{x}_{ss} = -A^{-1}\mathbf{f}_0$ hanya berlaku jika semua akar $\Delta(s)$ memiliki bagian real negatif.</p>
  <h4>Keterkaitan</h4><p>Memperluas sistem homogen Bab 3-4 ke gaya luar tak homogen.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor $1/s$ untuk gaya konstan $3$ sehingga $\Delta(s)$ tidak bertambah satu kutub di $s = 0$.</p>
  </details>

  <details>
  <summary><h3>B. Pembebanan sinusoid dan resonansi pada sistem</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan sistem osilator terkopel yang diberi gaya sinusoid $\sin(\omega t)$ atau $\cos(\omega t)$, termasuk saat $\omega$ cocok dengan salah satu frekuensi alami sistem.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon sinusoid sistem $2\times 2$ dan mengidentifikasi munculnya resonansi dari kutub ganda $(s^2 + \omega^2)^2$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Gaya luar $F(s) = \omega/(s^2+\omega^2)$; kasus non-resonansi ($\omega \ne \omega_1, \omega_2$); kasus resonansi ($\omega = \omega_1$ atau $\omega = \omega_2$); gagasan penyerap getaran (tuned mass damper) saat pembilang nol pada $\omega$ tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi sistem terjadi bila frekuensi gaya luar $\omega$ tepat sama dengan salah satu frekuensi alami akar $\Delta(s) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem tak teredam $(s^2+1)(s^2+3)$ dengan gaya $F_1(s) = \frac{1}{s^2+\omega^2}$: bila $\omega = 1$, maka penyebut menjadi $(s^2+1)^2(s^2+3)$ (resonansi!) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh anti-resonansi (peredam dinamik!): pada sistem simetris Bab 2B, jika gaya $F_1(s) = \frac{F_0 \sqrt{2}}{s^2 + 2}$ dipasang di massa 1, perhatikan pembilang $X(s)$ memuat $(s^2 + 2)$ yang <strong>tepat nol</strong> pada $\omega = \sqrt{2}$! Artinya massa 1 diam dalam keadaan tunak sementara massa 2 menyerap seluruh getaran! Latihan: selesaikan $x' = -y + \sin t, y' = x$ dengan syarat awal nol (resonansi orde satu).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyelesaian transformasi Laplace; perancangan peredam getaran industri lanjut dibahas di teknik mesin.</p>
  <h4>Keterkaitan</h4><p>Memperluas fenomena resonansi Buku 14 Bab 7D ke sistem multi-derajat kebebasan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua frekuensi gaya luar akan menggetarkan seluruh massa secara seimbang tanpa memeriksa zero pada pembilang $\Delta_X$.</p>
  </details>

  <details>
  <summary><h3>C. Pembebanan langkah satuan $u_c(t)$ dan pulsa persegi</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan sistem $2\times 2$ ketika salah satu kompartemen diberi masukan langkah tunda $A u_c(t)$ atau pulsa $A[u_a(t) - u_b(t)]$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teorema pergeseran waktu kedua secara serentak pada kedua komponen vektor solusi $\mathbf{x}(t)$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pemisahan faktor $e^{-cs}$ keluar dari matriks; perhitungan respon langkah dasar $\mathbf{x}_u(t)$ sekali saja; penggeseran menjadi $u_c(t)\mathbf{x}_u(t - c)$; uji kontinuitas kedua peubah di $t = c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem orde satu dengan gaya langkah berhingga di $t = c$, <strong>kedua</strong> peubah $x(t)$ dan $y(t)$ wajib kontinu di $t = c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\mathbf{x}_0 = \mathbf{0}$ dan $\mathbf{F}(s) = e^{-cs}\mathbf{F}_0/s$, maka $\mathbf{x}(t) = u_c(t) \mathbf{x}_u(t - c)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem Bab 6A, ganti gaya $3$ menjadi pulsa $3[u_0(t) - u_2(t)]$. Langsung menggunakan $y_u(t) = 1 - \frac{3}{2}e^{-t} + \frac{1}{2}e^{-3t}$, diperoleh $y(t) = y_u(t) - u_2(t) y_u(t - 2)$ dan $x(t) = x_u(t) - u_2(t) x_u(t - 2)$. Cek kontinuitas di $t = 2$: $y_u(0) = 0, x_u(0) = 0$, sehingga kedua peubah kontinu! Latihan: hitung $x(2)$ dan $y(2)$ secara numerik.</p>
  <h4>Batas Cakupan</h4><p>Mencakup masukan pulsa pada satu atau beberapa baris secara linier.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan teknik langkah Buku 14 Bab 2 & Bab 9A ke sistem dua peubah.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser seluruh suku eksponensial $e^{-t}$ dan $e^{-3t}$ menjadi $e^{-(t-2)}$ dan $e^{-3(t-2)}$ pada kedua peubah sekaligus.</p>
  </details>

  <details>
  <summary><h3>D. Pembebanan impuls Dirac pada salah satu kompartemen</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis efek pukulan impuls $I\,\delta(t - c)$ yang hanya diberikan pada peubah pertama $x$ terhadap lonjakan $x$ dan kontinuitas $y$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon sistem terhadap impuls pada satu baris dan memprediksi peubah mana yang melompat vs. kontinu [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Pemasukan $I e^{-cs}$ pada satu entri $\mathbf{F}(s)$; pada sistem orde satu: $x$ melompat sebesar $I$ di $t = c$ sementara $y$ tetap kontinu (hanya patah pada $y'$!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $I\delta(t-c)$ hanya masuk ke persamaan $x'$, maka $\Delta x(c) = I$ dan $\Delta y(c) = 0$ (kecuali ada $y'$ di persamaan pertama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem $x' = -2x + y + I\delta(t-c), y' = x - 2y$ ($x_0=y_0=0$): $X(s) = \frac{I(s+2)e^{-cs}}{(s+1)(s+3)}$, $Y(s) = \frac{I e^{-cs}}{(s+1)(s+3)}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh lanjutan dengan $I = 2, c = 1$: $x(t) = u_1(t)[e^{-(t-1)} + e^{-3(t-1)}]$ dan $y(t) = u_1(t)[e^{-(t-1)} - e^{-3(t-1)}]$. Cek tepat di $t = 1^+$: $x(1^+) = 1 + 1 = 2 = I$ (melompat!), sedangkan $y(1^+) = 1 - 1 = 0$ (kontinu!) dan $y'(1^+) = -1 + 3 = 2 = x(1^+)$. Latihan: hitung apa yang terjadi jika impuls diberikan pada $t = 0$ ($c = 0$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada impuls pada sisi kanan standar tanpa turunan impuls.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep impuls Buku 14 Bab 10A pada sistem kompartemen.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan peubah $y$ ikut melompat di $t = c$ padahal impuls hanya disuntikkan ke persamaan $x'$.</p>
  </details>

  <details>
  <summary><h3>E. Superposisi multi-masukan pada baris berbeda</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan sistem di mana persamaan pertama menerima gaya $f(t)$ dan persamaan kedua secara bersamaan menerima gaya lain $g(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah masalah menjadi jumlah respon akibat $f(t)$ saja dan respon akibat $g(t)$ saja (prinsip superposisi vektor) [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $\mathbf{X}(s) = P(s)^{-1}[F(s), 0]^T + P(s)^{-1}[0, G(s)]^T$; efisiensi perhitungan saat $f(t)$ dan $g(t)$ memiliki waktu tunda berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena sistem linier, total keluaran akibat $(f, g)$ selalu sama dengan jumlah keluaran akibat $(f, 0)$ dan $(0, g)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{x}(t) = \mathbf{x}_{zi}(t) + \mathbf{x}^{(1)}(t) + \mathbf{x}^{(2)}(t)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem simetris $x' = -2x+y+f(t), y' = x-2y+g(t)$ dengan $f(t) = 2u_0(t)$ dan $g(t) = 4\delta(t-1)$, syarat awal nol. Respon terhadap $f$ saja memakai kolom 1 $P^{-1}$; respon terhadap $g$ saja memakai kolom 2 $P^{-1}$ (cukup menukar peran $x$ dan $y$ lalu menggesernya ke $t-1$!). Latihan: susun solusi akhir $x(t)$ dan $y(t)$ dari kombinasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi sistem nonlinier di mana interaksi antar-input muncul.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dengan jembatan langsung menuju penanganan syarat awal tak nol (Bab 7) dan matriks fungsi transfer (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan kedua input secara bersama dalam satu pecahan besar sehingga pembilang menjadi panjang dan rawan salah hitung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sistem dengan syarat awal tidak nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada pemisahan tegas antara respon syarat awal $\mathbf{x}_{zi}(t)$ dan respon gaya luar $\mathbf{x}_{zs}(t)$, penanganan syarat awal di $t_0 \ne 0$, serta dampak pergeseran syarat awal terhadap profil transien.</p>

  <details>
  <summary><h3>A. Dekomposisi respon masukan-nol dan keadaan-nol vektor</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan solusi vektor menjadi $\mathbf{X}(s) = (sI-A)^{-1}\mathbf{x}_0 + (sI-A)^{-1}\mathbf{F}(s)$ secara sistematis.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan kontribusi terpisah dari kondisi awal $\mathbf{x}_0$ dan gaya luar $\mathbf{f}(t)$ pada sistem multi-peubah [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Vektor respon masukan-nol $\mathbf{x}_{zi}(t) = \mathcal{L}^{-1}\{(sI-A)^{-1}\mathbf{x}_0\}$; vektor respon keadaan-nol $\mathbf{x}_{zs}(t) = \mathcal{L}^{-1}\{(sI-A)^{-1}\mathbf{F}(s)\}$; kestabilan asimtotik membuat $\mathbf{x}_{zi}(t) \to \mathbf{0}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks $\Phi(s) = (sI - A)^{-1}$ disebut matriks resolven (transformasi Laplace dari matriks fundamental).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{X}(s) = \underbrace{(sI-A)^{-1}\mathbf{x}_0}_{\mathbf{X}_{zi}(s)} + \underbrace{(sI-A)^{-1}\mathbf{F}(s)}_{\mathbf{X}_{zs}(s)}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $x' = -2x+y+3, y' = x-2y$ dengan $x(0)=4, y(0)=-1$: $\mathbf{X}_{zi}(s) = \frac{1}{(s+1)(s+3)}\begin{pmatrix} s+2 & 1 \\ 1 & s+2 \end{pmatrix}\begin{pmatrix} 4 \\ -1 \end{pmatrix} = \frac{1}{(s+1)(s+3)}\begin{pmatrix} 4s+7 \\ -s+2 \end{pmatrix}$. Invers $\mathbf{x}_{zi}(t)$ meluruh ke $(0,0)$, sedangkan $\mathbf{x}_{zs}(t)$ menuju $(2, 1)$. Latihan: invers $\mathbf{X}_{zi}(s)$ di atas dan cek $x_{zi}(0)=4, y_{zi}(0)=-1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori komputasi eksponensial matriks $e^{At}$ secara ruang fasa (diringkas sekilas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Memperluas dekomposisi skalar Buku 14 Bab 6B ke bentuk vektor.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan vektor syarat awal $\mathbf{x}_0$ dengan vektor gaya $\mathbf{F}(s)$ sebelum melakukan pecahan parsial.</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh syarat awal tak nol pada sistem orde dua terkopel</h3></summary>

  <p><strong>Catatan:</strong> Mengelola empat syarat awal ($x_0, x'_0, y_0, y'_0$) pada sistem dua massa tergandeng sehingga menghasilkan superposisi mode normal sefase dan berlawanan fasa.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih syarat awal khusus untuk membangkitkan hanya satu mode normal murni pada sistem dua pegas [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pengenalan dua mode: sefase ($x_0 = y_0$) dan berlawanan fasa ($x_0 = -y_0$); bukti lewat pembatalan faktor $(s^2 + \omega_2^2)$ atau $(s^2 + \omega_1^2)$ di domain $s$; contoh layangan (beating) saat $x_0 = 1, y_0 = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal terjadi bila seluruh massa bergerak harmonik dengan frekuensi sama dan rasio amplitudo tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem simetris Bab 2B ($(s^2+2)X-Y = sx_0, -X+(s^2+2)Y = sy_0$): jika $x_0=y_0=1$, maka $X=Y=\frac{s}{s^2+1}$ (hanya mode $\omega_1=1$!); jika $x_0=1, y_0=-1$, maka $X=-Y=\frac{s}{s^2+3}$ (hanya mode $\omega_2=\sqrt{3}$!) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $x_0 = 1, y_0 = 0, x'_0 = y'_0 = 0$, muncul gabungan kedua mode: $x(t) = \frac{1}{2}(\cos t + \cos\sqrt{3}t)$ dan $y(t) = \frac{1}{2}(\cos t - \cos\sqrt{3}t)$. Energi berpindah bolak-balik di antara kedua massa! Latihan: cari respon bila $x_0 = 0, y_0 = 0, x'_0 = 1, y'_0 = -1$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem $2\times 2$ simetris; modal analysis matriks umum untuk $n$ massa adalah ranah lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar sederhana bagaimana Laplace otomatis menangkap mode normal.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku kecepatan awal $m_i x'_0$ (tanpa $s$) di samping suku posisi awal $m_i s x_0$.</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran waktu untuk syarat awal di $t_0 \ne 0$</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan sistem dengan syarat awal yang diberikan di $t = t_0 > 0$ (mis. $x(2) = 1, y(2) = 3$) memakai substitusi $\tau = t - t_0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggeser seluruh peubah sistem dan fungsi gaya luar ke $\tau = t - t_0$, menyelesaikan di domain $s$, lalu mengembalikan ke $t$ [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Definisi $\tilde{\mathbf{x}}(\tau) = \mathbf{x}(\tau + t_0)$; invariansi matriks $A$ pada sistem otonom; pergeseran $\mathbf{f}(\tau + t_0)$ termasuk $u_c(\tau + t_0) = u_{c-t_0}(\tau)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem linier koefisien konstan $\mathbf{x}' = A\mathbf{x} + \mathbf{f}(t)$, syarat awal di $t_0 > 0$ ditangani dengan menetapkan $\tau = t - t_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\tilde{\mathbf{x}}'(\tau) = A\tilde{\mathbf{x}}(\tau) + \mathbf{f}(\tau + t_0)$, $\tilde{\mathbf{x}}(0) = \mathbf{x}(t_0)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x' = 2x + y, y' = x + 2y$ dengan $x(1) = 1, y(1) = 0$. Tetapkan $\tau = t - 1$: dari Contoh 1E langsung diperoleh $\tilde{x}(\tau) = \frac{1}{2}(e^{3\tau} + e^\tau)$, $\tilde{y}(\tau) = \frac{1}{2}(e^{3\tau} - e^\tau)$. Kembalikan $\tau = t - 1$: $x(t) = \frac{1}{2}(e^{3(t-1)} + e^{t-1})$ dan $y(t) = \frac{1}{2}(e^{3(t-1)} - e^{t-1})$. Cek $x(1)=1, y(1)=0$. Latihan: selesaikan jika ada gaya luar $u_3(t)$ di persamaan pertama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila matriks koefisien $A$ konstan (tak bergantung $t$).</p>
  <h4>Keterkaitan</h4><p>Memperluas teknik pergeseran waktu Buku 14 Bab 6D ke bentuk vektor.</p>
  <h4>Kesalahan umum</h4><p>Mengembalikan hanya salah satu suku eksponensial ke $(t - t_0)$ sementara suku lain dibiarkan dalam $t$.</p>
  </details>

  <details>
  <summary><h3>D. Syarat awal campuran di dua waktu berbeda (catatan batas)</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi perbedaan fundamental antara MNA (semua syarat di satu titik $t_0$) dan Masalah Nilai Batas (syarat terpisah seperti $x(0)=1, y(2)=0$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu tetap menyelesaikan sistem nilai batas sederhana dengan membiarkan $y(0) = c$ sebagai parameter lalu menentukannya dari syarat di $t = 2$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Biarkan syarat awal tak diketahui di $t = 0$ sebagai konstanta simbolik $c$; selesaikan $x(t), y(t)$ dalam bentuk $c$; substitusikan syarat kedua $y(T) = y_T$ untuk mencari $c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem nilai batas linier sederhana, Laplace dapat dipakai dengan memperlakukan komponen $\mathbf{x}(0)$ yang hilang sebagai variabel aljabar bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $x(0) = x_0$ diketahui tetapi $y(0) = c$ dicari agar $y(T) = y_T$, selesaikan persamaan linear satu peubah $y(T; c) = y_T$ untuk $c$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x' = 2x + y, y' = x + 2y$ dengan $x(0) = 1$ dan $y(1) = 0$ (bukan $y(0)$!). Biarkan $y(0) = c$: solusi $y(t) = \frac{1}{2}(1+c)e^{3t} + \frac{1}{2}(c-1)e^t$. Tetapkan $y(1) = 0$: $e^3(1+c) + e(c-1) = 0 \implies c = \frac{e - e^3}{e^3 + e} = -\tanh(1)$. Latihan: cari $c$ bila $x(0)=0$ dan $x(1)=1$.</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai batas kontinu spasial dan teori Sturm-Liouville lengkap berada di Rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan fleksibilitas Laplace pada masalah titik akhir terarah.</p>
  <h4>Kesalahan umum</h4><p>Mengira Laplace sama sekali tidak dapat memecahkan masalah dengan syarat di dua titik waktu berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan respon dari kondisi awal nol vs. tak nol</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi seberapa cepat pengaruh kondisi awal tak nol menghilang dibanding respon paksa dari gaya luar pada sistem stabil.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua skenario (mis. tangki mula-mula kosong vs. terisi) dan menentukan kapan kedua kurva hampir menyatu [S3].</p>
  <h4>Poin bahasan</h4><p>Selisih kedua solusi tepat sama dengan $\mathbf{x}_{zi}(t)$ (tak bergantung gaya luar!); laju penyatuan ditentukan oleh kutub paling kanan dari $\Delta(s)$; waktu penyatuan $\approx 4/|\operatorname{Re}(p_{\text{dom}})|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua kondisi awal $\mathbf{x}_0^{(1)}$ dan $\mathbf{x}_0^{(2)}$ dengan gaya luar sama, selisihnya $\Delta\mathbf{x}(t) = \mathbf{x}_{zi}(t; \mathbf{x}_0^{(1)} - \mathbf{x}_0^{(2)})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu kedua solusi menyatu dalam pita $2\%$ adalah $t_{\text{konv}} \approx \frac{4}{\min_k |\operatorname{Re}(p_k)|}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem Bab 7A (kutub $-1$ dan $-3$), kutub dominan adalah $-1$, sehingga perbedaan akibat tangki awalnya berisi $(4, -1)$ vs. kosong $(0, 0)$ akan menyusut di bawah $2\%$ setelah sekitar $t \approx 4/1 = 4\text{ s}$. Latihan: hitung perbandingan selisih keduanya di $t = 2\text{ s}$ dan $t = 5\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi sistem stabil asimtotik (seluruh akar $\Delta(s)$ di separuh bidang kiri).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menghubungkan konsep kutub dominan Buku 15 Bab 10D ke sistem multi-peubah.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem yang tidak stabil juga akan melupakan kondisi awalnya seiring waktu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Matriks fungsi transfer sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan generalisasi matriks fungsi transfer $G(s) = C(sI-A)^{-1}B + D$ untuk sistem banyak masukan dan banyak keluaran (MIMO), termasuk pembacaan tiap entri $G_{ij}(s)$ dan efek kopling silang.</p>

  <details>
  <summary><h3>A. Definisi matriks fungsi transfer $G(s)$ untuk sistem MIMO</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan hubungan vektor $\mathbf{Y}(s) = G(s)\mathbf{U}(s)$ pada syarat awal nol dari sistem keadaan $(A, B, C, D)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks fungsi transfer $G(s)$ berukuran $p\times m$ dan menjelaskan makna setiap entri $G_{ij}(s)$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Persamaan keadaan $\mathbf{x}' = A\mathbf{x} + B\mathbf{u}$ dan keluaran $\mathbf{y} = C\mathbf{x} + D\mathbf{u}$; transformasi Laplace saat $\mathbf{x}_0 = \mathbf{0}$; entri $G_{ij}(s) = Y_i(s)/U_j(s)$ saat masukan lain nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem MIMO dengan $m$ masukan dan $p$ keluaran, $G(s)$ adalah matriks berdimensi $p \times m$ dari fungsi rasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>$G(s) = C(sI - A)^{-1}B + D$, dengan $\mathbf{Y}(s) = G(s)\mathbf{U}(s)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dua kompartemen Bab 6E ($A = \begin{pmatrix}-2 & 1 \\ 1 & -2\end{pmatrix}$, $B = I, C = I, D = 0$). Maka $G(s) = (sI-A)^{-1} = \frac{1}{(s+1)(s+3)}\begin{pmatrix} s+2 & 1 \\ 1 & s+2 \end{pmatrix}$. Entri $G_{21}(s) = \frac{1}{(s+1)(s+3)}$ mengukur pengaruh masukan di tangki 1 terhadap keluaran di tangki 2. Latihan: hitung $G(s)$ bila hanya tangki 1 yang dapat diberi input ($B = [1, 0]^T$) dan kedua tangki diukur ($C = I$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsep dasar aljabar $G(s)$; desain kontrol MIMO lanjut (LQR/H-infinity) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi SISO $H(s)$ Buku 15 Bab 1A dengan invers matriks sistem Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan perkalian matriks menjadi $(sI-A)^{-1}CB$ yang bahkan tidak cocok secara dimensi.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung respon impuls matriks $H(t)$</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan matriks respon impuls $H(t) = \mathcal{L}^{-1}\{G(s)\}$ elemen demi elemen dan memperluas integral konvolusi ke bentuk vektor.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $H(t)$ dari $G(s)$ dan menulis respon keadaan-nol MIMO sebagai konvolusi matriks $\mathbf{y}(t) = \int_0^t H(t-\tau)\mathbf{u}(\tau)\,d\tau$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Invers Laplace per entri $h_{ij}(t) = \mathcal{L}^{-1}\{G_{ij}(s)\}$; hubungan langsung $H(t) = C e^{At} B$ (jembatan ke Bab 17); bentuk integral konvolusi matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>Entri $h_{ij}(t)$ adalah keluaran ke-$i$ ketika masukan ke-$j$ diberi impuls satuan $\delta(t)$ dan semua masukan lain nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{y}_{zs}(t) = \int_0^t H(t - \tau)\mathbf{u}(\tau)\,d\tau$, di mana $H(t) = \mathcal{L}^{-1}\{G(s)\}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh dari Bab 8A: $h_{11}(t) = h_{22}(t) = \frac{1}{2}(e^{-t} + e^{-3t})$ dan $h_{12}(t) = h_{21}(t) = \frac{1}{2}(e^{-t} - e^{-3t})$. Cek di $t=0$: $H(0) = I$ (benar karena $B=C=I$!). Latihan: verifikasi bahwa $h_{11}(t)$ sama dengan hasil impuls di Bab 6D (untuk $I=1, c=0$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekspresi analitik $2\times 2$; tidak membahas algoritma komputasi Padé untuk $e^{At}$ numerik.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi respon impuls skalar dan konvolusi Buku 15 Bab 3 & Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap entri silang $h_{12}(t)$ harus selalu nol (padahal justru mengukur kopling antar-peubah).</p>
  </details>

  <details>
  <summary><h3>C. Matriks penguatan DC $G(0)$ dan kopling silang</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $G(0) = -C A^{-1} B + D$ untuk melihat apakah sistem berinteraksi kuat antar-saluran saat keadaan tunak.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi matriks penguatan tunak $G(0)$ dan menafsirkan besar kopling silang antar-keluaran terhadap tiap masukan [S3].</p>
  <h4>Poin bahasan</h4><p>Evaluasi $G(0)$ pada sistem stabil; matriks diagonal (tak berkopling saat tunak) vs. matriks penuh (berkopling kuat); perhitungan nilai tunak $\mathbf{y}_{ss} = G(0)\mathbf{u}_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem stabil MIMO dengan masukan langkah tetap $\mathbf{u}_0$, keluaran tunak memenuhi $\lim_{t\to\infty} \mathbf{y}(t) = G(0)\mathbf{u}_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$G(0) = -C A^{-1} B + D$ (syarat: seluruh akar $\det(sI-A)=0$ di separuh bidang kiri) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh dari Bab 8A: $G(0) = \frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Jika masukan langkah $\mathbf{u}_0 = [3, 0]^T$, maka keluaran tunak adalah $[2, 1]^T$ (cocok persis dengan Contoh 6A!). Perhatikan rasio kopling silang: mengubah input 1 memberi $50\%$ efeknya ke output 2. Latihan: hitung $G(0)$ untuk sistem dua tangki tak simetris $A = \begin{pmatrix}-2 & 1 \\ 2 & -3\end{pmatrix}, B=C=I$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila seluruh kutub berada di separuh bidang kiri terbuka.</p>
  <h4>Keterkaitan</h4><p>Memperluas penguatan DC skalar Buku 15 Bab 1D ke sistem multi-peubah.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi $G(0)$ dengan membalik matriks $A$ tetapi melupakan tanda minus di depan $-C A^{-1} B$.</p>
  </details>

  <details>
  <summary><h3>D. Koneksi seri dan paralel matriks fungsi transfer</h3></summary>

  <p><strong>Catatan:</strong> Memperhatikan sifat <strong>tidak komutatif</strong> perkalian matriks saat menghubungkan dua sistem MIMO $G_1(s)$ dan $G_2(s)$ secara seri.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis urutan perkalian yang benar untuk kaskade MIMO ($G_2(s) G_1(s)$) dan penjumlahan untuk koneksi paralel ($G_1(s) + G_2(s)$) [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Jika sinyal melewati $G_1$ terlebih dahulu lalu $G_2$, maka $\mathbf{Y}(s) = G_2(s)[G_1(s)\mathbf{U}(s)] = G_2(s)G_1(s)\mathbf{U}(s)$; peringatan $G_2 G_1 \ne G_1 G_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi matriks harus serasi: jika $G_1$ berukuran $r \times m$ dan $G_2$ berukuran $p \times r$, maka kaskade $G_2 G_1$ berukuran $p \times m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seri ($\mathbf{u} \to G_1 \to G_2 \to \mathbf{y}$): $G_{\text{eq}} = G_2 G_1$. Paralel: $G_{\text{eq}} = G_1 + G_2$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $G_1 = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ dan $G_2 = \begin{pmatrix} 1/(s+1) & 0 \\ 0 & 1/(s+2) \end{pmatrix}$. Maka $G_2 G_1 = \begin{pmatrix} 1/(s+1) & 1/(s+1) \\ 0 & 1/(s+2) \end{pmatrix}$, berbeda dengan $G_1 G_2 = \begin{pmatrix} 1/(s+1) & 1/(s+2) \\ 0 & 1/(s+2) \end{pmatrix}$. Latihan: cek dimensi dan hitung $G_2 G_1$ untuk matriks $G_1$ ($2\times 1$) dan $G_2$ ($2\times 2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas umpan balik MIMO penuh atau faktorisasi coprime.</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung aturan diagram blok SISO (Buku 15 Bab 1C) dengan versi matriksnya.</p>
  <h4>Kesalahan umum</h4><p>Menulis kaskade MIMO sebagai $G_1 G_2$ mengikuti urutan baca kiri-ke-kanan gambar padahal perkalian matriks bekerja kanan-ke-kiri.</p>
  </details>

  <details>
  <summary><h3>E. Pembatalan kutub-nol dan kutub sistem MIMO</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa seluruh entri $G_{ij}(s)$ memiliki penyebut bersama yang membagi $\Delta(s) = \det(sI - A)$, dan potensi penyederhanaan lokal pada tiap entri.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kutub bersama sistem dari akar $\Delta(s) = 0$ serta memeriksa apakah suatu entri mengalami pembatalan kutub-nol lokal [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Formula $(sI - A)^{-1} = \frac{\operatorname{adj}(sI-A)}{\det(sI-A)}$; kasus entri $G_{ij}(s)$ tidak memuat salah satu akar $\Delta(s)$ karena pembatalan lokal; perbedaan stabilitas internal vs. saluran tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan kutub setiap entri $G_{ij}(s)$ adalah himpunan bagian dari akar-akar $\det(sI - A) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kestabilan asimtotik internal sistem menuntut <strong>seluruh</strong> akar $\det(sI-A)=0$ berada di separuh bidang kiri terbuka [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem tak terkopel $A = \begin{pmatrix} -1 & 0 \\ 0 & 2 \end{pmatrix}, B = C = I$ memberi $G_{11}(s) = \frac{1}{s+1}$ (tampak stabil bila dilihat sendirian!) padahal $\det(sI-A) = (s+1)(s-2)$ tak stabil karena saluran 2 memiliki kutub $+2$. Latihan: cek akar $\Delta(s)$ dan seluruh entri untuk $A = \begin{pmatrix}-1 & 2 \\ 0 & -3\end{pmatrix}, B=[1,0]^T, C=[1,0]$.</p>
  <h4>Batas Cakupan</h4><p>Konsep keterkontrolan (controllability) dan keteramatan (observability) penuh berada di teori sistem kendali lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mempersiapkan konversi persamaan orde tinggi ke sistem di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sistem stabil hanya karena satu entri keluaran $G_{11}(s)$ tidak memiliki kutub positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Mengubah persamaan orde tinggi menjadi sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih teknik standar mereduksi ODE tunggal orde $n$ menjadi sistem orde satu berdimensi $n$ (bentuk ruang keadaan), memverifikasi kesetaraan $\det(sI-A)$ dengan polinomial karakteristik awal, dan memilih variabel keadaan alami.</p>

  <details>
  <summary><h3>A. Konversi ODE orde dua dan tiga menjadi sistem orde satu</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan substitusi baku $x_1 = y, x_2 = y', x_3 = y''$ untuk mengubah ODE skalar orde tinggi menjadi bentuk $\mathbf{x}' = A\mathbf{x} + B u$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis matriks pendamping (companion matrix) $A$, vektor masukan $B$, dan vektor keluaran $C$ dari sembarang ODE linier orde $n$ tanpa turunan masukan [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Definisi $x_1 = y, x_2 = y', \dots, x_n = y^{(n-1)}$; persamaan turunan berantai $x_1' = x_2, \dots, x_{n-1}' = x_n$; persamaan terakhir diisi dari isolasi $y^{(n)}$; pembentukan bentuk matriks pendamping.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y^{(n)} + a_{n-1}y^{(n-1)} + \dots + a_1 y' + a_0 y = b_0 u(t)$, baris terakhir matriks pendamping $A$ berisi $[-a_0, -a_1, \dots, -a_{n-1}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -a_0 & -a_1 & -a_2 \end{pmatrix}$, $B = \begin{pmatrix} 0 \\ 0 \\ b_0 \end{pmatrix}$, $C = \begin{pmatrix} 1 & 0 & 0 \end{pmatrix}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' + 6y'' + 11y' + 6y = 2u(t)$ diubah menjadi $x_1' = x_2$, $x_2' = x_3$, $x_3' = -6x_1 - 11x_2 - 6x_3 + 2u(t)$. Cek: baris ketiga $[-6, -11, -6]$ bertanda minus semua karena pindah ke ruas kanan! Latihan: tulis $(A, B, C)$ untuk $2y'' + 8y' + 10y = 4u(t)$ (jangan lupa normalisasi koefisien $y''$ menjadi $1$!).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ODE tanpa turunan masukan di ruas kanan; kasus dengan turunan masukan dibahas di Bab 9C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ODE tunggal Buku 14 Bab 8 dengan representasi matriks sistem Bab 8A buku ini.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi seluruh koefisien oleh $a_n$ terlebih dahulu atau lupa membalik tanda $a_k$ menjadi $-a_k$ di baris terakhir.</p>
  </details>

  <details>
  <summary><h3>B. Kesetaraan $\det(sI - A)$ dan fungsi transfer $H(s)$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara langsung bahwa bentuk ruang keadaan pendamping dari Bab 9A menghasilkan determinan dan fungsi transfer yang persis sama dengan ODE asalnya.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\det(sI - A)$ dan $C(sI-A)^{-1}B$ untuk sistem orde dua dan tiga guna memverifikasi kesetaraan representasi [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Bukti $\det(sI - A) = s^n + a_{n-1}s^{n-1} + \dots + a_0$; perhitungan elemen pertama baris terakhir dari $(sI-A)^{-1}$ sama dengan $1/\Delta(s)$; pemetaan syarat awal $x_k(0) = y^{(k-1)}(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesetaraan input-output menjamin bahwa $H(s) = C(sI-A)^{-1}B = \frac{b_0}{s^n + a_{n-1}s^{n-1} + \dots + a_0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk orde dua $y'' + a_1 y' + a_0 y = b_0 u$: $sI - A = \begin{pmatrix} s & -1 \\ a_0 & s+a_1 \end{pmatrix}$, sehingga $\det(sI-A) = s^2 + a_1 s + a_0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $y'' + 3y' + 2y = 5u$, $A = \begin{pmatrix}0 & 1 \\ -2 & -3\end{pmatrix}$, $B = [0, 5]^T$, $C = [1, 0]$. Hitung $C(sI-A)^{-1}B = [1, 0]\frac{1}{s^2+3s+2}\begin{pmatrix}s+3 & 1 \\ -2 & s\end{pmatrix}\begin{pmatrix}0 \\ 5\end{pmatrix} = \frac{5}{s^2+3s+2} = H(s)$ (identik!). Latihan: buktikan hal yang sama untuk $y'' + 2y' + 5y = 5u$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembuktian orde dua/tiga secara eksplisit tanpa induksi $n\times n$ abstrak.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi Bab 9A dengan teori matriks fungsi transfer Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan tanda elemen $(2,1)$ di $sI - A$ sehingga menghasilkan $s^2 + a_1 s - a_0$.</p>
  </details>

  <details>
  <summary><h3>C. Menangani turunan masukan (bentuk kanonik terkendali)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah $H(s) = \frac{b_1 s + b_0}{s^2 + a_1 s + a_0}$ menjadi sistem orde satu tanpa memunculkan turunan $u'(t)$ di persamaan keadaan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai variabel bantu (peubah fase) sehingga seluruh persamaan keadaan hanya memuat $u(t)$ murni, sedangkan kombinasi turunan dipindahkan ke persamaan keluaran $y = C\mathbf{x}$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Pengantar peubah antara $Z(s) = \frac{1}{s^2+a_1s+a_0} U(s)$; penetapan $x_1 = z, x_2 = z'$; pembacaan keluaran $y = b_0 x_1 + b_1 x_2$; kasus proper ($b_2 \ne 0$) yang memberi $D = b_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam bentuk kanonik terkendali (controllable canonical form), vektor $C$ langsung memuat koefisien pembilang $[b_0, b_1, \dots, b_{n-1}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$A = \begin{pmatrix} 0 & 1 \\ -a_0 & -a_1 \end{pmatrix}$, $B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, $C = \begin{pmatrix} b_0 & b_1 \end{pmatrix}$, $D = 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + 4y' + 3y = 5u' + 2u$ ($H(s) = \frac{5s+2}{s^2+4s+3}$). Bentuk keadaan: $x_1' = x_2$, $x_2' = -3x_1 - 4x_2 + u$, dan keluaran $y = 2x_1 + 5x_2$. Cek: $C(sI-A)^{-1}B = [2, 5]\frac{1}{s^2+4s+3}\begin{pmatrix}1 \\ s\end{pmatrix} = \frac{5s+2}{s^2+4s+3}$ (persis!). Latihan: ubah $H(s) = \frac{2s^2 + 3s + 1}{s^2 + 5s + 6}$ ke bentuk $(A, B, C, D)$ (ingat pembagian panjang dulu!).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas satu bentuk kanonik standar; bentuk teramati (observable) atau diagonal hanya disebut sekilas sebagai variasi tak unik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kemampuan Bab 9A agar dapat menangani fungsi transfer ber-zero dari Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis $C = [b_1, b_0]$ terbalik urutan sehingga menukar suku $s$ dan konstanta pada pembilang.</p>
  </details>

  <details>
  <summary><h3>D. Memilih variabel keadaan fisik yang alami</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa representasi ruang keadaan tidak unik: untuk rangkaian RLC atau pegas-massa, memilih variabel energi $(q, i)$ atau $(v_C, i_L)$ sering lebih bermakna daripada $(y, y')$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dua representasi sistem berbeda untuk rangkaian RLC seri yang keduanya menghasilkan fungsi transfer dan $\Delta(s)$ identik [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pilihan $(v_C, i_L)$ pada RLC seri: $v_C' = i_L/C$ dan $i_L' = (-v_C - Ri_L + v_s)/L$; perbandingan dengan matriks pendamping $(q, q')$; ketidaktunggalan matriks $A$ namun kesamaan nilai eigen.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua representasi keadaan dari sistem fisik yang sama memiliki determinan karakteristik $\det(sI - A)$ yang selalu identik (serupa / similar matrices).</p>
  <h4>Rumus &amp; prosedur</h4><p>RLC seri dalam $(v_C, i_L)$: $\begin{pmatrix} v_C' \\ i_L' \end{pmatrix} = \begin{pmatrix} 0 & 1/C \\ -1/L & -R/L \end{pmatrix}\begin{pmatrix} v_C \\ i_L \end{pmatrix} + \begin{pmatrix} 0 \\ 1/L \end{pmatrix} v_s(t)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R = 2\,\Omega, L = 1\text{ H}, C = 0{,}2\text{ F}$ ($1/C = 5$): $A = \begin{pmatrix} 0 & 5 \\ -1 & -2 \end{pmatrix}$. Cek determinan: $\det(sI-A) = s(s+2) + 5 = s^2 + 2s + 5$ (sama persis dengan bentuk ODE $q''+2q'+5q=v_s$!). Latihan: turunkan matriks $A, B, C$ untuk keluaran $i_L$ dan hitung $C(sI-A)^{-1}B$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami matriks transformasi kemiripan $T A T^{-1}$ (milik Rumpun 05 / aljabar linier).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami ke studi kasus rangkaian tergandeng Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena bentuk matriks $A$ berbeda maka fungsi transfer atau frekuensi alami sistemnya ikut berubah.</p>
  </details>

  <details>
  <summary><h3>E. Kapan tetap di ODE tunggal vs. konversi ke sistem</h3></summary>

  <p><strong>Catatan:</strong> Menyusun kriteria keputusan praktis kapan lebih mudah menyelesaikan ODE orde tiga langsung (Buku 14) versus mengubahnya ke sistem orde satu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi yang paling ringkas sesuai kebutuhan soal: solusi waktu cepat, pemodelan multi-komponen, atau penyiapan kode simulasi [S1, S3].</p>
  <h4>Poin bahasan</h4><p>ODE tunggal lebih ringkas untuk invers Laplace manual satu output; bentuk sistem wajib untuk simulasi numerik standar (Runge-Kutta/ODE45), analisis energi internal, dan penggabungan multi-subsistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perangkat simulasi numerik ODE umum menerima masukan dalam format orde satu $\mathbf{x}' = f(t, \mathbf{x})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman praktis: hitungan tangan SISO $\to$ ODE/fungsi transfer; pemantauan banyak variabel internal atau simulasi numerik $\to$ sistem orde satu [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh keputusan: (a) mencari $v_C(t)$ saja dari RLC tunggal berinput pulsa lebih cepat via Buku 14 Bab 18; (b) memantau simultan $(v_C, i_L, v_R)$ atau menyambungkan dua loop RLC jauh lebih bersih dalam format sistem Bab 9D. Latihan: pilih format paling sesuai untuk tiga contoh skenario teknik.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok teori dan teknik inti (Bab 1-9) sebelum menafsirkan perilaku jangka panjang dan katalog kesalahan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani seluruh Bab 1-9 menuju penafsiran hasil ranah waktu (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengonversi ODE orde dua sederhana ke matriks $2\times 2$ hanya untuk menyelesaikannya dengan tangan lalu menghitung ulang $\Delta(s)$ yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Menafsirkan hasil di ranah waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan fisis solusi vektor $(x(t), y(t))$: dominasi mode, beda fasa, transfer energi antar-kompartemen, pemantauan nilai puncak, dan perbandingan perilaku transien dengan keadaan tunak.</p>

  <details>
  <summary><h3>A. Membaca mode bersama dan kopling energi antar-peubah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana akar-akar $\Delta(s)$ muncul secara serentak di semua peubah sistem terkopel dengan bobot amplitudo dan tanda berbeda.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali mode bersama (eksponensial atau osilasi), menentukan peubah mana yang paling terpengaruh oleh tiap mode, dan melacak perpindahan energi [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Perbandingan rasio koefisien mode di $x(t)$ vs. $y(t)$; mode simetris vs. antisimetris; interpretasi peluruhan cepat salah satu mode yang menyisakan mode lambat bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem linier tanpa pembatalan kutub-nol, semua komponen $\mathbf{x}(t)$ berbagi spektrum frekuensi/laju peluruhan yang sama (akar $\Delta(s)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $x(t) = c_1 e^{-t} + c_2 e^{-3t}$ dan $y(t) = c_1 e^{-t} - c_2 e^{-3t}$, maka setelah mode cepat $e^{-3t}$ mereda, $x(t) \approx y(t) \approx c_1 e^{-t}$ (keduanya menyatu!) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 6D ($I=2, c=1$): $x(t) = e^{-(t-1)} + e^{-3(t-1)}$ dan $y(t) = e^{-(t-1)} - e^{-3(t-1)}$. Di awal ($t=1^+$), $x$ penuh ($2$) dan $y$ kosong ($0$). Di $t=2$, $x(2) \approx 0{,}418$ dan $y(2) \approx 0{,}318$, keduanya mendekat menuju $e^{-(t-1)}$ lalu bersama-sama menuju $0$. Latihan: jelaskan makna tanda berlawanan pada suku $e^{-3t}$ untuk $x$ dan $y$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sketsa potret fasa geometris (milik Rumpun 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi Bab 4-6 dengan intuisi fisis kompartemen.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena hanya massa/tangki pertama yang diberi masukan awal maka hanya $x(t)$ yang memiliki mode cepat $e^{-3t}$.</p>
  </details>

  <details>
  <summary><h3>B. Mencari waktu puncak pada peubah penerima (kompartemen kedua)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung kapan konsentrasi atau simpangan di kompartemen kedua ($y(t)$) mencapai nilai maksimum akibat aliran dari kompartemen pertama ($x(t)$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari titik stasioner $y'(t) = 0$ dari kombinasi eksponensial ganda serta menghitung nilai maksimum $y_{\max}$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pada $y(t) = A(e^{-r_1 t} - e^{-r_2 t})$: penyelesaian $y'(t) = 0 \implies t_{\max} = \frac{\ln(r_2/r_1)}{r_2 - r_1}$; kasus khusus akar kembar $y(t) = A t e^{-rt} \implies t_{\max} = 1/r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik puncak $y(t)$ terjadi tepat saat aliran masuk ke kompartemen kedua tepat sama besar dengan aliran keluarnya ($y' = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(t) = A(e^{-r_1 t} - e^{-r_2 t})$ dengan $r_2 > r_1 > 0$: $t_{\max} = \frac{\ln(r_2/r_1)}{r_2 - r_1}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rantai peluruhan Bab 5B ($y(t) = e^{-t} - e^{-2t}$), $r_1 = 1, r_2 = 2$. Maka $t_{\max} = \frac{\ln 2}{2 - 1} = \ln 2 \approx 0{,}693\text{ s}$, dengan nilai puncak $y(\ln 2) = 0{,}5 - 0{,}25 = 0{,}25$. Cek: $y' = -e^{-t} + 2e^{-2t} = 0 \implies e^t = 2$. Latihan: hitung $t_{\max}$ dan $y_{\max}$ untuk $y(t) = 2(e^{-t} - e^{-3t})$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku eksak untuk selisih dua suku eksponensial; untuk tiga suku atau lebih umumnya diperlukan akar numerik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 5B dan Bab 6D ke persoalan optimasi waktu puncak sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak $y(t)$ terjadi pada $t = 0$ seperti kompartemen pertama $x(t)$.</p>
  </details>

  <details>
  <summary><h3>C. Fenomena layangan (beating) pada osilator terkopel lemah</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara memanfaatkan identitas jumlah-ke-hasil-kali trigonometri untuk menafsirkan solusi dua pegas yang berkopling lemah ($k_2 \ll k_1$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang $\frac{1}{2}(\cos\omega_1 t + \cos\omega_2 t)$ menjadi perkalian selubung lambat dan pembawa cepat serta menghitung periode pertukaran energi [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Identitas $\cos A + \cos B = 2\cos(\frac{A-B}{2})\cos(\frac{A+B}{2})$; frekuensi pembawa $\omega_{\text{avg}} = (\omega_2+\omega_1)/2$; frekuensi selubung $\omega_{\text{beat}} = (\omega_2-\omega_1)/2$; waktu transfer energi dari massa 1 ke massa 2 $t_{\text{tr}} = \pi/(2\omega_{\text{beat}}) = \pi/(\omega_2 - \omega_1)$ serta periode layangan penuh $T_{\text{beat}} = \pi/\omega_{\text{beat}} = 2\pi/(\omega_2 - \omega_1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selubung amplitudo lambat berosilasi dengan frekuensi sudut $\omega_{\text{beat}} = \frac{\omega_2 - \omega_1}{2}$, sehingga seluruh energi berpindah dari massa 1 ke massa 2 dalam waktu $t_{\text{tr}} = \frac{\pi}{2\omega_{\text{beat}}} = \frac{\pi}{\omega_2 - \omega_1}$, sedangkan satu periode layangan penuh (kembali ke massa 1) adalah $T_{\text{beat}} = \frac{\pi}{\omega_{\text{beat}}} = \frac{2\pi}{\omega_2 - \omega_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$x(t) = \cos\left(\frac{\omega_2-\omega_1}{2}t\right)\cos\left(\frac{\omega_2+\omega_1}{2}t\right)$ dan $y(t) = \sin\left(\frac{\omega_2-\omega_1}{2}t\right)\sin\left(\frac{\omega_2+\omega_1}{2}t\right)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $\omega_1 = 2\text{ rad/s}$ dan $\omega_2 = 2{,}2\text{ rad/s}$. Maka pembawa $\omega_{\text{avg}} = 2{,}1\text{ rad/s}$ dan selubung $\omega_{\text{beat}} = 0{,}1\text{ rad/s}$. Di $t = \pi / 0{,}2 \approx 15{,}7\text{ s}$, $\cos(0{,}1 t) = 0$ sehingga massa 1 diam sementara massa 2 berayun maksimum! Latihan: tulis bentuk selubung untuk $x(t) = \frac{1}{2}(\cos t + \cos 1{,}2t)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi trigonometri solusi tertutup tanpa analisis numerik energi penuh.</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil mode normal Bab 7B ke fenomena fisika klasik dua pendulum/pegas terkopel.</p>
  <h4>Kesalahan umum</h4><p>Menulis periode layangan sebagai $2\pi/\omega_{\text{beat}} = 4\pi/(\omega_2 - \omega_1)$ tanpa memperhatikan bahwa puncak selubung muncul baik pada $+1$ maupun $-1$, atau menyamakan waktu transfer energi satu arah $t_{\text{tr}} = \pi/(\omega_2 - \omega_1)$ dengan satu periode layangan penuh.</p>
  </details>

  <details>
  <summary><h3>D. Beda fasa dan perbandingan amplitudo antar-keluaran</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi perbedaan fasa $\Delta\phi$ antara $x(t)$ dan $y(t)$ pada sistem osilasi teredam atau tunak sinusoidal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah kombinasi $A\cos\omega t + B\sin\omega t$ ke bentuk amplitudo-fasa $R\cos(\omega t - \phi)$ untuk kedua peubah lalu membandingkan siapa yang mendahului [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Amplitudo $R = \sqrt{A^2 + B^2}$ dan fasa $\phi = \operatorname{atan2}(B, A)$; interpretasi mendahului (lead) vs. tertinggal (lag); contoh dua arus dalam rangkaian AC tergandeng.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $x(t) = R_x\cos(\omega t - \phi_x)$ dan $y(t) = R_y\cos(\omega t - \phi_y)$, maka beda fasa $y$ terhadap $x$ adalah $\phi_x - \phi_y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$A\cos\omega t + B\sin\omega t = R\cos(\omega t - \phi)$ dengan $R = \sqrt{A^2+B^2}$, $\cos\phi = A/R$, $\sin\phi = B/R$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 4C ($x = e^{-t}\cos 2t, y = e^{-t}\sin 2t$): tulis $y = e^{-t}\cos(2t - \pi/2)$. Jadi amplitudo keduanya sama ($e^{-t}$), dan $y$ selalu tertinggal $90^\circ$ di belakang $x$. Latihan: bandingkan amplitudo dan beda fasa dari $x = \cos 3t + \sin 3t$ dan $y = \sqrt{2}\cos 3t$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk perbandingan dua sinyal berfrekuensi $\omega$ yang sama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman visual gelombang terkopel dari Bab 4C dan Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\phi = \arctan(B/A)$ tanpa mengecek kuadran tanda $(A, B)$ saat $A < 0$.</p>
  </details>

  <details>
  <summary><h3>E. Merangkum perilaku dalam bentuk tabel dan cek kewajaran</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tabel ringkasan perilaku di titik awal, titik puncak, titik transisi $t = c$, dan batas tunak $t \to \infty$ untuk kedua peubah.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kewajaran fisis solusi (mis. konsentrasi tidak pernah negatif, energi total tidak naik tanpa gaya luar) [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pengecekan batas fisik ($C(t) \ge 0$, $x+y$ kekal pada sistem tertutup); pembuatan tabel evaluasi $t = 0, t_1, t_2, \infty$; identifikasi tanda anomali.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap model kompartemen fisik dengan laju masuk non-negatif dan tanpa bocor negatif, seluruh konsentrasi wajib memenuhi $x(t) \ge 0, y(t) \ge 0$ untuk semua $t \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kewajaran 3 poin: (1) tanda fisik benar; (2) batas $t=0$ cocok syarat awal; (3) batas $t\to\infty$ cocok keseimbangan statis $-A^{-1}\mathbf{f}_{ss}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 6A ($x_{ss}=2, y_{ss}=1$), susun tabel nilai di $t=0, 0{,}5, 1, 2, \infty$: kedua konsentrasi naik monoton dari $0$ menuju nilai positif tunaknya dan tidak pernah melewatinya (wajar secara fisis!). Latihan: buat tabel kewajaran untuk solusi $x, y$ pada Contoh 6D.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai protokol interpretasi sebelum katalog tabel langkah Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan menghubungkannya dengan perilaku jangka panjang di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil aljabar yang memberi konsentrasi negatif tanpa menelusuri ulang tanda pecahan parsialnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel langkah penyelesaian sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun referensi kerja cepat: matriks invers $2\times 2$, template penyelesaian sistem $2\times 2$ dan $3\times 3$, rumus determinan/kofaktor, serta pasangan konversi ODE-ke-sistem.</p>

  <details>
  <summary><h3>A. Template baku penyelesaian sistem $2\times 2$</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan panduan alur empat baris yang dapat langsung diisi untuk sembarang sistem $x' = ax+by+f, y' = cx+dy+g$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan template baku $2\times 2$ secara konsisten tanpa melewatkan suku syarat awal maupun tanda negatif determinan [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Baris 1: susun $(sI-A)$; Baris 2: hitung $\Delta(s) = (s-a)(s-d)-bc$; Baris 3: hitung $(sI-A)^{-1}[x_0+F, y_0+G]^T$; Baris 4: invers dan cek empat syarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks invers standar: $(sI-A)^{-1} = \frac{1}{\Delta(s)}\begin{pmatrix} s-d & b \\ c & s-a \end{pmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X(s) = \frac{(s-d)(x_0+F) + b(y_0+G)}{\Delta(s)}$, $Y(s) = \frac{c(x_0+F) + (s-a)(y_0+G)}{\Delta(s)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pengisian cepat untuk $a=-2, b=1, c=1, d=-2, x_0=1, y_0=0, F=G=0$: $\Delta = (s+2)^2-1 = (s+1)(s+3)$, langsung $X = \frac{s+2}{(s+1)(s+3)}$, $Y = \frac{1}{(s+1)(s+3)}$. Latihan: isi template untuk $a=0, b=1, c=-4, d=0, x_0=0, y_0=2, F=G=0$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk sistem normal orde satu $2\times 2$; untuk turunan silang gunakan template Bab 11B.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1, Bab 2A, dan Bab 3B-3C ke satu referensi siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa elemen luar diagonal $b$ dan $c$ bertanda <strong>positif</strong> di dalam matriks invers $(sI-A)^{-1}$ (karena $-(-b) = +b$).</p>
  </details>

  <details>
  <summary><h3>B. Template sistem dua massa tergandeng dan orde campuran</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan rumus cepat matriks operator dan determinan untuk sistem orde dua $2\times 2$ maupun campuran orde $2$ dan $1$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menuliskan determinan dan pembilang sistem pegas ganda atau dua loop RLC tanpa menurunkan ulang dari nol [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Template $P(s) = \begin{pmatrix} p_{11}(s) & p_{12}(s) \\ p_{21}(s) & p_{22}(s) \end{pmatrix}$ berderajat kuadratik; pemisahan suku syarat awal $Q_1(s), Q_2(s)$; rumus invers langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk massa-pegas $(m_1 s^2 + c_1 s + k_{11})X - (c_2 s + k_{12})Y = R_1(s)$, suku syarat awal pada ruas kanan adalah $Q_1(s) = (m_1 s + c_1)x_0 + m_1 x'_0 - c_2 y_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$(X, Y)^T = \frac{1}{p_{11}p_{22}-p_{12}p_{21}}\begin{pmatrix} p_{22} & -p_{12} \\ -p_{21} & p_{11} \end{pmatrix}\begin{pmatrix} R_1 \\ R_2 \end{pmatrix}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua pegas tanpa redaman ($m_1=m_2=1, k_1=k_3=2, k_2=1$): $p_{11}=p_{22}=s^2+3$, $p_{12}=p_{21}=-1$, $\Delta = (s^2+2)(s^2+4)$. Langsung terlihat dua frekuensi alami $\sqrt{2}$ dan $2\text{ rad/s}$! Latihan: tulis template $R_1, R_2$ bila $x_0=1, y_0=1, x'_0=y'_0=0$.</p>
  <h4>Batas Cakupan</h4><p>Mencakup hanya dua derajat kebebasan; untuk tiga massa gunakan metode ekspansi Bab 11C.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2B-2C ke satu lembar acuan.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku $-c_2 y_0$ ke $Q_1(s)$ bila terdapat redaman kopling $-c_2 y'$ di persamaan pertama.</p>
  </details>

  <details>
  <summary><h3>C. Ringkasan kofaktor dan aturan Sarrus untuk $3\times 3$</h3></summary>

  <p><strong>Catatan:</strong> Merangkum pola tanda papan catur $3\times 3$ dan aturan ekspansi kofaktor serta metode segitiga untuk menghitung $\Delta(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung determinan $3\times 3$ dengan teliti dan bebas kesalahan tanda [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Pola tanda $(+,-,+; -,+, -; +,-,+)$; ekspansi baris/kolom bernol terbanyak; metode Sarrus (hanya untuk $3\times 3$!); cek cepat nilai numerik di $s = 0$ atau $s = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan matriks $3\times 3$ dievaluasi paling aman melalui ekspansi kofaktor disertai uji substitusi satu titik angka ($s = 0$ atau $s = 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: hitung $\Delta(0)$ dari ekspresi polinomial hasil ekspansi dan cocokkan dengan $\det(-A)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji cepat pada Bab 5C ($A = \begin{pmatrix}-2&1&0\\1&-2&1\\0&1&-2\end{pmatrix}$): $\det(-A) = \det\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix} = 2(4-1) - (-1)(-2) = 6 - 2 = 4$. Cek dari rumus $\Delta(s) = (s+2)[(s+2)^2-2]$: $\Delta(0) = 2(4-2) = 4$ (lulus!). Latihan: terapkan uji $\Delta(0)$ untuk matriks tertutup Bab 5D (hasilnya wajib $0$!).</p>
  <h4>Batas Cakupan</h4><p>Aturan Sarrus <strong>tidak</strong> berlaku untuk matriks $4\times 4$ atau lebih besar.</p>
  <h4>Keterkaitan</h4><p>Mengawal seluruh perhitungan determinan di Bab 5 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan Sarrus secara terburu-buru sehingga salah menjumlahkan diagonal naik yang seharusnya bertanda negatif.</p>
  </details>

  <details>
  <summary><h3>D. Daftar cek konversi ODE ke ruang keadaan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum empat aturan cepat mengubah ODE orde $n$ menjadi $(A, B, C, D)$ termasuk kasus ada turunan masukan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan memeriksa bentuk pendamping standar maupun bentuk kanonik terkendali dalam hitungan detik [S2, S3].</p>
  <h4>Poin bahasan</h4><p>1. Normalisasi $a_n = 1$; 2. Jika tanpa turunan masukan $\to$ bentuk pendamping; 3. Jika dengan turunan masukan $\to$ pembagian panjang ($D$) lalu bentuk kanonik terkendali; 4. Verifikasi $\det(sI-A)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan selalu derajat pembilang $\le$ derajat penyebut sebelum membentuk $D$ dan $C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $H(s) = D + \frac{b_1 s + b_0}{s^2 + a_1 s + a_0}$: $C = [b_0, b_1]$, $B = [0, 1]^T$, $A = \begin{pmatrix}0&1\\-a_0&-a_1\end{pmatrix}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{s^2+3s+2}{s^2+2s+5} = 1 + \frac{s-3}{s^2+2s+5}$. Maka $D = 1$, $C = [-3, 1]$, $A = \begin{pmatrix}0&1\\-5&-2\end{pmatrix}, B = [0, 1]^T$. Cek $H(0)$: $1 + (-3)/5 = 2/5$ (cocok dengan $2/5$!). Latihan: konversi $H(s) = \frac{4s+1}{s^2+3s+2}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu bentuk kanonik (terkendali).</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 9 untuk dipakai ulang di soal latihan dan integrasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $C$ dengan koefisien pembilang <strong>sebelum</strong> dikurangi $D \cdot A(s)$ akibat pembagian panjang.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa verifikasi akhir lima poin</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh uji cepat (nilai awal, nilai akhir, kekekalan, substitusi ODE, dan kestabilan) menjadi satu protokol audit mandiri.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi solusi sistem dua atau tiga peubah secara komprehensif sebelum menganggap suatu soal selesai [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>1. Cek $s\mathbf{X}(s) \to \mathbf{x}_0$; 2. Cek $\mathbf{x}_{ss} = -A^{-1}\mathbf{f}_{ss}$ (bila stabil); 3. Cek kekekalan bila ada; 4. Cek substitusi ke semua ODE; 5. Cek kewajaran tanda fisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua lima uji dapat dijalankan tanpa mengacu pada kunci jawaban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika seluruh lima uji lulus, maka solusi dijamin tunggal dan benar secara matematis berdasarkan teorema eksistensi-ketunggalan ODE linier [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penerapan: pada Bab 6A, (1) $x(0)=0, y(0)=0$; (2) $x(\infty)=2, y(\infty)=1$; (3) bukan sistem tertutup; (4) cek $x' = -2x+y+3$ dan $y' = x-2y$; (5) $x, y \ge 0$ sepanjang $t \ge 0$. Latihan: terapkan lima poin uji pada hasil sistem Bab 5B.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum katalog kesalahan umum Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang mutu bagi seluruh paket latihan Bab 13-14 dan studi kasus Bab 15-18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap soal sudah selesai tepat saat invers Laplace terakhir tertulis tanpa satu pun uji verifikasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum sistem dengan transformasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan lima kelas kesalahan paling sering ketika menyelesaikan sistem linier dengan transformasi Laplace beserta contoh salah dan cara cepat mendeteksinya.</p>

  <details>
  <summary><h3>A. Salah tanda pada elemen matriks $(sI - A)$</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekeliruan paling sering: menulis $s + a_{ij}$ atau lupa membalik tanda elemen luar diagonal ketika memindahkan $A\mathbf{x}$ ke ruas kiri.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan tanda pada $(sI - A)$ melalui uji $s = 0$ terhadap matriks $-A$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Contoh salah: $x' = 2x - 3y$ diubah menjadi $(s-2)X - 3Y = x_0$ (seharusnya $+3Y$!); cara mendeteksi lewat $\left.(sI - A)\right|_{s=0} = -A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemindahan suku $a_{ij} x_j$ dari ruas kanan ke ruas kiri selalu membalik tandanya menjadi $-a_{ij} X_j(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji instan: substitusikan $s = 0$ ke matriks operator $P(s)$; hasilnya wajib sama dengan $-A$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $x' = -x + 4y$ dan $y' = -2x - 3y$, matriks $A = \begin{pmatrix}-1&4\\-2&-3\end{pmatrix}$, sehingga $-A = \begin{pmatrix}1&-4\\2&3\end{pmatrix}$. Maka $P(s) = sI - A = \begin{pmatrix}s+1&-4\\2&s+3\end{pmatrix}$. Latihan: temukan kesalahan tanda pada $P(s) = \begin{pmatrix}s-2&1\\-1&s+4\end{pmatrix}$ untuk $x'=2x+y, y'=x-4y$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembentukan matriks di awal langkah.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 1D, Bab 2A, dan Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalin angka matriks $A$ ke posisi luar diagonal $sI - A$ tanpa membalik tanda positif/negatifnya.</p>
  </details>

  <details>
  <summary><h3>B. Mencampur syarat awal atau melupakan syarat awal turunan silang</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi cacat menukar $x_0$ dan $y_0$ antar-persamaan atau melupakan syarat awal $y_0$ ketika persamaan pertama memuat $y'$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kecocokan ruas kanan vektor syarat awal melalui uji limit nilai awal $\lim_{s\to\infty} s\mathbf{X}(s) = \mathbf{x}_0$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Contoh salah: $x' + y' = x$ diubah menjadi $sX + sY - x_0 = X$ (melupakan $-y_0$!); penukaran posisi $x_0$ dan $y_0$ saat membuat vektor kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali simbol $y'$ muncul dalam persamaan mana pun, transformasinya <strong>wajib</strong> menyertakan suku $-y(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: $\mathcal{L}\{a x' + b y'\} = asX + bsY - (a x_0 + b y_0)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaiki $2x' - y' + x = 0$ ($x_0=3, y_0=5$): versi salah $(2s+1)X - sY = 6$; versi benar $(2s+1)X - sY = 2(3) - 5 = 1$. Latihan: cek ruas kanan dari $x' + 3y' + 2y = 4$ bila $x_0 = 1, y_0 = -2$.</p>
  <h4>Batas Cakupan</h4><p>Mencakup hanya syarat awal orde satu dan dua standar.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 2A-2C dan Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menaruh semua syarat awal hanya pada satu persamaan (padahal tiap turunan menghasilkan syarat awalnya sendiri di persamaan tempat ia berada).</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan substitusi kolom pada aturan Cramer</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekeliruan saat membentuk $\Delta_X, \Delta_Y, \Delta_Z$ dengan mengganti baris alih-alih kolom atau salah urutan tanda kofaktor.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan aturan Cramer dalam sekejap lewat uji nilai awal $s X(s) \to x_0$ dan $s Y(s) \to y_0$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Aturan Cramer mengganti <strong>kolom ke-$j$</strong> (bukan baris!) untuk peubah ke-$j$; contoh salah $\Delta_Y = \det\begin{pmatrix}R_1&R_2\\p_{21}&p_{22}\end{pmatrix}$ (mengganti baris 1!).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menyelesaikan kolom ke-$j$ dari vektor $\mathbf{X}(s)$, ganti kolom ke-$j$ dari matriks $P(s)$ dengan vektor kolom ruas kanan $\mathbf{R}(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib pasca-Cramer: pastikan $\lim_{s\to\infty} s\frac{\Delta_j(s)}{\Delta(s)} = x_{j,0}$ untuk seluruh $j = 1, 2, 3$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P(s) = \begin{pmatrix}s+1&-2\\-1&s+2\end{pmatrix}, \mathbf{R} = \begin{pmatrix}1\\3\end{pmatrix}$, jika seseorang keliru mengganti baris sehingga mendapat $\Delta_Y = 1(s+2)-3(-1) = s+5$, maka uji $sY(s) \to 1 \ne 3$ langsung membongkar kesalahan itu! Latihan: periksa $\Delta_X$ dan $\Delta_Y$ yang benar.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem $2\times 2$ maupun $3\times 3$.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 3B dan Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\Delta_X$ dan $\Delta_Y$ secara mekanis tanpa memeriksa limit nilai awal di $s \to \infty$.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan hanya $x(t)$ atau memakai mode yang tidak cocok</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi cacat berhenti setelah menemukan satu peubah atau gagal menggeser kedua peubah secara bersamaan saat ada input bertunda $u_c(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjaga simetri pengerjaan kedua peubah dan memvalidasi hubungan kopling antara $x(t)$ dan $y(t)$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Kesalahan melupakan peubah pasangan; kesalahan menggeser $x(t)$ ke $(t-c)$ tetapi lupa menggeser $y(t)$; kesalahan menganggap dua peubah terkopel dapat memiliki eksponensial berbeda di luar pembatalan khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem linier tanpa pembatalan, himpunan mode eksponensial/osilasi dari $x(t)$ dan $y(t)$ harus seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi akhir: kedua peubah wajib memenuhi hubungan silang pada kedua persamaan diferensial asli secara identik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $x' = -2x + y$ dan $y' = x - 2y$ dengan input $u_2(t)$ di persamaan pertama, maka $x(t)$ maupun $y(t)$ sama-sama wajib memuat $u_2(t)$ (karena efek di $x$ segera mengalir ke $y$!). Latihan: jelaskan mengapa dalam sistem kaskade $x'=-x, y'=x-y$ dengan $x_0=0, y_0=1$, justru $x(t) \equiv 0$ tidak memuat pengaruh $y_0$.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan secara fisik mengapa satu arah kaskade tidak memantulkan mode ke hulu.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 4A, Bab 6C, dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap masukan di persamaan pertama hanya memengaruhi solusi peubah pertama $x(t)$.</p>
  </details>

  <details>
  <summary><h3>E. Salah urutan perkalian matriks fungsi transfer MIMO</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahaya menulis $G_1 G_2$ alih-alih $G_2 G_1$ pada kaskade MIMO dan lupa tanda minus pada $G(0) = -C A^{-1} B + D$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kecocokan dimensi matriks dalam perkalian kaskade dan tanda penguatan tunak $G(0)$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Contoh dimensi tak cocok ($G_1: 2\times 1, G_2: 3\times 2 \implies G_2 G_1$ sah berukuran $3\times 1$, sedangkan $G_1 G_2$ tak terdefinisi!); contoh $2\times 2$ di mana keduanya terdefinisi namun berbeda nilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal selalu masuk dari sebelah <strong>kanan</strong>: $\mathbf{Y} = G_2(G_1 \mathbf{U}) = (G_2 G_1)\mathbf{U}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib cek dimensi sebelum mengalikan dan cek tanda minus pada $G(0) = -CA^{-1}B + D$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $G(s) = \frac{1}{s+2}$ (skalar: $A=-2, B=1, C=1, D=0$), rumus $+C A^{-1} B$ memberi $-1/2$ (salah!), sedangkan $-CA^{-1}B$ memberi $+1/2 = G(0)$ (benar!). Latihan: periksa urutan perkalian untuk sistem $\mathbf{u} \to B \to (sI-A)^{-1} \to C \to \mathbf{y}$.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok teori dan audit diri (Bab 1-12) sebelum masuk ke latihan Bab 13-14.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 8A-8D.</p>
  <h4>Kesalahan umum</h4><p>Menghafal aturan komutatif skalar $G_1 G_2 = G_2 G_1$ dan menerapkannya pada sistem matriks.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan sistem dua peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan berjenjang untuk sistem dua peubah: homogen real/kompleks/kembar, sistem berpembebanan langkah/impuls, sistem dua massa orde dua, serta kasus degenerasi.</p>

  <details>
  <summary><h3>A. Paket sistem homogen $2\times 2$ (real, kompleks, kembar)</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan ketiga tipe akar karakteristik sistem $2\times 2$ lengkap dengan uji substitusi empat syarat.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih eliminasi atau aturan Cramer dengan lihai dan menuntaskan invers kedua peubah untuk ketiga jenis akar [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Satu soal akar real berbeda; satu soal akar kompleks konjugat; satu soal akar real kembar (matriks cacat); satu soal dengan turunan silang $x', y'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua jawaban wajib disertai verifikasi $x(0), y(0)$, dan kedua ODE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan trik Bab 4B (invers satu peubah lalu substitusi) untuk memangkas waktu hitung [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $x' = x + 2y$, $y' = 4x + 3y$, $x(0)=1, y(0)=0$. $\Delta = (s-1)(s-3)-8 = s^2-4s-5 = (s-5)(s+1)$. $Y = \frac{4}{(s-5)(s+1)} = \frac{2}{3}(\frac{1}{s-5}-\frac{1}{s+1}) \implies y = \frac{2}{3}(e^{5t}-e^{-t})$. Dari $x = \frac{1}{4}(y' - 3y) = \frac{1}{3}(e^{5t} + 2e^{-t})$. Cek: $x(0)=1, y(0)=0$! Latihan lanjutan: (1) $x' = -y, y' = x, x_0=1, y_0=2$; (2) $x' = 4x - y, y' = x + 2y, x_0=1, y_0=0$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa gaya luar; pembebanan luar diuji di Bab 13B.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 1-4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan persamaan kedua setelah menggunakan trik substitusi dari persamaan pertama.</p>
  </details>

  <details>
  <summary><h3>B. Paket sistem $2\times 2$ berinput konstan, langkah, dan impuls</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan sistem tak homogen dengan gaya konstan, pulsa persegi, dan impuls Dirac pada salah satu kompartemen.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan respon masukan-nol dan keadaan-nol serta mengecek kontinuitas maupun lompatan di titik $t = c$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Input konstan/eksponensial; input pulsa $u_a - u_b$; input impuls $I\delta(t-c)$; input simultan pada kedua persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cantumkan uji batas $t \to \infty$ pada sistem stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan superposisi $\mathbf{x} = \mathbf{x}_{zi} + \mathbf{x}_{zs}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $x' = -x + 2y + 3u_1(t)$, $y' = x - 2y$ ($x_0=y_0=0$). $\Delta = s(s+3)$. $Y(s) = \frac{3 e^{-s}}{s^2(s+3)} = e^{-s}(\frac{1}{s^2} - \frac{1}{3s} + \frac{1}{3(s+3)})$. Solusi: $y(t) = u_1(t)[(t-1) - \frac{1}{3}(1 - e^{-3(t-1)})]$. Dari $x = y' + 2y$: $x(t) = u_1(t)[2(t-1) + \frac{1}{3}(1 - e^{-3(t-1)})]$. (Perhatikan ada akar $s=0$ karena sistem tertutup sehingga terus tumbuh!). Latihan lanjutan: selesaikan $x'=-2x+y+2\delta(t-1), y'=x-2y$ nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup satu jenis input tunda per soal utama.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem tertutup di atas akan menuju nilai konstan saat diberi input langkah konstan $3u_1(t)$.</p>
  </details>

  <details>
  <summary><h3>C. Paket sistem dua peubah orde dua (dua pegas)</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan dua pegas-massa tergandeng tak teredam maupun dengan satu gaya luar pada massa pertama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan $\Delta(s)$ kuadratik dalam $s^2$, menemukan kedua frekuensi alami, dan menguji fenomena mode normal serta layangan [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Sistem simetris $m_1=m_2=1$; sistem tak simetris sederhana; sistem dengan satu gaya luar impuls $\delta(t)$ pada massa 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib mengecek keempat syarat awal $x(0), x'(0), y(0), y'(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan substitusi $u = s^2$ saat melakukan pecahan parsial pada penyebut $(s^2+\omega_1^2)(s^2+\omega_2^2)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $x'' = -2x + y$, $y'' = x - 2y$ ($x_0=1, y_0=1, x'_0=y'_0=0$). $(s^2+2)X-Y=s$, $-X+(s^2+2)Y=s$. Kurangkan: $(s^2+3)(X-Y)=0 \implies X=Y=\frac{s}{s^2+1} \implies x(t)=y(t)=\cos t$. Latihan lanjutan: ulangi untuk $x_0=1, y_0=0$ dan untuk gaya luar $F_1(t) = \delta(t)$ (syarat awal nol).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem tak teredam yang dapat difaktorkan analitik.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 2B, Bab 7B, dan Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kedua syarat awal kecepatan $x'(0)$ dan $y'(0)$.</p>
  </details>

  <details>
  <summary><h3>D. Paket sistem orde campuran dan degenerasi</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan sistem orde $2+1$ (derajat $\Delta = 3$) dan mendeteksi ketakkonsistenan syarat awal pada sistem degenerasi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi derajat $\Delta(s)$ dan menemukan solusi maupun suku impuls $\delta(t)$ akibat kendala aljabar [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Sistem $x'' + x + y = 0, y' + y - x' = 0$; sistem dengan baris turunan kembar $x'+y'+x=1, x'+y'+y=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tandai secara eksplisit jika solusi memuat $\delta(t)$ di $t = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu $\deg\Delta(s)$ terhadap jumlah syarat awal yang diberikan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $x'' + y = 0$, $y' - x' = 0$ ($x_0=0, x'_0=1, y_0=0$). Persamaan 2 memberi $y - x = 0 \implies y = x$, sehingga $x'' + x = 0$ dan $x(t) = y(t) = \sin t$. Cek via Laplace: $\Delta = s^3 + s = s(s^2+1)$, $X = \frac{s}{s(s^2+1)} = \frac{1}{s^2+1} \implies x = \sin t$, cocok! Latihan lanjutan: selesaikan $x' + y' = 0$ dan $x - y = e^{-t}$ dengan $x_0 = 1, y_0 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem DAE indeks tinggi umum.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 2C-2D.</p>
  <h4>Kesalahan umum</h4><p>Menulis konstanta $C_0$ tak perlu ketika kendala aljabar sudah mengikat hubungan $x$ dan $y$.</p>
  </details>

  <details>
  <summary><h3>E. Paket matriks fungsi transfer $G(s)$ dan syarat awal di $t_0 > 0$</h3></summary>

  <p><strong>Catatan:</strong> Latihan menghitung matriks $G(s)$, $G(0)$, $H(t)$ untuk sistem $2\times 2$ serta menyelesaikan sistem dengan syarat awal di $t_0 = 1$ atau $t_0 = 2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu bergerak lancar antara format persamaan diferensial, representasi matriks $G(s)$, dan pergeseran waktu $t_0 > 0$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Hitung $G(s) = C(sI-A)^{-1}B$; cek $G(0)$ dan nilai tunak; selesaikan sistem dengan $\mathbf{x}(2) = [1, -1]^T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa dimensi setiap matriks dan kestabilan sebelum memakai $G(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\tau = t - t_0$ untuk syarat awal di $t_0 > 0$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $A = \begin{pmatrix}-1&0\\2&-3\end{pmatrix}, B = [1, 0]^T, C = [0, 1]$. $G(s) = \frac{2}{(s+1)(s+3)}$, $G(0) = 2/3$, $h(t) = e^{-t} - e^{-3t}$. Cek luas $\int_0^\infty h(t)\,dt = 1 - 1/3 = 2/3 = G(0)$ (benar!). Latihan lanjutan: selesaikan sistem $\mathbf{x}' = A\mathbf{x}$ dengan $\mathbf{x}(1) = [2, 0]^T$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada dimensi $2\times 2$.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 7C dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser seluruh eksponensial menjadi $e^{-(t-1)}$ saat mengembalikan peubah $\tau$ ke $t$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan sistem tiga peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji keterampilan menangani sistem $3\times 3$: kaskade segitiga, sistem tertutup berhukum kekekalan, sistem berumpan balik simetris, serta konversi ODE orde tiga ke sistem.</p>

  <details>
  <summary><h3>A. Paket sistem kaskade (segitiga) tiga peubah</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan rantai peluruhan atau tiga tangki satu arah $x \to y \to z$ secara berurutan tanpa determinan penuh.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $X \to Y \to Z$, menginvers ketiga peubah, dan menemukan waktu puncak peubah perantara $y(t)$ [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Rantai laju berbeda ($r_1, r_2, r_3$); rantai laju kembar ($r_1=r_2=r_3$); kasus tanpa kebocoran di $z$ (uji kekekalan $x+y+z$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan selalu faktor faktorial $1/2!$ pada invers $1/(s+r)^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi berantai: $Y = \frac{k_1}{s+r_2} X$, $Z = \frac{k_2}{s+r_3} Y$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $x' = -2x, y' = 2x - 2y, z' = 2y$ ($x_0=1, y_0=z_0=0$). $X = \frac{1}{s+2} \implies x = e^{-2t}$; $Y = \frac{2}{(s+2)^2} \implies y = 2te^{-2t}$; $Z = \frac{4}{s(s+2)^2} = \frac{1}{s} - \frac{1}{s+2} - \frac{2}{(s+2)^2} \implies z = 1 - e^{-2t} - 2te^{-2t}$. Cek kekekalan: $x + y + z = 1$ identitas! Latihan lanjutan: hitung $t_{\max}$ dan $y_{\max}$ untuk zat antara $y(t)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur segitiga satu arah.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 5A-5B dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa jumlah $x(t)+y(t)+z(t)=1$ saat kompartemen terakhir bersifat penampung tertutup.</p>
  </details>

  <details>
  <summary><h3>B. Paket sistem tertutup tiga peubah (uji kekekalan)</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan sistem tiga kompartemen terhubung bolak-balik yang memiliki akar $s = 0$ akibat kekekalan jumlah.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan faktor $s$ dalam $\Delta(s)$, menemukan distribusi tunak $(x_\infty, y_\infty, z_\infty)$, dan menyelesaikan solusi penuhnya [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Sistem simetris $x \leftrightarrow y \leftrightarrow z$; sistem melingkar (siklis) $x \to y \to z \to x$; verifikasi $\Delta(0) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah elemen pada setiap kolom matriks $A$ bernilai $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat tunak: saat semua laju pertukaran simetris, $x_\infty = y_\infty = z_\infty = (x_0+y_0+z_0)/3$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: sistem melingkar $x' = -x + z, y' = x - y, z' = y - z$ ($x_0=3, y_0=z_0=0$). $\Delta(s) = (s+1)^3 - 1 = s(s^2+3s+3)$. Nilai tunak: $x_\infty = y_\infty = z_\infty = 1$. Invers menggunakan pelengkapan kuadrat $(s+3/2)^2 + 3/4$ menghasilkan osilasi teredam menuju $1$! Latihan lanjutan: hitung $\Delta(s)$ dan solusi $y(t)$ untuk sistem rantai tertutup Bab 5D.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan koefisien laju sederhana ($1$ atau $2$) agar faktorisasi kubik bersih.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 5C-5D.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyadari bahwa akar $s = 0$ selalu ada pada sistem tertutup sehingga bingung memfaktorkan polinomial kubik.</p>
  </details>

  <details>
  <summary><h3>C. Paket sistem $3\times 3$ berumpan balik dengan gaya luar</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan sistem tiga peubah dengan satu gaya luar konstan atau impuls pada kompartemen pertama menggunakan aturan Cramer.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\Delta(s)$ dan determinan pembilang secara efisien serta mengecek keseimbangan tunak $-A^{-1}\mathbf{f}_0$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Sistem rantai bocor $x'=-2x+y+f, y'=x-2y+z, z'=y-2z$; evaluasi nilai tunak saat $f = 4$ konstan; perbandingan respon impuls di $x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh akar $\Delta(s)$ wajib berada di separuh bidang kiri bila menggunakan uji tunak $-A^{-1}\mathbf{f}_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem bocor Bab 5C dengan $f = 4$: cek tunak $-2x+y=-4, x-2y+z=0, y-2z=0 \implies y=2z, x=3z \implies -4z=-4 \implies (x,y,z)_{ss} = (3, 2, 1)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: periksa sistem linear tunak di atas: (1) $-2(3)+2+4 = 0$; (2) $3-2(2)+1 = 0$; (3) $2-2(1) = 0$ (lulus!). Latihan lanjutan: hitung $Y(s)$ dan $y(t)$ untuk masukan impuls $f(t) = 2\delta(t)$ pada sistem yang sama (syarat awal nol).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu masukan agar beban pecahan parsial tetap terkelola.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 5C dan Bab 6A/6D pada dimensi tiga.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung kofaktor $(2,1)$ saat menyusun $\Delta_Y$.</p>
  </details>

  <details>
  <summary><h3>D. Paket konversi ODE orde tiga ke sistem dan kembali lagi</h3></summary>

  <p><strong>Catatan:</strong> Latihan dua arah: mengubah ODE orde tiga (dengan dan tanpa turunan masukan) ke sistem $(A, B, C, D)$ serta membuktikan fungsi transfernya identik.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi secara aljabar bahwa representasi ruang keadaan menghasilkan $\Delta(s)$ dan $H(s)$ yang sama persis [S2, S3].</p>
  <h4>Poin bahasan</h4><p>ODE $y''' + 6y'' + 11y' + 6y = 6u(t)$; ODE dengan turunan $u'(t)$; verifikasi $\det(sI-A)$ dan nilai $H(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi koefisien $y'''$ menjadi $1$ sebelum mengisi baris terakhir $A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk pendamping $3\times 3$: $A = \begin{pmatrix}0&1&0\\0&0&1\\-a_0&-a_1&-a_2\end{pmatrix}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: untuk $y''' + 6y'' + 11y' + 6y = 6u$, $\det(sI-A) = s^3 + 6s^2 + 11s + 6 = (s+1)(s+2)(s+3)$. Cek $H(0) = 6/6 = 1$. Latihan lanjutan: ubah $H(s) = \frac{2s+1}{(s+1)(s+2)(s+3)}$ ke bentuk kanonik terkendali dan cek $G(0) = 1/6$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan bentuk kanonik terkendali.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 9A-9C.</p>
  <h4>Kesalahan umum</h4><p>Mengisi baris pertama alih-alih baris terakhir matriks pendamping.</p>
  </details>

  <details>
  <summary><h3>E. Paket pemanfaatan simetri untuk sistem $3\times 3$</h3></summary>

  <p><strong>Catatan:</strong> Latihan mereduksi masalah $3\times 3$ simetris ($x_1 = x_3$) menjadi dua subsistem yang jauh lebih kecil menggunakan jumlah dan selisih peubah.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk peubah simetris $p = x + z$ dan antisimetris $q = x - z$ untuk memangkas perhitungan menjadi $2\times 2$ dan $1\times 1$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Transformasi $q = x - z$ dan $p = x + z$; pemisahan persamaan $q' = -2q$ (mandiri!) dari sistem $(p, y)$; pemulihan $x = (p+q)/2, z = (p-q)/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri kiri-kanan hanya berlaku bila laju kopling di kedua ujung identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Contoh 5C ($x'=-2x+y, y'=x-2y+z, z'=y-2z$): $q' = -2q$ dan $p' = -2p + 2y, y' = p - 2y$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: selesaikan dengan $x_0=1, y_0=z_0=0$ ($p_0=1, q_0=1$): langsung $q(t) = e^{-2t}$ dan untuk $(p, y)$ determinannya $(s+2)^2-2$, memberi $p(t) = e^{-2t}\cosh(\sqrt{2}t)$ dan $y(t) = \frac{1}{\sqrt{2}}e^{-2t}\sinh(\sqrt{2}t)$. Jadi $x(t) = \frac{1}{2}e^{-2t}(\cosh\sqrt{2}t + 1)$ dan $z(t) = \frac{1}{2}e^{-2t}(\cosh\sqrt{2}t - 1)$! Latihan lanjutan: verifikasi di $t = 0$ dan di $y'(0) = 1$.</p>
  <h4>Batas Cakupan</h4><p>Trik ini hanya untuk sistem dengan simetri cermin sempurna.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5E menjadi keterampilan lanjutan berdaya tinggi.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $(p + q)$ dengan $2$ saat memulihkan $x(t)$ dan $z(t)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita dua tangki terhubung</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan sistem linier Laplace secara penuh pada pemodelan dua tangki pencampuran garam/zat terlarut yang saling terhubung timbal balik, lengkap dengan pengisian awal, masukan air garam luar, dan penutupan katup.</p>

  <details>
  <summary><h3>A. Model neraca massa dua tangki dengan aliran balik</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sistem dua ODE orde satu untuk jumlah zat $x(t), y(t)$ (dalam gram/kg) dari laju aliran masuk, keluar, dan resirkulasi antar-tangki.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan diferensial neraca massa dengan satuan konsisten ($\text{g/menit}$) dan memeriksa kekekalan volume tiap tangki [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Tangki 1 volume $V_1$, tangki 2 volume $V_2$; laju aliran masuk luar $q_{\text{in}}$, antar-tangki $q_{12}, q_{21}$, keluar luar $q_{\text{out}}$; syarat volume konstan ($q_{\text{masuk}} = q_{\text{keluar}}$ di tiap tangki).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $x(t)$ adalah massa zat ($\text{g}$) di tangki 1 bervolume tetap $V_1$ ($\text{L}$), maka konsentrasinya adalah $x(t)/V_1$ ($\text{g/L}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$x' = q_{\text{in}} C_{\text{in}}(t) + \frac{q_{21}}{V_2} y - \frac{q_{12}+q_{\text{out1}}}{V_1} x$ dan $y' = \frac{q_{12}}{V_1} x - \frac{q_{21}+q_{\text{out2}}}{V_2} y$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh spesifikasi: $V_1 = V_2 = 100\text{ L}$. Air garam $C_{\text{in}} = 5\text{ g/L}$ masuk ke tangki 1 dengan laju $q_{\text{in}} = 10\text{ L/min}$; dari 1 ke 2 sebesar $q_{12} = 20\text{ L/min}$; dari 2 ke 1 sebesar $q_{21} = 10\text{ L/min}$; keluar dari 2 sebesar $q_{\text{out2}} = 10\text{ L/min}$. Cek volume: tangki 1 masuk $10+10=20$ keluar $20$ (tetap); tangki 2 masuk $20$ keluar $10+10=20$ (tetap). Model: $x' = 50 - 0{,}2x + 0{,}1y$, $y' = 0{,}2x - 0{,}2y$. Latihan: ubah satuan jika $V_2 = 50\text{ L}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pencampuran sempurna seketika (CSTR ideal) di kedua tangki.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemodelan kompartemen Buku 14 Bab 16B ke sistem dua tangki terkopel.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah total debit masuk dan keluar di masing-masing tangki sudah sama (volume konstan).</p>
  </details>

  <details>
  <summary><h3>B. Penyelesaian dua tangki berinput langkah konstan</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan model Bab 15A dari kondisi awal air murni ($x(0)=0, y(0)=0$) menggunakan transformasi Laplace dan memverifikasi nilai tunak.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $x(t)$ dan $y(t)$ secara eksak, menentukan akar karakteristiknya, dan memeriksa konsentrasi tunak kedua tangki sama dengan $C_{\text{in}}$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Transformasi Laplace $(s+0{,}2)X - 0{,}1Y = 50/s$, $-0{,}2X + (s+0{,}2)Y = 0$; pemfaktoran $\Delta(s) = s^2 + 0{,}4s + 0{,}02$; pecahan parsial; cek $x(\infty)=y(\infty) = 500\text{ g}$ ($5\text{ g/L}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat tunak pada aliran kontinu masuk $C_{\text{in}}$ tanpa reaksi kimia, konsentrasi di semua tangki wajib menyamai $C_{\text{in}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta(s) = (s + 0{,}2)^2 - 0{,}02$, dengan akar $r_1 = 0{,}2 - 0{,}1\sqrt{2} \approx 0{,}0586$ dan $r_2 = 0{,}2 + 0{,}1\sqrt{2} \approx 0{,}3414$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perhitungan: $Y(s) = \frac{10}{s[(s+0{,}2)^2 - 0{,}02]} = \frac{500}{s} - \frac{500(s+0{,}2)}{(s+0{,}2)^2-0{,}02} - \frac{500\cdot 0{,}2}{(s+0{,}2)^2-0{,}02}$. Diperoleh $y(t) = 500[1 - e^{-0{,}2t}(\cosh(0{,}1\sqrt{2}t) + \sqrt{2}\sinh(0{,}1\sqrt{2}t))]$. Cek di $t=0$: $y(0) = 0$; di $t\to\infty$: $y \to 500\text{ g}$ ($5\text{ g/L}$!). Latihan: turunkan $x(t)$ dari $x = 5y' + y$ dan cek $x(0)=0, x(\infty)=500$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi kimia orde satu di dalam tangki.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 3, Bab 4, dan Bab 6A pada studi kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung nilai tunak $y(\infty)$ akibat lupa membagi konstanta $10$ dengan $0{,}02$ ($10/0{,}02 = 500$).</p>
  </details>

  <details>
  <summary><h3>C. Skenario penutupan katup garam pada $t = T$ (pulsa)</h3></summary>

  <p><strong>Catatan:</strong> Menghentikan aliran garam masuk pada $t = 20\text{ menit}$ (diganti air murni) menggunakan fungsi langkah $50[1 - u_{20}(t)]$ lalu melacak pembilasan kedua tangki.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan superposisi tunda waktu dari Bab 6C untuk melacak kenaikan lalu peluruhan zat di kedua tangki [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Input $f(t) = 50[1 - u_{20}(t)]$; pemanfaatan ulang solusi dasar $(x_u, y_u)$ Bab 15B; evaluasi nilai saat $t = 20$ dan analisis ekor peluruhan menuju nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika katup garam ditutup ($t \ge 20$), kedua tangki perlahan dibilas menuju $0\text{ g}$ sesuai konstanta waktu dominan $\tau_1 = 1/r_1 \approx 17{,}1\text{ menit}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$x(t) = x_u(t) - u_{20}(t) x_u(t - 20)$ dan $y(t) = y_u(t) - u_{20}(t) y_u(t - 20)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh evaluasi kualitatif: karena $\tau_1 \approx 17{,}1\text{ menit}$, pada $t = 20\text{ menit}$ ($\approx 1{,}17\tau_1$) tangki 1 dan 2 belum penuh mencapai $500\text{ g}$. Menariknya, setelah katup ditutup di $t=20$, tangki 1 langsung mulai turun, namun tangki 2 masih bisa <strong>naik sesaat</strong> sebelum akhirnya ikut turun karena masih menerima air lebih pekat dari tangki 1! Latihan: tulis ekspresi lengkap $y(t)$ untuk $t \ge 20$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan satu siklus buka-tutup.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6C dengan intuisi tunda kompartemen Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tangki 2 langsung turun tepat pada $t = 20$ tanpa memperhatikan bahwa aliran $q_{12}$ masih membawa garam dari tangki 1.</p>
  </details>

  <details>
  <summary><h3>D. Kasus tumpahan garam instan di tangki pertama</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan skenario pencemaran sesaat $M = 200\text{ g}$ yang dituangkan seketika ke tangki 1 pada $t = 0$ (atau $t = 5$) memakai impuls Dirac $200\delta(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung profil konsentrasi setelah tumpahan instan dan menentukan waktu puncak konsentrasi di tangki kedua [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi tumpahan $200\delta(t)$ dengan kondisi awal $x(0^+)=200, y(0^+)=0$; solusi $y(t) = \frac{40}{0{,}1\sqrt{2}}e^{-0{,}2t}\sinh(0{,}1\sqrt{2}t)$; waktu puncak di tangki 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem tangki, massa tumpahan instan $M$ menghasilkan lompatan massa $x(0^+) = M$ sementara $y(0^+) = 0$ tetap nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Y(s) = \frac{0{,}2 \times 200}{(s+0{,}2)^2 - 0{,}02} = \frac{40}{(s+r_1)(s+r_2)} \implies y(t) = \frac{40}{r_2 - r_1}(e^{-r_1 t} - e^{-r_2 t})$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $r_1 \approx 0{,}0586$ dan $r_2 \approx 0{,}3414$ ($r_2 - r_1 \approx 0{,}2828$), $y(t) \approx 141{,}4(e^{-0{,}0586t} - e^{-0{,}3414t})$. Menggunakan rumus Bab 10B: $t_{\max} = \frac{\ln(0{,}3414/0{,}0586)}{0{,}2828} \approx 6{,}23\text{ menit}$, dengan puncak $y_{\max} \approx 141{,}4(0{,}694 - 0{,}119) \approx 81{,}3\text{ g}$ ($0{,}813\text{ g/L}$). Latihan: cek kekekalan total massa keluar $\int_0^\infty 0{,}1 y(t)\,dt = 200\text{ g}$!</p>
  <h4>Batas Cakupan</h4><p>Hanya satu tumpahan impuls tunggal.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6D dan Bab 10B dalam kasus fisis lingkungan.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa integral massa keluar terhadap $200\text{ g}$ untuk mengonfirmasi tidak ada salah faktor skala.</p>
  </details>

  <details>
  <summary><h3>E. Efek laju resirkulasi terhadap waktu pencampuran</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan akar sistem Bab 15A saat resirkulasi $q_{21}$ diperbesar dari $0$ (tanpa balik), $10$, hingga $50\text{ L/min}$ (pencampuran sangat cepat).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara analitik mengapa memperbesar resirkulasi mempercepat penyamaan kedua tangki (mode cepat) namun memperlambat pembilasan total keluar ($r_1 \to 0{,}05$) [S3].</p>
  <h4>Poin bahasan</h4><p>Variasi $q_{21}$ dengan $q_{\text{in}} = q_{\text{out}} = 10$ tetap; pergeseran akar $r_1, r_2$; limit $q_{21} \to \infty$ di mana dua tangki bergabung menjadi satu tangki besar bervolume $200\text{ L}$ ($r_1 \to 10/200 = 0{,}05$).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $q_{21} \to \infty$, kedua tangki selalu berkonentrasi sama sehingga berperilaku seperti satu tangki tunggal bervolume $V_1 + V_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat $q_{21} = 0$ (kaskade murni): $r_1 = r_2 = 0{,}1$. Saat $q_{21} = 10$: $r_1 \approx 0{,}0586, r_2 \approx 0{,}3414$. Saat $q_{21} \to \infty$: $r_1 \to 0{,}05, r_2 \to \infty$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh analisis: memperbesar resirkulasi membuat isi tangki 1 dan tangki 2 cepat seragam (karena $r_2$ membesar cepat), tetapi laju pembersihan ke luar justru melambat dari akar $0{,}1$ menjadi mendekati $0{,}05$ (dua kali lebih lama)! Latihan: hitung akar $r_1, r_2$ untuk kasus $q_{21} = 30\text{ L/min}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi parametrik; tidak membahas optimasi pompa atau biaya energi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan wawasan desain proses sebelum beralih ke analisis jangka panjang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira resirkulasi besar mempercepat pembilasan garam keluar dari sistem tangki.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir perilaku jangka panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat nasib akhir sistem ($t \to \infty$) langsung dari domain $s$ dan sifat matriks $A$ tanpa harus menginvers seluruh komponen $\mathbf{X}(s)$.</p>

  <details>
  <summary><h3>A. Teorema nilai akhir vektor dan syarat keberlakuannya</h3></summary>

  <p><strong>Catatan:</strong> Memperluas Teorema Nilai Akhir dari Buku 13 ke vektor $\lim_{t\to\infty} \mathbf{x}(t) = \lim_{s\to 0^+} s\mathbf{X}(s)$ dengan syarat seluruh kutub $s\mathbf{X}(s)$ di OLHP.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas akhir kedua/ketiga peubah sekaligus dan mendeteksi kapan teorema tersebut gagal berlaku [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Syarat semua akar $\det(sI-A)=0$ berbagian real negatif (kecuali satu kutub sederhana di $s=0$ pada sistem konservatif!); kasus gagal akibat akar di sumbu imajiner atau separuh kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas akhir vektor $\mathbf{x}_\infty = \lim_{s\to 0^+} s\mathbf{X}(s)$ sah hanya bila seluruh komponen $\mathbf{x}(t)$ benar-benar konvergen menuju vektor konstan berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\mathbf{f}(t) \to \mathbf{f}_0$ dan semua akar $\Delta(s)$ di OLHP: $\mathbf{x}_\infty = \lim_{s\to 0^+} s(sI-A)^{-1}(\mathbf{x}_0 + \mathbf{F}(s)) = -A^{-1}\mathbf{f}_0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua tangki Bab 15B ($A = \begin{pmatrix}-0{,}2&0{,}1\\0{,}2&-0{,}2\end{pmatrix}, \mathbf{f}_0 = [50, 0]^T$): $\det A = 0{,}02$, $-A^{-1} = \frac{1}{0{,}02}\begin{pmatrix}0{,}2&0{,}1\\0{,}2&0{,}2\end{pmatrix}$. Maka $\mathbf{x}_\infty = [500, 500]^T$ (langsung didapat tanpa pecahan parsial!). Latihan: terapkan untuk sistem $3\times 3$ bocor Bab 14C.</p>
  <h4>Batas Cakupan</h4><p>Jangan digunakan pada osilator harmonik tak teredam ($s = \pm i\omega$) atau sistem tak stabil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Teorema Nilai Akhir Buku 13 dengan matriks penguatan DC Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan $\lim_{s\to 0} s\mathbf{X}(s)$ pada $x' = 2x + y, y' = x + 2y$ (akar $+3$ dan $+1$) sehingga memperoleh nilai negatif tak masuk akal.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi cepat kestabilan dari jejak dan determinan ($2\times 2$)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan tanda $\operatorname{tr}(A)$ dan $\det(A)$ pada polinomial $\Delta(s) = s^2 - \operatorname{tr}(A)s + \det(A)$ untuk menilai nasib jangka panjang sistem $2\times 2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah seluruh solusi meluruh ke nol, menuju konstanta, berosilasi tetap, atau meledak hanya dalam dua penjumlahan dan satu perkalian [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Kondisi stabil asimtotik $2\times 2$: $\operatorname{tr}(A) < 0$ dan $\det(A) > 0$; kondisi pelana (tak stabil): $\det(A) < 0$; kondisi osilator murni: $\operatorname{tr}(A) = 0$ dan $\det(A) > 0$; diskriminan osilasi $\operatorname{tr}^2 - 4\det$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk matriks $A = \begin{pmatrix}a&b\\c&d\end{pmatrix}$, jejak adalah $\operatorname{tr}(A) = a + d$ dan determinan adalah $\det(A) = ad - bc$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Stabil asimtotik $\iff \operatorname{tr}(A) < 0 \text{ dan } \det(A) > 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (1) $A = \begin{pmatrix}-2&1\\1&-2\end{pmatrix}$: $\operatorname{tr}=-4<0, \det=3>0$ (stabil asimtotik, semua akar negatif!); (2) $A = \begin{pmatrix}2&1\\1&2\end{pmatrix}$: $\operatorname{tr}=4>0, \det=3>0$ (tak stabil, kedua akar positif!); (3) $A = \begin{pmatrix}0&1\\-4&0\end{pmatrix}$: $\operatorname{tr}=0, \det=4>0$ (osilasi abadi!). Latihan: klasifikasikan kestabilan dari $A = \begin{pmatrix}-1&3\\2&-4\end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4><p>Syarat $\operatorname{tr} < 0, \det > 0$ ini <strong>hanya</strong> cukup untuk $2\times 2$; untuk $3\times 3$ perlu kriteria Routh-Hurwitz atau pencarian akar eksplisit.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aljabar determinan Bab 1C ke prediksi nasib jangka panjang sistem.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\operatorname{tr}(A) < 0$ saja sudah cukup untuk menjamin kestabilan (padahal jika $\det(A) < 0$ tetap ada satu akar positif!).</p>
  </details>

  <details>
  <summary><h3>C. Prediksi vektor arah asimtotik untuk sistem tumbuh</h3></summary>

  <p><strong>Catatan:</strong> Menentukan rasio $x(t)/y(t)$ saat $t \to \infty$ pada sistem dengan akar real positif terbesar (dominan) $\lambda_{\max} > 0$ tanpa menghitung solusi lengkap.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi laju tumbuh eksponensial dominan dan perbandingan jangka panjang antar-peubah pada sistem tak stabil [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Suku dengan eksponensial $e^{\lambda_{\max} t}$ mendominasi seluruh suku lain saat $t$ besar; rasio residu $R_{X}/R_{Y}$ di kutub $s = \lambda_{\max}$ tepat sama dengan perbandingan $x(t)/y(t)$ jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\lambda_{\max}$ adalah akar real terbesar tunggal dari $\Delta(s) = 0$, maka $\lim_{t\to\infty} \frac{x(t)}{y(t)} = \lim_{s\to\lambda_{\max}} \frac{\Delta_X(s)}{\Delta_Y(s)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio asimtotik: $\frac{x(t)}{y(t)} \approx \frac{\operatorname{Res}(X, \lambda_{\max})}{\operatorname{Res}(Y, \lambda_{\max})}$ untuk $t$ besar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 1E ($x' = 2x+y, y' = x+2y$, $x_0=1, y_0=0$): akar terbesar $\lambda_{\max} = 3$. Langsung dari $X = \frac{s-2}{(s-1)(s-3)}$ dan $Y = \frac{1}{(s-1)(s-3)}$, rasio di $s=3$ adalah $\frac{3-2}{1} = 1$, sehingga jangka panjang $x(t) \approx y(t)$! Cek solusi eksak: $\frac{e^{3t}+e^t}{e^{3t}-e^t} \to 1$. Latihan: cari rasio asimtotik untuk sistem Latihan 13A ($x'=x+2y, y'=4x+3y$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan vektor eigen formal yang menjadi dasar rasio ini dibahas di Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman sistem tak stabil tanpa harus menggambar bidang fasa.</p>
  <h4>Kesalahan umum</h4><p>Mengambil limit $s \to 0$ alih-alih $s \to \lambda_{\max}$ saat menghitung rasio asimtotik sistem tumbuh.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir waktu menetap sistem multi-peubah</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan kutub stabil paling kanan $\sigma_{\max} = \max_k \operatorname{Re}(p_k) < 0$ untuk menaksir kapan seluruh peubah sistem sudah mencapai keseimbangan dalam pita $2\%$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan durasi transien sistem dua maupun tiga peubah langsung dari lokasi akar $\Delta(s)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Dominasi kutub paling lambat; taksiran $t_s \approx 4 / |\sigma_{\max}|$; perbedaan ketika satu peubah tak memuat mode lambat akibat pembatalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem stabil asimtotik, konstanta waktu paling lambat adalah $\tau_{\max} = 1 / |\sigma_{\max}|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksiran praktis waktu menetap sistem keseluruhan: $t_s(2\%) \approx \frac{4}{\min_k |\operatorname{Re}(p_k)|}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua tangki Bab 15B, akar adalah $-0{,}0586$ dan $-0{,}3414$. Maka $\tau_{\max} = 1/0{,}0586 \approx 17{,}1\text{ menit}$ dan waktu menetap menuju $98\%$ ($490\text{ g}$) sekitar $4 \times 17{,}1 \approx 68\text{ menit}$. Latihan: taksir $t_s(2\%)$ untuk sistem $3\times 3$ simetris Bab 5C (akar $-2$ dan $-2 \pm \sqrt{2}$).</p>
  <h4>Batas Cakupan</h4><p>Taksiran ini bersifat panduan urutan besar; nilai eksak dapat bergantung pada residu syarat awal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kutub dominan Buku 15 Bab 10D ke sistem multi-peubah.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata semua akar untuk menaksir waktu menetap alih-alih akar yang paling lambat (paling dekat ke sumbu imajiner).</p>
  </details>

  <details>
  <summary><h3>E. Sistem konservatif vs. disipatif dalam jangka panjang</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan tiga kelas fisik jangka panjang: sistem disipatif (energi habis, $\sigma_k < 0$), konservatif (energi kekal, $\sigma_k = 0$), dan berumpan energi (tak stabil).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menautkan tanda bagian real akar $\Delta(s)$ langsung ke hukum kekekalan atau disipasi energi fisis [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Rangkaian RLC beresistor vs. LC murni; sistem tangki tertutup vs. bocor; pegas berperedam vs. tak teredam; peran gaya luar sinusoidal dalam mempertahankan osilasi tunak meski sistem disipatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem disipatif pasif (dengan $R > 0$ atau peredam $c > 0$) tidak pernah memiliki kutub di separuh bidang kanan terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan fisik: $R > 0 \implies$ akar di OLHP (meluruh); $R = 0 \implies$ akar di sumbu imajiner (berayun kekal) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua loop listrik, adanya resistor selalu menyerap energi sehingga respon masukan-nol selalu meluruh ke nol; jika ada sumber tegangan sinusoid $V_0\sin\omega t$, yang bertahan di $t \to \infty$ murni hanya komponen paksa berfrekuensi $\omega$. Latihan: jelaskan mengapa sistem dua tangki tertutup Bab 5D memiliki akar $s = 0$ (tidak meluruh ke nol).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum melihat kaitan formal dengan matriks eksponensial $e^{At}$ di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh temuan Bab 10 dan Bab 15 ke prinsip fisis universal.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem disipatif pasif yang diberi sumber AC tetap akan meluruh ke nol saat $t \to \infty$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Transformasi dan bentuk matriks</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun jembatan konseptual yang bersih antara invers matriks resolven $\mathcal{L}^{-1}\{(sI-A)^{-1}\}$ dan matriks eksponensial $e^{At}$, tanpa mengambil alih teori ruang fasa penuh yang menjadi milik Rumpun 05.</p>

  <details>
  <summary><h3>A. Identitas fundamental $e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan dari deret pangkat matriks bahwa transformasi Laplace dari $e^{At}$ adalah matriks resolven $(sI - A)^{-1}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $e^{At}$ untuk matriks $2\times 2$ sederhana langsung melalui invers transformasi Laplace tanpa mencari vektor eigen [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Deret $e^{At} = I + At + \frac{A^2 t^2}{2!} + \dots$; transformasi suku-per-suku $\frac{I}{s} + \frac{A}{s^2} + \frac{A^2}{s^3} + \dots = (sI - A)^{-1}$; sifat $e^{A\cdot 0} = I$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks eksponensial $e^{At}$ adalah solusi fundamental unik dari persamaan matriks $\frac{d}{dt}\Phi(t) = A\Phi(t)$ dengan $\Phi(0) = I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}\{e^{At}\} = (sI - A)^{-1} \iff e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $A = \begin{pmatrix}0 & 1 \\ -1 & 0\end{pmatrix}$, $(sI-A)^{-1} = \frac{1}{s^2+1}\begin{pmatrix}s&1\\-1&s\end{pmatrix}$. Invers elemen per elemen: $e^{At} = \begin{pmatrix}\cos t & \sin t \\ -\sin t & \cos t\end{pmatrix}$ (matriks rotasi!). Cek di $t=0$: $I$. Latihan: hitung $e^{At}$ untuk $A = \begin{pmatrix}1 & 1 \\ 0 & 1\end{pmatrix}$ memakai invers Laplace.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai metode alternatif perhitungan $e^{At}$ lewat Laplace; diagonalisasi dan bentuk Jordan penuh dibahas pada Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi resolven Bab 7A dan Bab 8A dengan teori sistem linier lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Mengira $e^{At}$ sama dengan eksponensial masing-masing elemen matriks secara terpisah (padahal hanya benar untuk matriks diagonal!).</p>
  </details>

  <details>
  <summary><h3>B. Rumus variasi parameter matriks lewat konvolusi</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bahwa invers dari $(sI-A)^{-1}\mathbf{F}(s)$ menghasilkan rumus variasi parameter vektor $\int_0^t e^{A(t-\tau)}\mathbf{f}(\tau)\,d\tau$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan solusi total sistem linier tak homogen dalam bentuk kompak $e^{At}\mathbf{x}_0 + \int_0^t e^{A(t-\tau)}\mathbf{f}(\tau)\,d\tau$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Penerapan Teorema Konvolusi pada produk matriks $(sI-A)^{-1}\mathbf{F}(s)$; kesetaraan antara pendekatan Laplace dan rumus variasi parameter klasik di Rumpun 05.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku pertama $e^{At}\mathbf{x}_0$ adalah respon masukan-nol; suku kedua adalah integral konvolusi respon impuls matriks terhadap $\mathbf{f}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{x}(t) = e^{At}\mathbf{x}_0 + \int_0^t e^{A(t-\tau)}\mathbf{f}(\tau)\,d\tau$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $A = \begin{pmatrix}0&1\\-1&0\end{pmatrix}$ ($\mathbf{x}_0 = [1, 0]^T$, $\mathbf{f}(t) = [0, f(t)]^T$): langsung diperoleh $x(t) = \cos t + \int_0^t \sin(t-\tau)f(\tau)\,d\tau$ dan $y(t) = -\sin t + \int_0^t \cos(t-\tau)f(\tau)\,d\tau$. Latihan: verifikasi $x'(t) = y(t)$ dari rumus integral ini.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai jembatan penutup teoritis; variasi parameter matriks umum untuk $A(t)$ berada di Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Teorema Konvolusi Buku 15 Bab 9A dengan Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan perkalian menjadi $\int_0^t \mathbf{f}(\tau) e^{A(t-\tau)}\,d\tau$ yang tidak valid secara dimensi.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung $e^{At}$ pada matriks blok dan akar kembar</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan betapa nyamannya menghitung $e^{At}$ via Laplace pada matriks segitiga atau cacat tanpa perlu mencari vektor eigen tergeneralisasi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $e^{At}$ untuk matriks Jordan $2\times 2$ dan $3\times 3$ dalam beberapa baris aljabar Laplace [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Matriks blok Jordan $J = \begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}$; invers $(sI-J)^{-1} = \begin{pmatrix}1/(s-\lambda) & 1/(s-\lambda)^2 \\ 0 & 1/(s-\lambda)\end{pmatrix}$; invers langsung memberi $e^{\lambda t}\begin{pmatrix}1&t\\0&1\end{pmatrix}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks Jordan $3\times 3$, elemen sudut kanan atas otomatis menghasilkan $\frac{1}{2}t^2 e^{\lambda t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $J = \begin{pmatrix}\lambda&1&0\\0&\lambda&1\\0&0&\lambda\end{pmatrix}$: $e^{Jt} = e^{\lambda t}\begin{pmatrix}1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1\end{pmatrix}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi dengan $A = \begin{pmatrix}3&-1\\1&1\end{pmatrix}$ (Bab 4D): $(sI-A)^{-1} = \frac{1}{(s-2)^2}\begin{pmatrix}s-1&-1\\1&s-3\end{pmatrix} = \frac{1}{s-2}I + \frac{1}{(s-2)^2}\begin{pmatrix}1&-1\\1&-1\end{pmatrix}$, sehingga $e^{At} = e^{2t}\begin{pmatrix}1+t & -t \\ t & 1-t\end{pmatrix}$. Cek kolom pertama: cocok persis dengan Contoh 4D! Latihan: cek kolom kedua.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perhitungan berbasis Laplace; bukti umum teorema Cayley-Hamilton dibahas di mata kuliah aljabar linier.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa banyak buku teknik lebih menyukai Laplace untuk sistem akar berulang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap matriks cacat tidak memiliki $e^{At}$ karena tidak dapat didiagonalisasi.</p>
  </details>

  <details>
  <summary><h3>D. Sifat-sifat kunci matriks eksponensial via Laplace</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi sifat dasar $\frac{d}{dt}e^{At} = A e^{At}$, $e^{A(t+\tau)} = e^{At} e^{A\tau}$, dan $\det(e^{At}) = e^{\operatorname{tr}(A)t}$ pada contoh hasil Bab 17A-17C.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek kebenaran hasil perhitungan $e^{At}$ memakai tiga sifat verifikasi (nilai $t=0$, turunan, dan determinan) [S3].</p>
  <h4>Poin bahasan</h4><p>Uji 1: $e^{A\cdot 0} = I$; Uji 2: $\frac{d}{dt}e^{At} = A e^{At}$; Uji 3: $\det(e^{At}) = e^{\operatorname{tr}(A)t}$ (rumus Jacobi/Liouville).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Jacobi menyatakan determinan matriks fundamental $e^{At}$ selalu sama dengan $e^{\operatorname{tr}(A)t}$ untuk setiap matriks persegi $A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: $\det(e^{At}) = e^{\operatorname{tr}(A)t}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji pada Contoh 17C ($A = \begin{pmatrix}3&-1\\1&1\end{pmatrix}, \operatorname{tr}(A) = 4$): $\det(e^{At}) = e^{4t}[(1+t)(1-t) - (-t)(t)] = e^{4t}[1 - t^2 + t^2] = e^{4t}$ (lulus 100%!). Uji pada rotasi Bab 17A ($\operatorname{tr}=0$): $\cos^2 t + \sin^2 t = 1 = e^0$ (lulus!). Latihan: terapkan ketiga uji pada $e^{At}$ untuk $A = \begin{pmatrix}-2&1\\1&-2\end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami pembuktian rumus Jacobi untuk matriks $n\times n$ umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat validasi elegan bagi perhitungan Bab 17A dan 17C.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung eksponen pada rumus Jacobi sebagai $e^{\det(A)t}$ alih-alih $e^{\operatorname{tr}(A)t}$.</p>
  </details>

  <details>
  <summary><h3>E. Batas hubungan dengan Rumpun 05</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan garis pemisah antara materi Buku 16 (metode aljabar Laplace) dan materi Rumpun 05 (geometri ruang fasa, nilai eigen, dan stabilitas kualitatif).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan analisis lanjutan yang melibatkan potret fasa, titik setimbang, atau sistem nonlinier ke Rumpun 05 dan Rumpun 06 [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan cakupan: Laplace (MNA, input diskontinu/impuls, $G(s)$, $e^{At}$ aljabar) vs. Rumpun 05 (vektor eigen, potret fasa, klasifikasi simpul/fokus/pelana) vs. Rumpun 06 (nonlinier).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua pendekatan saling melengkapi: Rumpun 05 memberi pemahaman geometris ruang keadaan, sedangkan Buku 16 memberi jalur komputasi langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta navigasi: $\text{Buku 16 (Laplace sistem)} \leftrightarrow \text{Rumpun 05 (eigen \& ruang fasa)} \to \text{Rumpun 06 (nonlinier)}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (a) selesaikan sistem dua tangki dengan katup buka-tutup $\to$ Buku 16; (b) gambar garis arah dan klasifikasikan titik asal sebagai fokus stabil $\to$ Rumpun 05; (c) analisis sistem predator-mangsa Lotka-Volterra $\to$ Rumpun 06. Latihan: klasifikasikan tiga topik lanjutan tersebut sesuai tujuan analisisnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan metode ruang fasa baru.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok teori sistem dan menjadi jembatan ke kajian kasus final rangkaian tergandeng Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap salah satu metode (Laplace vs. eigen) selalu lebih unggul di semua situasi tanpa melihat apakah masalahnya berupa MNA diskontinu atau analisis geometris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rangkaian tergandeng</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh keterampilan Buku 16 dalam satu kajian kasus lengkap: rangkaian listrik dua loop tergandeng (RL-RL atau RC-RL) di bawah tegangan sumber langkah dan pulsa, ditambah rangkuman penutup Rumpun 04.</p>

  <details>
  <summary><h3>A. Model rangkaian dua loop dengan hukum tegangan Kirchhoff</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sistem dua persamaan diferensial arus mesh $i_1(t), i_2(t)$ dari rangkaian dua loop RL yang berbagi resistor tengah $R_2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum tegangan Kirchhoff (KVL) pada kedua loop untuk membentuk sistem linier $2\times 2$ bersatuan SI lengkap [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Loop 1 memuat sumber $v_s(t)$, induktor $L_1$, dan resistor cabang bersama $R_2$; Loop 2 memuat $R_2$, resistor beban $R_3$, dan induktor $L_2$; penyusunan sistem $L_1 i_1' + R_2(i_1 - i_2) = v_s(t)$ dan $L_2 i_2' + (R_2+R_3)i_2 - R_2 i_1 = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus mesh $i_1, i_2$ ($\text{A}$), induktansi $L_1, L_2$ ($\text{H}$), resistansi $R_2, R_3$ ($\Omega$), sumber $v_s$ ($\text{V}$). Syarat awal energi nol: $i_1(0) = i_2(0) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $L_1 = L_2 = 1\text{ H}$, $R_2 = 2\,\Omega$, $R_3 = 1\,\Omega$: $i_1' + 2i_1 - 2i_2 = v_s(t)$ dan $i_2' - 2i_1 + 3i_2 = 0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemeriksaan fisik: saat tunak DC ($i_1'=i_2'=0$), cabang induktor menjadi hubungan singkat. Resistansi total $R_{\text{eq}} = R_2 \parallel R_3 = \frac{2 \times 1}{2 + 1} = \frac{2}{3}\,\Omega$. Jika $v_s = 12\text{ V}$, maka $i_{1,\infty} = 12/(2/3) = 18\text{ A}$. Verifikasi dengan persamaan tunak: $2(i_1-i_2)=12 \implies i_1-i_2=6$ dan $3i_2-2i_1=0 \implies i_1=1{,}5 i_2 \implies 0{,}5 i_2 = 6 \implies i_2 = 12\text{ A}, i_1 = 18\text{ A}$. Cek arus pada $R_2$ adalah $i_1 - i_2 = 6\text{ A}$ ($6 \times 2 = 12\text{ V}$), arus pada $R_3$ adalah $12\text{ A}$ ($12 \times 1 = 12\text{ V}$). Benar! Latihan: tulis sistem dalam bentuk matriks $\mathbf{i}' = A\mathbf{i} + B v_s$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas dua loop RL; rangkaian dengan kapasitor tambahan atau tiga loop merupakan perluasan langsung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemodelan rangkaian dari Buku 14 Bab 18 dan sistem $2\times 2$ Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa arus yang melewati resistor cabang bersama $R_2$ adalah selisih $(i_1 - i_2)$, bukan $i_1$ saja.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi, determinan, dan matriks fungsi transfer</h3></summary>

  <p><strong>Catatan:</strong> Mentransformasi sistem dua loop Bab 18A, menghitung $\Delta(s)$, dan menurunkan matriks fungsi transfer arus terhadap tegangan sumber.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $I_1(s)/V_s(s)$ dan $I_2(s)/V_s(s)$ serta memverifikasi lokasi kutub kestabilannya [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Matriks $sI - A = \begin{pmatrix} s+2 & -2 \\ -2 & s+3 \end{pmatrix}$; determinan $\Delta(s) = (s+2)(s+3) - 4 = s^2 + 5s + 2$; dua akar real negatif; perhitungan $G_1(s)$ dan $G_2(s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $B = [1, 0]^T$, fungsi transfer kedua arus adalah kolom pertama dari $(sI - A)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$G(s) = \begin{pmatrix} I_1(s)/V_s(s) \\ I_2(s)/V_s(s) \end{pmatrix} = \frac{1}{s^2 + 5s + 2}\begin{pmatrix} s + 3 \\ 2 \end{pmatrix}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi DC gain ($s = 0$): $G_1(0) = 3/2 = 1{,}5\text{ A/V}$ dan $G_2(0) = 2/2 = 1{,}0\text{ A/V}$. Untuk $v_s = 12\text{ V}$, diperoleh $i_{1,\infty} = 1{,}5 \times 12 = 18\text{ A}$ dan $i_{2,\infty} = 1{,}0 \times 12 = 12\text{ A}$ (identik dengan uji fisika Bab 18A!). Akar $\Delta(s)$: $s = \frac{-5 \pm \sqrt{17}}{2} \approx -0{,}438$ dan $-4{,}562$ (keduanya real negatif $\implies$ stabil dan monoton!). Latihan: cek $\operatorname{tr}(A)$ dan $\det(A)$ dengan aturan Bab 16B.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan induktansi mutual (kopling magnetik transformator) antara $L_1$ dan $L_2$.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 3C, Bab 8A, dan Bab 16B pada rangkaian nyata.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung $-(-2)(-2)$ pada determinan sehingga menulis $+4$ alih-alih $-4$.</p>
  </details>

  <details>
  <summary><h3>C. Respon arus terhadap tegangan langkah $12 u_0(t)\text{ V}$</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan ekspresi tertutup $i_1(t)$ dan $i_2(t)$ saat saklar sumber $12\text{ V}$ ditutup pada $t = 0$ dan memverifikasi nilai awal serta kemiringan awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memulihkan kedua arus terhadap langkah tegangan menggunakan pecahan parsial dan memeriksa sifat kontinuitas $i_1(0) = i_2(0) = 0$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Perkalian $G(s) \cdot (12/s)$; dekomposisi pecahan parsial dengan $r_1 \approx 0{,}438$ dan $r_2 \approx 4{,}562$; evaluasi $i_1'(0^+) = 12\text{ A/s}$ dan $i_2'(0^+) = 0$ (arus loop 2 tertunda halus!).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $I_1(s)$ berderajat relatif $1$ terhadap $V_s$ dan $I_2(s)$ berderajat relatif $2$, sesaat setelah saklar ditutup $i_1$ langsung naik miring sedangkan $i_2$ mulai datar.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_2(s) = \frac{24}{s(s+r_1)(s+r_2)} = \frac{12}{s} - \frac{24}{r_1(r_2-r_1)(s+r_1)} + \frac{24}{r_2(r_2-r_1)(s+r_2)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh angka ($r_2 - r_1 = \sqrt{17} \approx 4{,}123$): $i_2(t) \approx 12 - 13{,}28 e^{-0{,}438t} + 1{,}28 e^{-4{,}562t}\text{ A}$. Cek di $t=0$: $12 - 13{,}28 + 1{,}28 = 0$! Cek $i_2'(0^+) = 13{,}28(0{,}438) - 1{,}28(4{,}562) = 5{,}82 - 5{,}84 \approx 0$ (pembulatan dua desimal!). Latihan: hitung ekspresi eksak $i_1(t)$ dengan cara serupa dan cek $i_1'(0^+) = 12\text{ A/s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memproses satu kejadian penutupan saklar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 4A dan Bab 10A pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa $i_2'(0^+)$ harus sama dengan nol (sebab $i_2' = 2i_1 - 3i_2 = 0$ di $t = 0$).</p>
  </details>

  <details>
  <summary><h3>D. Respon terhadap tegangan pulsa dan impuls</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan superposisi tunda waktu untuk pulsa $v_s(t) = 12[u_0(t) - u_2(t)]$ dan menguji lonjakan akibat impuls tegangan $v_s(t) = 4\delta(t-1)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis respon pulsa dari hasil Bab 18C dan memverifikasi bahwa impuls tegangan hanya melompatkan arus $i_1$ sebesar $4\text{ A}$ sementara $i_2$ tetap kontinu [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Pulsa $[0, 2)$: $\mathbf{i}(t) = \mathbf{i}_u(t) - u_2(t)\mathbf{i}_u(t-2)$; impuls $4\delta(t-1)$: $I_1(s) = \frac{4(s+3)e^{-s}}{(s+r_1)(s+r_2)}$, $I_2(s) = \frac{8 e^{-s}}{(s+r_1)(s+r_2)}$; cek $\Delta i_1(1) = 4, \Delta i_2(1) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Induktor $L_1$ memikul langsung lonjakan tegangan impuls sehingga $i_1$ melompat sebesar $V_I/L_1 = 4\text{ A}$; karena $i_1$ hanya melompat berhingga, $i_2$ tetap kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $v_s = 4\delta(t-1)$: $\lim_{s\to\infty} s\frac{4(s+3)}{\Delta(s)} = 4 = \Delta i_1(1)$ dan $\lim_{s\to\infty} s\frac{8}{\Delta(s)} = 0 = \Delta i_2(1)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh evaluasi waktu menetap saat pulsa berakhir: karena $r_1 \approx 0{,}438$, $\tau_1 \approx 2{,}28\text{ s}$ dan waktu menetap $2\%$ sekitar $4\tau_1 \approx 9{,}1\text{ s}$. Jadi pada $t = 2\text{ s}$ pulsa baru mencapai kurang dari separuh arus tunaknya sebelum mulai meluruh kembali ke nol. Latihan: hitung $i_2(2)$ secara numerik dari hasil Bab 18C.</p>
  <h4>Batas Cakupan</h4><p>Model ideal; tidak memasukkan proteksi dioda flyback atau resistansi dalam sumber.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6C-6D ke satu rangkaian terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus di loop kedua $i_2$ ikut melompat instan pada $t = 1$ akibat impuls di loop pertama.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi kekekalan daya dan audit empat poin</h3></summary>

  <p><strong>Catatan:</strong> Mengaudit solusi rangkaian dengan memeriksa bahwa daya masukan $v_s(t) i_1(t)$ sama dengan jumlah laju energi magnetik $\frac{d}{dt}(\frac{1}{2}L_1 i_1^2 + \frac{1}{2}L_2 i_2^2)$ ditambah daya terbuang di resistor $R_2(i_1-i_2)^2 + R_3 i_2^2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi solusi akhir menggunakan neraca daya sesaat pada keadaan tunak DC maupun transien [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Cek daya tunak DC ($12 \times 18 = 216\text{ W}$); daya di $R_2$: $2(18-12)^2 = 72\text{ W}$; daya di $R_3$: $1(12)^2 = 144\text{ W}$; jumlah $72 + 144 = 216\text{ W}$ (eksak!).</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca daya listrik menyatakan $P_{\text{sumber}}(t) = P_R(t) + \frac{dW_L}{dt}$ untuk semua $t \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_s i_1 = R_2(i_1 - i_2)^2 + R_3 i_2^2 + L_1 i_1 i_1' + L_2 i_2 i_2'$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit: pada $t = 0^+$, $i_1 = i_2 = 0$, semua suku bernilai $0$. Saat tunak ($t \to \infty$), $i_1'=i_2'=0$, daya masuk $= 12(18) = 216\text{ W}$, daya disipasi $= 72 + 144 = 216\text{ W}$. Energi magnetik akhir tersimpan: $W_L = \frac{1}{2}(1)(18^2) + \frac{1}{2}(1)(12^2) = 162 + 72 = 234\text{ J}$. Latihan: verifikasi identitas neraca daya pada $t = 2\text{ s}$ setelah memasukkan angka $i_1(2), i_2(2)$.</p>
  <h4>Batas Cakupan</h4><p>Audit energi ini mengonfirmasi kebenaran aljabar maupun konsistensi pemodelan fisika.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh perhitungan studi kasus Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan daya terbuang pada resistor cabang bersama $R_2(i_1-i_2)^2$ saat memeriksa neraca daya.</p>
  </details>

  <details>
  <summary><h3>F. Penutup Rumpun 04 dan jembatan ke Rumpun 05</h3></summary>

  <p><strong>Catatan:</strong> Menutup keseluruhan Rumpun 04 (Transformasi Laplace, Buku 13-16) dengan peta penguasaan terpadu dan panduan melangkah ke Rumpun 05 (Sistem Persamaan Diferensial Linier).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum benang merah kurikulum dari Buku 13 hingga Buku 16 dan memilih langkah belajar lanjutan yang tepat [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Kilas balik 4 buku Rumpun 04: Buku 13 (definisi, sifat, invers pecahan parsial), Buku 14 (langkah Heaviside, impuls Dirac, MNA diskontinu), Buku 15 (fungsi transfer, respon impuls, konvolusi), Buku 16 (sistem linier, Cramer, matriks transfer, $e^{At}$); transisi ke Rumpun 05 (nilai eigen, potret fasa, analisis kualitatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta Rumpun 04 tuntas: setiap masalah linier berkoefisien konstan (tunggal maupun sistem, kontinu maupun diskontinu) kini dapat diselesaikan secara sistematis lewat transformasi Laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus belajar: $\text{Rumpun 04 (Buku 13-16)} \longrightarrow \text{Rumpun 05 (Sistem Linier: Ruang Fasa \& Eigen, Buku 17-21)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan lanjut: (a) bila ingin menyelesaikan sistem dua loop RLC dengan gaya pulsa, gunakan keterampilan Buku 16; (b) bila ingin menggambar bidang fasa dan mengklasifikasikan simpul/spiral/pelana tanpa menghitung gaya luar, lanjutkan ke Rumpun 05 (Buku 17); (c) bila persamaan bersifat nonlinier seperti pendulum penuh atau predator-mangsa, lanjutkan ke Rumpun 06. Latihan: evaluasi diri empat proyek kecil dari Buku 13 sampai Buku 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuka materi baru di luar ringkasan peta kurikulum.</p>
  <h4>Keterkaitan</h4><p>Menutup tuntas Rumpun 04 (04. Transformasi Laplace) pada cabang 09. Persamaan Diferensial.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemahaman transformasi Laplace sudah menggantikan kebutuhan mempelajari ruang fasa dan teori stabilitas nonlinier pada rumpun berikutnya.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). John Wiley &amp; Sons. Chapter 6 (Laplace Transform) and Chapter 7 (Systems of First-Order Linear Equations, cross-reference). ePub ISBN 978-1-119-37792-4; BRV ISBN 978-1-119-25600-7.</li>
  <li><strong>[S2]</strong> Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning. Chapter 7 (Section 7.6: Systems of Linear Differential Equations). ISBN 978-1-305-96572-0.</li>
  <li><strong>[S3]</strong> Kreyszig, E., Kreyszig, H., &amp; Norminton, E. J. (2011). <em>Advanced Engineering Mathematics</em> (10th ed.). John Wiley &amp; Sons. Chapter 6 (Section 6.7: Systems of ODEs). ISBN 978-0-470-45836-5.</li>
  <li><strong>[S4]</strong> Spiegel, M. R. (1965). <em>Schaum's Outline of Laplace Transforms</em>. McGraw-Hill. ISBN 0-070-60231-X.</li>
</ul>
