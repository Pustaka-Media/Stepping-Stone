<h1>Fungsi Transfer, Respon Impuls, dan Konvolusi</h1>

<p><strong>Identitas Buku:</strong> Bidang 01 Matematika | Cabang 09. Persamaan Diferensial | Rumpun 04. Transformasi Laplace | Buku 15 | Total: 18 Bab, 91 Subbab.</p>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Blueprint ini merancang pembahasan lengkap fungsi transfer $H(s) = Y(s)/X(s)$ untuk sistem linier invarian waktu (LTI) pada syarat awal nol, penyederhanaan diagram blok dasar, penyusunan $H(s)$ dari ODE/sistem mekanik/rangkaian listrik/elemen tunda, respon impuls $h(t)$, respon langkah $y_u(t)$, respon tanjakan, teorema konvolusi kausal beserta pembuktiannya, evaluasi konvolusi langsung dan lewat transformasi, persamaan integral Volterra dan integro-diferensial, respon terhadap masukan sembarang (integral Duhamel), penafsiran peta kutub-nol dan kestabilan BIBO, sistem orde dua kanonik ($t_r, t_p, M_p, t_s$), serta kajian kasus respon aktuator. Transformasi dasar dan invers pecahan parsial murni menjadi milik Buku 13; fungsi langkah dan impuls pada MNA menjadi milik Buku 14; sedangkan penyelesaian sistem linier multi-peubah menjadi milik Buku 16.</p>

<details>
<summary><h2>Bab 1: Gagasan fungsi transfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi transfer $H(s) = Y(s)/X(s)$ sebagai representasi ringkas sistem linier invarian waktu (LTI) dalam keadaan awal nol, lengkap dengan syarat berlakunya, diagram blok dasar, dan interpretasi fisik penguatan frekuensi kompleks.</p>

  <details>
  <summary><h3>A. Nisbah keluaran terhadap masukan di ranah transformasi</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan fungsi transfer $H(s)$ sebagai perbandingan transformasi Laplace keluaran dan masukan pada kondisi awal nol.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi $H(s) = Y(s)/X(s)$, membedakan sinyal masukan, keluaran, dan karakter sistem, serta menjelaskan alasan pemilihan keadaan awal nol [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pengertian sistem LTI; definisi $H(s) = \mathcal{L}\{y(t)\}/\mathcal{L}\{x(t)\}$ saat semua syarat awal nol; keterbebasan $H(s)$ dari bentuk masukan $x(t)$; interpretasi kotak hitam (black-box) sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem linier koefisien konstan dengan masukan $x(t)$, keluaran $y(t)$, dan syarat awal nol, fungsi transfer adalah $H(s) = Y(s)/X(s)$ di mana $X(s) = \mathcal{L}\{x(t)\}$ dan $Y(s) = \mathcal{L}\{y(t)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = \left.\frac{Y(s)}{X(s)}\right|_{\text{syarat awal}=0}$ [S2]. Hubungan keluaran-masukan menjadi perkalian aljabar sederhana: $Y(s) = H(s) X(s)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem orde satu $y' + 3y = 6x(t)$ dengan $y(0) = 0$, transformasi menghasilkan $(s+3)Y(s) = 6X(s)$, sehingga $H(s) = \frac{6}{s+3}$. Jika masukan diubah dari $x(t) = 1$ ke $x(t) = \sin(t)$, fungsi transfer $H(s)$ tetap sama. Latihan: tentukan $H(s)$ dari $2y' + 5y = 10x(t)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada sistem linier berkoefisien konstan dengan syarat awal nol; tidak membahas sistem nonlinier atau variasi waktu.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemisahan respon keadaan-nol dari Buku 14 Bab 6B; menjadi pondasi seluruh Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendefinisikan $H(s) = Y(s)/X(s)$ tanpa mengnolkan syarat awal $y(0), y'(0)$, sehingga $H(s)$ tercemar oleh bentuk masukan.</p>
  </details>

  <details>
  <summary><h3>B. Syarat keberlakuan keadaan awal nol dan linearitas</h3></summary>

  <p><strong>Catatan:</strong> Menguji secara kritis kapan fungsi transfer sah digunakan dan bagaimana respon masukan-nol ditangani secara terpisah.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi dua syarat wajib fungsi transfer (linearitas-invarian waktu dan keadaan awal nol) serta memisahkan respon total $Y(s) = Y_{zi}(s) + H(s)X(s)$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Sifat homogenitas dan aditivitas; sifat invarian waktu; peran suku syarat awal $Q(s)$ dari Buku 14; contoh sistem yang melanggar syarat LTI (mis. $t y' + y = x$ atau $y' + y^2 = x$).</p>
  <h4>Definisi &amp; notasi</h4><p>Respon masukan-nol adalah $Y_{zi}(s) = Q(s)/P(s)$ dan respon keadaan-nol adalah $Y_{zs}(s) = H(s)X(s)$. Fungsi transfer hanya mengodekan bagian $Y_{zs}(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Y(s) = \frac{Q(s)}{P(s)} + H(s) X(s)$ [S1]. Untuk sistem non-LTI, perbandingan $Y(s)/X(s)$ bergantung pada $X(s)$ sehingga bukan fungsi transfer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $y' + 2y = 4x(t)$ dengan $y(0) = 3$ dan $x(t) = u_0(t)$: $Y(s) = \frac{3}{s+2} + \frac{4}{s(s+2)}$. Salah bila menulis $H(s) = s Y(s) = \frac{3s+4}{s+2}$; yang benar $H(s) = \frac{4}{s+2}$ (tanpa suku $y(0)=3$). Latihan: periksa apakah $y' + e^{-t} y = x(t)$ dan $y'' + 4y = x'(t) + 2x(t)$ memiliki fungsi transfer.</p>
  <h4>Batas Cakupan</h4><p>Analisis sistem koefisien variabel atau sistem nonlinier berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan dekomposisi $y_{zi}$ dan $y_{zs}$ Buku 14; mencegah salah pakai $H(s)$ saat soal memiliki syarat awal tak nol.</p>
  <h4>Kesalahan umum</h4><p>Menyerap suku syarat awal $y(0)$ ke dalam definisi fungsi transfer $H(s)$ sehingga $H(s)$ tidak lagi dapat digunakan untuk masukan lain.</p>
  </details>

  <details>
  <summary><h3>C. Representasi diagram blok dasar (seri, paralel, umpan balik)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan fungsi transfer sebagai blok visual $X(s) \to [H(s)] \to Y(s)$ serta menurunkan rumus penyederhanaan hubungan seri, paralel, dan umpan balik negatif.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fungsi transfer ekuivalen dari koneksi dua blok secara seri, paralel, dan umpan balik sederhana [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Blok pengali; titik penjumlahan (summing junction); seri $H_1 H_2$; paralel $H_1 + H_2$; umpan balik negatif $H_{\text{cl}} = \frac{G}{1 + GH}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koneksi kaskade (seri) mengalikan fungsi transfer; koneksi paralel menjumlahkannya; loop umpan balik negatif membagi lintasan maju $G(s)$ oleh $1 + G(s)H(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seri: $H_{\text{eq}} = H_1 H_2$; paralel: $H_{\text{eq}} = H_1 + H_2$; umpan balik negatif: $H_{\text{cl}}(s) = \frac{G(s)}{1 + G(s)H(s)}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $G(s) = \frac{4}{s+2}$ dan sensor umpan balik $H(s) = 1$. Loop tertutup: $H_{\text{cl}}(s) = \frac{4/(s+2)}{1 + 4/(s+2)} = \frac{4}{s+6}$. Perhatikan kutub bergeser dari $-2$ ke $-6$ (sistem menjadi tiga kali lebih cepat). Latihan: hitung $H_{\text{eq}}$ dari seri $H_1 = \frac{2}{s+1}$ dan $H_2 = \frac{s+1}{s+5}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup reduksi diagram blok dasar satu loop; teori perancangan kontrol PID lanjutan berada di luar cakupan buku matematika ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kegunaan praktis $H(s)$ saat menyusun subsistem bertingkat.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda positif di penyebut $1 + G H$ untuk umpan balik negatif atau mengalikan $H_1 H_2$ pada sambungan paralel.</p>
  </details>

  <details>
  <summary><h3>D. Penguatan DC dan sifat fungsional $H(s)$</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan nilai $H(0)$ sebagai penguatan tunak (DC gain) dan meninjau derajat pembilang serta penyebut sebagai indikator sifat kausal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan DC $K = H(0)$, memeriksa apakah $H(s)$ rasional sejati (proper), dan mengaitkan derajat relatif dengan sifat penyaringan [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Definisi penguatan DC $K = H(0)$ untuk sistem stabil; fungsi transfer proper ($\deg N \le \deg D$) vs. strictly proper ($\deg N < \deg D$); derajat relatif $r = \deg D - \deg N$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $H(s) = N(s)/D(s)$ dengan seluruh kutub di separuh bidang kiri ($\operatorname{Re}(p) < 0$), nilai $H(0)$ menyatakan rasio keluaran tunak terhadap masukan konstan satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurut Teorema Nilai Akhir: $\lim_{t\to\infty} y_{\text{step}}(t) = \lim_{s\to 0^+} s \cdot H(s)\frac{1}{s} = H(0)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $H(s) = \frac{12}{s^2 + 4s + 6}$ (akar kompleks berbagian real $-2 < 0$), penguatan DC adalah $H(0) = 12/6 = 2$. Derajat relatif $r = 2 - 0 = 2$ (strictly proper). Artinya bila diberi masukan langkah $5\text{ V}$, keluaran tunak menuju $2 \times 5 = 10\text{ V}$. Latihan: hitung $H(0)$ dan derajat relatif dari $H(s) = \frac{3s + 6}{s^2 + 2s + 3}$.</p>
  <h4>Batas Cakupan</h4><p>Penguatan DC $H(0)$ tidak boleh digunakan untuk menaksir nilai tunak bila terdapat kutub di sumbu imajiner atau separuh bidang kanan.</p>
  <h4>Keterkaitan</h4><p>Memakai Teorema Nilai Akhir dari Buku 13; menjadi alat cek cepat pada seluruh soal fungsi transfer Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $H(0)$ pada integrator murni $H(s) = 1/s$ atau sistem tak stabil $H(s) = 1/(s-1)$ dan menafsirkannya sebagai nilai tunak berhingga.</p>
  </details>

  <details>
  <summary><h3>E. Satuan dan dimensi fisik fungsi transfer</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis satuan $H(s)$ berdasarkan satuan masukan $x(t)$, satuan keluaran $y(t)$, dan satuan frekuensi $s$ ($\text{s}^{-1}$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan satuan fungsi transfer untuk sistem mekanik, listrik, dan termal sehingga mencegah kesalahan skala dalam pemodelan [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Satuan $s$ adalah $\text{s}^{-1}$; satuan $X(s)$ adalah $[x]\cdot\text{s}$; pembatalan faktor detik memberi $[H(s)] = [y]/[x]$; perbandingan dengan satuan respon impuls $[h(t)] = [y]/([x]\cdot\text{s})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $[Q]$ menyatakan satuan SI dari besaran $Q$. Karena $X(s) = \int x(t) e^{-st}\,dt$, maka $[X(s)] = [x]\cdot\text{s}$ dan $[Y(s)] = [y]\cdot\text{s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$[H(s)] = \frac{[Y(s)]}{[X(s)]} = \frac{[y]\cdot\text{s}}{[x]\cdot\text{s}} = \frac{[y]}{[x]}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem massa-pegas $m x'' + c x' + k x = F(t)$, masukan adalah gaya ($\text{N}$) dan keluaran adalah posisi ($\text{m}$), sehingga $[H(s)] = \text{m/N}$. Cek: $H(s) = \frac{1}{ms^2+cs+k}$ dan $[k] = \text{N/m}$, sehingga $[1/k] = \text{m/N}$ (konsisten!). Latihan: tentukan satuan $H(s)$ pada rangkaian RC dengan masukan tegangan ($\text{V}$) dan keluaran arus ($\text{A}$).</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dimensi tidak memverifikasi tanda aljabar atau koefisien tak berdimensi, melainkan menangkap kesalahan orde atau satuan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dengan kesadaran fisis yang krusial sebelum masuk ke prosedur penyusunan $H(s)$ dari persamaan diferensial di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satuan $H(s)$ selalu tak berdimensi padahal biasanya berupa rasio satuan keluaran terhadap masukan (misalnya $\text{m/N}$ atau $\text{A/V}$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Menyusun fungsi transfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus umum fungsi transfer dari ODE linier berkoefisien konstan berderajat $n$, termasuk kasus turunan pada sisi masukan, sistem fisik mekanik-listrik, dan ekspresi tunda waktu murni $e^{-Ts}$.</p>

  <details>
  <summary><h3>A. Dari ODE koefisien konstan ke fungsi transfer rasional</h3></summary>

  <p><strong>Catatan:</strong> Mengubah persamaan $a_n y^{(n)} + \dots + a_0 y = b_m x^{(m)} + \dots + b_0 x$ menjadi bentuk polinomial rasional $H(s) = B(s)/A(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung membaca koefisien pembilang dan penyebut fungsi transfer dari persamaan diferensial dengan syarat awal nol [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Transformasi kedua ruas dengan semua syarat awal nol; penggantian simbol turunan ke-$k$ menjadi faktor $s^k$; pembentukan $H(s) = B(s)/A(s)$; kondisi fisik $m \le n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial penyebut $A(s) = a_n s^n + \dots + a_1 s + a_0$ disebut polinomial karakteristik sistem; pembilang $B(s) = b_m s^m + \dots + b_1 s + b_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = \frac{Y(s)}{X(s)} = \frac{b_m s^m + \dots + b_1 s + b_0}{a_n s^n + \dots + a_1 s + a_0}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $3y''' + 2y'' + 5y' + y = 4x'' - x' + 7x$, langsung diperoleh $H(s) = \frac{4s^2 - s + 7}{3s^3 + 2s^2 + 5s + 1}$. Cek: jika $a_3 = 3, b_2 = 4$, derajat penyebut $3$ dan pembilang $2$ (strictly proper). Latihan: tuliskan $H(s)$ untuk $y'' + 4y' + 13y = 2x' + 5x$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ODE tunggal masukan-tunggal keluaran-tunggal (SISO); sistem banyak masukan-keluaran (MIMO) matriks berada di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Memakai aturan transformasi turunan dari Buku 13 dan definisi Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Menukar pembilang dan penyebut menjadi $A(s)/B(s)$ atau lupa bahwa konstanta $b_0$ tidak dikali faktor $s$.</p>
  </details>

  <details>
  <summary><h3>B. Menangani turunan masukan dan pembentukan nol (zero)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji munculnya akar pembilang $B(s) = 0$ (zero) saat ruas kanan ODE memuat turunan $x'(t)$ atau $x''(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peran akar pembilang (zero) dan akar penyebut (pole) dalam membentuk $H(s)$ serta memverifikasi pembatalan faktor kutub-nol [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Definisi pole ($A(s) = 0$) dan zero ($B(s) = 0$); contoh sistem dengan pembatalan faktor bersama $(s+a)$; pengaruh zero pada derajat relatif dan adanya lonjakan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar-akar $B(s) = 0$ disebut nol (zeros) dan akar-akar $A(s) = 0$ disebut kutub (poles) dari $H(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam bentuk terfaktor: $H(s) = K_g \frac{(s - z_1)(s - z_2)\cdots(s - z_m)}{(s - p_1)(s - p_2)\cdots(s - p_n)}$, dengan $K_g = b_m/a_n$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + 3y' + 2y = 2x' + 6x \implies H(s) = \frac{2(s+3)}{(s+1)(s+2)}$. Zero di $s = -3$, poles di $s = -1, -2$, penguatan frekuensi tinggi $K_g = 2$, penguatan DC $H(0) = 6/2 = 3$. Latihan: tentukan pole, zero, $K_g$, dan $H(0)$ untuk $y'' + 5y' + 6y = 3x' + 9x$.</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam mengenai efek zero di separuh bidang kanan (non-minimum phase) hanya disinggung sebagai catatan batas; fokus pada aljabar pole-zero dasar.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis peta kutub-nol pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penguatan DC $H(0)$ dengan konstanta faktor utama $K_g = b_m/a_n$.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi transfer sistem mekanik pegas-massa-peredam</h3></summary>

  <p><strong>Catatan:</strong> Menyusun $H(s)$ dari persamaan gerak Newton dengan dua pilihan keluaran berbeda (posisi $x$ vs. kecepatan $v$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan fungsi transfer posisi $X(s)/F(s)$ dan kecepatan $V(s)/F(s)$ serta membandingkan sifat redamannya [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Hukum Newton $m x'' + c x' + k x = F(t)$; fungsi transfer posisi $H_x(s) = 1/(ms^2+cs+k)$; fungsi transfer kecepatan $H_v(s) = s H_x(s) = s/(ms^2+cs+k)$; kasus pegas-peredam seri/paralel sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam pemodelan mekanik translasi, gaya $F(t)$ ($\text{N}$) adalah masukan; keluaran dapat berupa posisi $x(t)$ ($\text{m}$) atau kecepatan $v(t) = x'(t)$ ($\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$H_x(s) = \frac{1}{ms^2 + cs + k}$ dan $H_v(s) = \frac{s}{ms^2 + cs + k}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $m = 2\text{ kg}, c = 4\text{ N}\cdot\text{s/m}, k = 10\text{ N/m}$, maka $H_x(s) = \frac{1}{2s^2+4s+10} = \frac{0{,}5}{s^2+2s+5}$ ($H_x(0)=0{,}1\text{ m/N}$) dan $H_v(s) = \frac{0{,}5s}{s^2+2s+5}$ ($H_v(0)=0$, karena gaya konstan akhirnya menghasilkan posisi diam!). Latihan: turunkan fungsi transfer dari massa $m$ dan peredam $c$ tanpa pegas.</p>
  <h4>Batas Cakupan</h4><p>Model satu massa (SISO); sistem dua massa atau roda gigi tergandeng menjadi bagian Rumpun 05/Buku 16.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung pemodelan mekanik Buku 14 Bab 16A ke bahasa fungsi transfer.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa memilih kecepatan $v$ sebagai keluaran menambahkan satu zero di $s = 0$ pada $H(s)$.</p>
  </details>

  <details>
  <summary><h3>D. Fungsi transfer rangkaian listrik (impedansi $s$)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan impedansi domain $s$ ($Z_R = R$, $Z_L = sL$, $Z_C = 1/(sC)$) untuk menyusun fungsi transfer RC, RL, dan RLC seri tanpa menulis ulang ODE.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pembagi tegangan di domain $s$ untuk menemukan $V_{\text{out}}(s)/V_{\text{in}}(s)$ secara cepat dan akurat [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Impedansi elemen pasif: resistor $R$, induktor $sL$, kapasitor $1/(sC)$; aturan pembagi tegangan $H(s) = Z_{\text{out}}(s)/Z_{\text{total}}(s)$; contoh RC low-pass, RC high-pass, dan RLC bandpass.</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi kompleks Laplace $Z(s) = V(s)/I(s)$ pada energi awal nol memiliki satuan Ohm ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rangkaian seri RC dengan keluaran di kapasitor: $H(s) = \frac{1/(sC)}{R + 1/(sC)} = \frac{1}{RCs + 1}$. Dengan keluaran di resistor: $H(s) = \frac{RCs}{RCs + 1}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangkaian RLC seri dengan $R = 2\,\Omega, L = 1\text{ H}, C = 0{,}2\text{ F}$ ($1/C = 5$). Pembagi tegangan di kapasitor: $H_C(s) = \frac{5/s}{s + 2 + 5/s} = \frac{5}{s^2+2s+5}$. Di resistor: $H_R(s) = \frac{2s}{s^2+2s+5}$. Cek jumlah: $H_R + H_C + H_L = 1$ (hukum tegangan Kirchhoff!). Latihan: turunkan $H(s) = V_L(s)/V_{\text{in}}(s)$ untuk rangkaian yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rangkaian pasif linier satu loop; rangkaian multi-loop dengan analisis mesh menjadi milik Buku 16 dan Rumpun 09.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan efisiensi luar biasa metode domain $s$ dibanding menurunkan ODE ulang seperti pada Buku 14 Bab 18A.</p>
  <h4>Kesalahan umum</h4><p>Menulis impedansi kapasitor sebagai $sC$ alih-alih $1/(sC)$ sehingga menukar fungsi low-pass dan high-pass.</p>
  </details>

  <details>
  <summary><h3>E. Fungsi transfer dengan tunda waktu murni $e^{-Ts}$</h3></summary>

  <p><strong>Catatan:</strong> Menyertakan elemen tunda transportasi (seperti cairan mengalir dalam pipa atau sinyal komunikasi tertunda) ke dalam $H(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menggunakan fungsi transfer tak rasional $H(s) = e^{-Ts} H_0(s)$ untuk menentukan keluaran bertunda [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Definisi elemen tunda $y(t) = x(t - T) u_T(t)$; fungsi transfer $e^{-Ts}$; penggabungan seri dengan subsistem rasional $H_0(s)$; konsekuensi bahwa $e^{-Ts}$ menggeser keluaran tanpa mengubah bentuk transiennya.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda waktu murni (dead time) $T > 0$ bersatuan detik dan memiliki fungsi transfer $H_d(s) = e^{-Ts}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = e^{-Ts} H_0(s) \implies y(t) = u_T(t) y_0(t - T)$ di mana $y_0(t) = \mathcal{L}^{-1}\{H_0(s) X(s)\}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa tunda $T = 3\text{ s}$ dihubungkan seri dengan tangki $H_0(s) = \frac{1}{5s+1}$, sehingga $H(s) = \frac{e^{-3s}}{5s+1}$. Jika diberi masukan langkah $10\text{ g/L}$ pada $t = 0$, keluaran adalah $y(t) = 10 u_3(t)(1 - e^{-(t-3)/5})$. Latihan: tentukan $H(s)$ dan respon langkah dari sistem $H_0(s) = \frac{4}{s+2}$ yang diikuti tunda $T = 1{,}5\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tunda kalang terbuka (open-loop); analisis kestabilan loop tertutup dengan $e^{-Ts}$ (yang memiliki tak hingga banyak kutub) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memakai teorema pergeseran kedua Buku 14 Bab 2B dalam bahasa diagram blok.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tunda waktu $e^{-Ts}$ dapat langsung diperlakukan seperti kutub rasional tunggal saat mencari pecahan parsial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Respon impuls</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan respon impuls $h(t) = \mathcal{L}^{-1}\{H(s)\}$ sebagai sidik jari lengkap sistem LTI dalam ranah waktu, lengkap dengan contoh orde satu, orde dua, serta fungsi transfer tak sejati (improper/proper).</p>

  <details>
  <summary><h3>A. Respon impuls sebagai invers fungsi transfer</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa saat masukan berupa impuls Dirac $x(t) = \delta(t)$, keluaran keadaan-nol tepat sama dengan $h(t) = \mathcal{L}^{-1}\{H(s)\}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $h(t)$ langsung dari $H(s)$ dan menjelaskan mengapa $h(t)$ sepenuhnya mencirikan dinamika sistem LTI [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi $X(s) = \mathcal{L}\{\delta(t)\} = 1$ ke $Y(s) = H(s)X(s)$; identitas $h(t) = \mathcal{L}^{-1}\{H(s)\}$; sifat kausalitas ($h(t) = 0$ untuk $t < 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Respon impuls (impulse response) $h(t)$ adalah keluaran sistem keadaan-nol terhadap masukan impuls satuan $\delta(t)$ pada $t = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X(s) = 1 \implies Y(s) = H(s) \implies h(t) = \mathcal{L}^{-1}\{H(s)\}$ untuk $t > 0$ (atau dengan pengali $u_0(t)$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $H(s) = \frac{6}{s+3}$, langsung diperoleh $h(t) = 6 e^{-3t}$ ($t \ge 0$). Untuk $H(s) = \frac{1}{s^2+4}$, diperoleh $h(t) = \frac{1}{2}\sin(2t)$ ($t \ge 0$). Latihan: cari $h(t)$ dari $H(s) = \frac{4}{s+2}$ dan $H(s) = \frac{s}{s^2+9}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sistem kausal pada $t \ge 0$; analisis sistem non-kausal tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi $\mathcal{L}\{\delta(t)\} = 1$ (Buku 14 Bab 5A) dengan fungsi transfer Bab 1A; menjadi bahan utama teorema konvolusi di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menulis $h(t) = \mathcal{L}^{-1}\{H(s)/s\}$ (yang sebenarnya adalah respon langkah, bukan respon impuls!).</p>
  </details>

  <details>
  <summary><h3>B. Respon impuls sistem orde satu dan interpretasi konstanta waktu</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji bentuk $h(t) = (K/\tau) e^{-t/\tau}$ dan memeriksa bahwa luas total di bawah $h(t)$ sama dengan penguatan DC $K$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $h(t)$ sistem orde satu, memeriksa nilai awal $h(0^+) = K/\tau$, dan memverifikasi integral $\int_0^\infty h(t)\,dt = K$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Bentuk standar $H(s) = \frac{K}{\tau s + 1}$; invers $h(t) = \frac{K}{\tau} e^{-t/\tau}$; luas total $\int_0^\infty h(t)\,dt = K = H(0)$; interpretasi fisik peluruhan energi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem orde satu stabil dengan penguatan $K$ dan konstanta waktu $\tau > 0$, respon impuls meluruh monoton dari $h(0^+)=K/\tau$ ke $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$h(t) = \frac{K}{\tau} e^{-t/\tau}$ ($t \ge 0$), dengan $\int_0^\infty h(t)\,dt = \frac{K}{\tau} \cdot \tau = K$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RC seri dengan $R = 10\,\Omega, C = 0{,}05\text{ F}$ ($\tau = 0{,}5\text{ s}, K = 1$). $H(s) = \frac{2}{s+2} \implies h(t) = 2 e^{-2t}\text{ s}^{-1}$. Nilai awal $h(0^+) = 2\text{ s}^{-1}$, dan $\int_0^\infty 2 e^{-2t}\,dt = 1 = H(0)$. Latihan: cari $h(t)$, $h(0^+)$, dan luas totalnya untuk $H(s) = \frac{15}{3s + 5}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem orde satu tanpa zero; bila ada zero ($\deg N = 1$), lihat Bab 3D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3A dengan verifikasi fisis dan menjadi jembatan menuju respon langkah Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $K$ dengan $\tau$ saat mengubah $\frac{K}{\tau s + 1}$ ke bentuk $\frac{K/\tau}{s + 1/\tau}$.</p>
  </details>

  <details>
  <summary><h3>C. Respon impuls sistem orde dua pada ketiga kasus redaman</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $h(t)$ untuk $H(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ pada kasus teredam kurang, kritis, dan lebih.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan membandingkan ekspresi $h(t)$ ketiga rezim redaman serta mengecek sifat $h(0^+) = 0$ dan $h'(0^+) = \omega_n^2$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Rumus teredam kurang ($0 < \zeta < 1$); teredam kritis ($\zeta = 1$); teredam lebih ($\zeta > 1$); sifat bahwa pada sistem strictly proper orde dua selalu berlaku $h(0^+) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter $\zeta$ adalah rasio redaman tak berdimensi dan $\omega_n > 0$ adalah frekuensi alami tak teredam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teredam kurang: $h(t) = \frac{\omega_n^2}{\omega_d} e^{-\zeta\omega_n t} \sin(\omega_d t)$ dengan $\omega_d = \omega_n\sqrt{1-\zeta^2}$; kritis: $h(t) = \omega_n^2 t e^{-\omega_n t}$; lebih: $h(t) = \frac{\omega_n^2}{r_2 - r_1}(e^{-r_1 t} - e^{-r_2 t})$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $H(s) = \frac{5}{s^2+2s+5}$, $\alpha = 1, \omega_d = 2, \omega_n^2 = 5$. Respon impuls: $h(t) = \frac{5}{2} e^{-t}\sin(2t)$. Cek: $h(0^+) = 0$, $h'(0^+) = 5$. Luas total $\int_0^\infty h(t)\,dt = H(0) = 1$. Latihan: cari $h(t)$ untuk $H(s) = \frac{9}{(s+3)^2}$ dan $H(s) = \frac{6}{(s+2)(s+3)}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis rinci parameter grafik overshoot dan settling time dikerjakan terpisah pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Memakai rumus ketiga rezim redaman dari Buku 14 Bab 7 dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis pengali amplitudo $\omega_n^2$ sebagai $\omega_d$ sehingga integral $\int_0^\infty h(t)\,dt$ tidak lagi sama dengan $H(0) = 1$.</p>
  </details>

  <details>
  <summary><h3>D. Respon impuls fungsi transfer proper ($\deg N = \deg D$)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika derajat pembilang sama dengan penyebut, $h(t)$ memuat suku impuls langsung $K_0 \delta(t)$ akibat lintasan umpan maju (direct feedthrough).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan konstanta pembagian panjang $K_0$ dari $H(s)$ sehingga menghasilkan $h(t) = K_0\delta(t) + h_{\text{reg}}(t)$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Pembagian panjang $H(s) = K_0 + H_{\text{sp}}(s)$; contoh rangkaian RC high-pass $H(s) = \frac{RCs}{RCs+1}$; arti fisik mengapa impuls masukan langsung menembus resistor di $t = 0^+$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta $K_0 = \lim_{s\to\infty} H(s) = b_n/a_n$ disebut penguatan umpan maju langsung (direct feedthrough gain).</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = K_0 + H_{\text{sp}}(s) \implies h(t) = K_0\delta(t) + \mathcal{L}^{-1}\{H_{\text{sp}}(s)\}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RC high-pass $H(s) = \frac{s}{s+2} = 1 - \frac{2}{s+2}$. Respon impuls: $h(t) = \delta(t) - 2 e^{-2t}$. Cek luas total: $\int_{0^-}^\infty h(t)\,dt = 1 - 1 = 0 = H(0)$ (benar, karena tegangan DC diblokir kapasitor!). Latihan: cari $h(t)$ untuk $H(s) = \frac{3s + 1}{s + 4}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi transfer tak sejati ketat ($\deg N > \deg D$) karena tidak kausal/fisik tanpa diferensiator ideal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik invers konstanta Buku 14 Bab 5C pada fungsi transfer sistem nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku $\delta(t)$ saat menginvers $\frac{s}{s+2}$ sehingga luas total menjadi $-1$ alih-alih $0$.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi nilai awal $h(0^+)$ dan kestabilan BIBO lewat $h(t)$</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan perilaku $h(t)$ di $t \to 0^+$ dengan derajat relatif $r$ dan perilaku $h(t)$ di $t \to \infty$ dengan kestabilan masukan-terbatas keluaran-terbatas (BIBO).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu sistem stabil BIBO dari syarat integrabilitas mutlak $\int_0^\infty |h(t)|\,dt < \infty$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Uji nilai awal $h(0^+) = \lim_{s\to\infty} s H(s)$ (untuk $H$ strictly proper); syarat stabil BIBO: seluruh luas mutlak $h(t)$ berhingga; contoh tak stabil $h(t) = 1$ (integrator) dan $h(t) = \sin t$ (osilator murni).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem LTI stabil BIBO jika dan hanya jika $\int_0^\infty |h(t)|\,dt < \infty$ (mutlak terintegralkan pada $[0, \infty)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $H(s)$ strictly proper: $h(0^+) = \lim_{s\to\infty} s H(s)$. Untuk $r = 1$, $h(0^+) \ne 0$; untuk $r \ge 2$, $h(0^+) = 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (1) $h(t) = 2e^{-3t}$ memiliki $\int_0^\infty |h(t)|\,dt = 2/3 < \infty$ (stabil BIBO); (2) $h(t) = \sin(2t)$ memiliki integral mutlak tak hingga (tidak stabil BIBO). Latihan: uji stabilitas BIBO dari $h(t) = t e^{-t}$ dan $h(t) = u_0(t)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap hubungan integrabilitas mutlak dengan lokasi kutub $\operatorname{Re}(p_k) < 0$ dirinci pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan kriteria mutu dan stabilitas ranah waktu yang menjadi jembatan ke respon langkah (Bab 4) dan konvolusi (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat $\lim_{t\to\infty} h(t) = 0$ cukup untuk stabilitas BIBO padahal $h(t) = 1/(t+1)$ menuju nol tetapi tidak mutlak terintegralkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Respon langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan respon langkah satuan $s_y(t) = \mathcal{L}^{-1}\{H(s)/s\}$ (atau notasi $y_u(t)$ agar tidak tertukar dengan variabel frekuensi $s$), membahas penguatan tunak, dan membandingkan orde satu serta orde dua.</p>

  <details>
  <summary><h3>A. Definisi respon langkah satuan dan notasi anti-bentrok</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan keluaran keadaan-nol ketika masukan berupa fungsi langkah satuan $x(t) = u_0(t)$ sehingga $X(s) = 1/s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon langkah $y_u(t) = \mathcal{L}^{-1}\{H(s)/s\}$ dengan notasi yang jelas agar tidak tertukar dengan variabel Laplace $s$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi $X(s) = 1/s$; pemakaian notasi $y_u(t)$ atau $g(t)$ untuk respon langkah (menghindari tabrakan dengan variabel frekuensi $s$); pengali amplitudo $A$ untuk langkah $A u_0(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Respon langkah satuan (unit step response) dinotasikan $y_u(t) = \mathcal{L}^{-1}\{H(s)/s\}$ untuk $t \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X(s) = \frac{1}{s} \implies Y_u(s) = \frac{H(s)}{s} \implies y_u(t) = \mathcal{L}^{-1}\left\{\frac{H(s)}{s}\right\}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $H(s) = \frac{6}{s+3}$, maka $Y_u(s) = \frac{6}{s(s+3)} = \frac{2}{s} - \frac{2}{s+3} \implies y_u(t) = 2(1 - e^{-3t})$. Untuk masukan langkah $5 u_0(t)$, keluarannya langsung $5 y_u(t) = 10(1 - e^{-3t})$. Latihan: cari $y_u(t)$ dari $H(s) = \frac{4}{s+2}$ dan $H(s) = \frac{10}{s+5}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada langkah di $t = 0$; untuk langkah tunda $u_c(t)$ gunakan pergeseran waktu $y_u(t-c)u_c(t)$ dari Buku 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi respon impuls Bab 3 dengan masukan uji standar kedua yang paling umum di teknik dan fisika.</p>
  <h4>Kesalahan umum</h4><p>Menulis notasi $s(t)$ untuk respon langkah di saat yang sama menggunakan $s$ sebagai variabel kompleks Laplace sehingga memicu kerancuan.</p>
  </details>

  <details>
  <summary><h3>B. Respon langkah sistem orde satu dan penguatan tunak</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kurva pengisian eksponensial $y_u(t) = K(1 - e^{-t/\tau})$ dan ciri transien utamanya.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $y_u(t)$ dari $H(s) = K/(\tau s + 1)$ dan menghitung nilai di $t = \tau, 2\tau, 3\tau, 4\tau, 5\tau$ serta nilai awal $y_u(0^+)$ dan $y_u'(0^+)$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $\frac{K}{s(\tau s + 1)} = \frac{K}{s} - \frac{K}{s + 1/\tau}$; kemiringan awal $y_u'(0^+) = K/\tau$ (garis singgung memotong asimtot $K$ tepat di $t = \tau$); pemisahan komponen tunak dan transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen respon tunak (forced/steady-state) berasal dari kutub masukan $s = 0$; komponen transien berasal dari kutub sistem $s = -1/\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_u(t) = \underbrace{K}_{\text{tunak}} - \underbrace{K e^{-t/\tau}}_{\text{transien}}$ ($t \ge 0$) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RC dengan $K = 1, \tau = 0{,}5\text{ s}$: $y_u(t) = 1 - e^{-2t}$. Kemiringan awal $y_u'(0^+) = 2\text{ s}^{-1}$; garis singgung $y = 2t$ memotong $y = 1$ di $t = 0{,}5 = \tau$. Pada $t = 2\text{ s}$ ($4\tau$), $y_u(2) = 1 - e^{-4} \approx 0{,}9817$. Latihan: cari $y_u(t)$ dan $y_u'(0^+)$ untuk $H(s) = \frac{8}{2s+4}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas orde satu murni tanpa zero; pengaruh zero dibahas pada Bab 4D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstanta waktu Buku 14 Bab 17C langsung ke bentuk kanonik fungsi transfer.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran langkah orde satu dapat mengalami lonjakan melampaui $K$ (overshoot), padahal sistem orde satu tanpa zero selalu naik monoton.</p>
  </details>

  <details>
  <summary><h3>C. Respon langkah sistem orde dua dan bentuk kanonik</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan $y_u(t)$ untuk $H(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ pada kasus teredam kurang, kritis, dan lebih.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon langkah orde dua untuk ketiga rezim redaman dan mengenali ada tidaknya overshoot [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Pecahan parsial $\frac{\omega_n^2}{s(s^2+2\zeta\omega_n s+\omega_n^2)}$; rumus teredam kurang dengan bentuk sinus-fase atau cos-sin; rumus kritis dan lebih; ketiadaan overshoot untuk $\zeta \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $0 < \zeta < 1$, sudut redaman $\phi$ memenuhi $\cos\phi = \zeta$ dan $\sin\phi = \sqrt{1 - \zeta^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teredam kurang: $y_u(t) = 1 - e^{-\zeta\omega_n t}\left(\cos\omega_d t + \frac{\zeta}{\sqrt{1-\zeta^2}}\sin\omega_d t\right)$. Kritis: $y_u(t) = 1 - e^{-\omega_n t}(1 + \omega_n t)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{5}{s^2+2s+5}$ ($\zeta\omega_n = 1, \omega_d = 2$). $y_u(t) = 1 - e^{-t}(\cos 2t + \frac{1}{2}\sin 2t)$. Puncak pertama terjadi di $t = \pi/2 \approx 1{,}571\text{ s}$ dengan nilai $1 + e^{-\pi/2} \approx 1{,}208$ ($20{,}8\%$ overshoot). Latihan: hitung $y_u(t)$ untuk $H(s) = \frac{4}{(s+2)^2}$ dan pastikan tidak ada overshoot.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penurunan ekspresi; tabel metrik transien lengkap ($t_r, t_p, M_p, t_s$) dibahas sistematis pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengadaptasi solusi langkah Buku 14 Bab 7 ke parameter standar $(\omega_n, \zeta)$.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa untuk sistem teredam kurang, $y_u(0^+) = 0$ dan $y_u'(0^+) = 0$ sebagai uji cepat kebenaran koefisien.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh zero terhadap respon langkah</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana penambahan zero $H(s) = \frac{K(s/z + 1)}{\tau s + 1}$ mengubah nilai awal, kecepatan naik, atau memicu overshoot pada sistem orde satu maupun dua.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi lonjakan awal $y_u(0^+)$ dan memisahkan kontribusi turunan dari respon langkah dasar [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Linearitas $H(s) = H_0(s) + \frac{1}{z} s H_0(s)$; kemunculan lompatan awal $y_u(0^+) = K_0$ saat $\deg N = \deg D$; fenomena undershoot awal untuk zero di separuh bidang kanan ($z < 0$ pada notasi $s - |z|$).</p>
  <h4>Definisi &amp; notasi</h4><p>Zero di $s = -z$ ($z > 0$, kiri) mempercepat kenaikan dan menambah lonjakan; zero di $s = +z$ (kanan) menghasilkan respon awal berlawanan arah (undershoot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $H(s) = \frac{K(s + z)}{z(\tau s + 1)}$, maka $y_u(t) = y_{u,0}(t) + \frac{1}{z} h_0(t)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{2s + 6}{s + 3}$ trivial (=2); tinjau $H(s) = \frac{3s + 2}{s + 2} = 3 - \frac{4}{s+2}$. Respon langkah: $Y_u(s) = \frac{3}{s} - \frac{4}{s(s+2)} = \frac{1}{s} + \frac{2}{s+2} \implies y_u(t) = 1 + 2e^{-2t}$. Perhatikan $y_u(0^+) = 3$ (loncat!) lalu turun ke $H(0) = 1$. Latihan: cari $y_u(t)$ untuk $H(s) = \frac{2 - s}{(s+1)(s+2)}$ dan amati undershoot awalnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji mekanisme aljabar sederhana; perancangan kompensator lead-lag berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep zero Bab 2B dengan respon impuls Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap respon langkah sistem orde satu dengan zero di pembilang selalu dimulai dari $y_u(0^+) = 0$.</p>
  </details>

  <details>
  <summary><h3>E. Respon langkah pada sistem berintegrator murni ($1/s$)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus saat $H(s)$ memiliki kutub di $s = 0$, sehingga masukan langkah menghasilkan keluaran yang tumbuh linier (tanjakan) tanpa batas tunak.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon langkah sistem yang memuat faktor $1/s$ dan menjelaskan mengapa sistem tersebut tak stabil BIBO [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Contoh $H(s) = 1/s$ memberi $y_u(t) = t$; contoh $H(s) = \frac{1}{s(s+a)}$ memberi $y_u(t) = \frac{1}{a}(t - \frac{1}{a}(1 - e^{-at}))$; ketidakberlakuan Teorema Nilai Akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Kutub di $s = 0$ berarti sistem bertindak sebagai akumulator/integrator; masukan konstan berlanjut terus menghasilkan akumulasi tak terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $H(s) = \frac{K}{s(\tau s + 1)}$: $Y_u(s) = \frac{K}{s^2(\tau s + 1)} \implies y_u(t) = K\left[t - \tau(1 - e^{-t/\tau})\right]$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tangki tanpa saluran buang atau motor DC dengan sudut $\theta$ sebagai keluaran, $H(s) = \frac{2}{s(s+2)}$. Respon langkah: $Y_u(s) = \frac{2}{s^2(s+2)} = \frac{1}{s^2} - \frac{1}{2s} + \frac{1}{2(s+2)} \implies y_u(t) = t - \frac{1}{2} + \frac{1}{2}e^{-2t}$. Saat $t$ besar, keluaran tumbuh dengan kemiringan $1$ (tertinggal $\tau = 0{,}5\text{ s}$ dari $t$). Latihan: cari $y_u(t)$ untuk $H(s) = \frac{1}{s^2}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai identifikasi perilaku dasar; pembahasan kestabilan umum dituntaskan pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum merangkum hubungan turunan-integral antara $h(t)$ dan $y_u(t)$ pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Teorema Nilai Akhir $H(0)$ pada $H(s) = \frac{K}{s(s+a)}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Hubungan respon impuls dan respon langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan pasangan operasi kalkulus antara $h(t)$ dan $y_u(t)$ ($h = y_u'$ dan $y_u = \int_0^t h$), memperluasnya ke respon tanjakan, dan memanfaatkannya untuk identifikasi eksperimental sistem.</p>

  <details>
  <summary><h3>A. Respon impuls sebagai turunan respon langkah</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan hubungan $h(t) = \frac{d}{dt} y_u(t)$ secara analitik di domain waktu maupun lewat perkalian faktor $s$ di domain Laplace.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $h(t)$ langsung dari $y_u(t)$ yang diketahui tanpa perlu kembali ke $H(s)$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Bukti via Laplace: $H(s) = s Y_u(s) - y_u(0^-) = s Y_u(s)$; interpretasi impuls sebagai turunan distribusi langkah $\delta(t) = u_0'(t)$; konsekuensi bahwa lompatan pada $y_u(0^+)$ memunculkan $\delta(t)$ pada $h(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem LTI kausal, karena $\delta(t) = \frac{d}{dt} u_0(t)$ dan sistem linier invarian waktu, maka $h(t) = \frac{d}{dt} y_u(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$h(t) = \frac{d}{dt} y_u(t)$ untuk $t > 0$; secara distribusi termasuk $y_u(0^+)\delta(t)$ di $t = 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila diketahui respon langkah sistem adalah $y_u(t) = 3(1 - e^{-2t})$, maka tanpa mencari $H(s)$ kita peroleh $h(t) = y_u'(t) = 6 e^{-2t}$. Cek: $H(s) = s \cdot \frac{6}{s(s+2)} = \frac{6}{s+2} \implies h(t) = 6e^{-2t}$. Jika $y_u(t) = 1 + 2e^{-2t}$ ($y_u(0^+)=3$), maka $h(t) = 3\delta(t) - 4e^{-2t}$. Latihan: cari $h(t)$ dari $y_u(t) = 1 - e^{-t}(\cos 2t + \frac{1}{2}\sin 2t)$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada sistem LTI; pada sistem nonlinier respon terhadap turunan masukan tidak selalu sama dengan turunan respon.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 3 dan Bab 4 dengan konsistensi sifat turunan distribusi dari Buku 14 Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan suku $y_u(0^+)\delta(t)$ saat menurunkan respon langkah yang memiliki lonjakan awal di $t = 0^+$.</p>
  </details>

  <details>
  <summary><h3>B. Respon langkah sebagai integral respon impuls</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan $y_u(t) = \int_0^t h(\tau)\,d\tau$ dan memakainya untuk menemukan $y_u(t)$ dari fungsi $h(t)$ sederhana.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon langkah dengan mengintegralkan $h(\tau)$ dari $0$ hingga $t$ serta memeriksa konsistensi terhadap $H(s)/s$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Bukti via sifat integral Laplace: $\mathcal{L}\{\int_0^t h(\tau)\,d\tau\} = H(s)/s$; makna geometris bahwa $y_u(t)$ adalah luas kumulatif di bawah kurva $h$ dari $0$ sampai $t$; titik puncak $y_u$ tepat saat $h$ memotong sumbu nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik stasioner respon langkah ($y_u'(t) = 0$) terjadi tepat pada saat respon impuls bernilai nol ($h(t) = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_u(t) = \int_0^t h(\tau)\,d\tau$ ($t \ge 0$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui $h(t) = 2e^{-t}\sin(2t)$. Respon langkah: $y_u(t) = \int_0^t 2e^{-\tau}\sin(2\tau)\,d\tau = \frac{4}{5}[1 - e^{-t}(\cos 2t + \frac{1}{2}\sin 2t)]$. Perhatikan puncak pertama $y_u$ terjadi di $2t = \pi \implies t = \pi/2$, tepat saat $h(t) = 0$ untuk pertama kalinya! Latihan: integralkan $h(t) = 4t e^{-2t}$ untuk memperoleh $y_u(t)$.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem dengan suku $K_0\delta(t)$ pada $h(t)$, batas bawah integral diambil $0^-$ sehingga $\int_{0^-}^t K_0\delta(\tau)\,d\tau = K_0$.</p>
  <h4>Keterkaitan</h4><p>Merupakan kasus khusus paling sederhana dari integral konvolusi $\int_0^t h(\tau) x(t-\tau)\,d\tau$ yang akan dibuktikan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan $h(t)$ secara tak tentu tanpa menyertakan syarat batas bawah $y_u(0^-) = 0$.</p>
  </details>

  <details>
  <summary><h3>C. Perluasan ke respon tanjakan (ramp response)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan respon tanjakan $y_r(t) = \mathcal{L}^{-1}\{H(s)/s^2\}$ sebagai integral respon langkah sekaligus antiturunan kedua respon impuls.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon terhadap masukan $x(t) = t u_0(t)$ dan mengukur galat keadaan tunak pelacakan (tracking error) [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Hierarki $\delta(t) \xrightarrow{\int} u_0(t) \xrightarrow{\int} t u_0(t)$ sejajar dengan $h(t) \xrightarrow{\int} y_u(t) \xrightarrow{\int} y_r(t)$; definisi galat pelacakan $e_r(t) = t - y_r(t)$ untuk sistem berpenguatan DC $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Respon tanjakan satuan adalah $y_r(t) = \int_0^t y_u(\tau)\,d\tau = \mathcal{L}^{-1}\{H(s)/s^2\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $H(s) = \frac{1}{\tau s + 1}$: $y_r(t) = \int_0^t (1 - e^{-\tau_0/\tau})\,d\tau_0 = t - \tau(1 - e^{-t/\tau})$, sehingga galat tunak pelacakan adalah $\lim_{t\to\infty}[t - y_r(t)] = \tau$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sensor suhu dengan $\tau = 4\text{ s}$, jika suhu ruang naik mantap $1^\circ\text{C/detik}$, pembacaan sensor selalu tertinggal $4^\circ\text{C}$ di belakang suhu sebenarnya saat tunak. Latihan: cari $y_r(t)$ dan galat tunak untuk sistem orde dua $H(s) = \frac{5}{s^2+2s+5}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas masukan tanjakan linier; masukan polinomial derajat lebih tinggi ditangani langsung melalui transformasi $H(s)/s^{n+1}$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi segitiga masukan uji klasik (impuls, langkah, tanjakan) sebelum melangkah ke masukan sembarang via konvolusi.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem orde satu berpenguatan DC $1$ pasti dapat melacak sinyal tanjakan $t$ tanpa galat sisa.</p>
  </details>

  <details>
  <summary><h3>D. Identifikasi parameter sistem dari kurva respon langkah</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan data dua titik dari pengukuran respon langkah nyata (nilai tunak dan waktu mencapai $63{,}2\%$) untuk merekonstruksi $H(s)$ orde satu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan estimasi $K, \tau$, dan $H(s)$ dari data tabel hasil uji langkah eksperimental [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Membaca $K = y_u(\infty) / A$ untuk masukan langkah amplitudo $A$; membaca $\tau$ pada saat $y_u(\tau) = 0{,}632\,y_u(\infty)$; verifikasi kecocokan pada titik kedua $t = 2\tau$ ($86{,}5\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode satu konstanta waktu berlaku jika data menunjukkan kurva naik monoton tanpa overshoot maupun titik belok awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$K = \frac{y_{ss}}{A}$, $\tau = t_{63{,}2\%}$, sehingga model estimasi adalah $H(s) = \frac{K}{\tau s + 1}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah motor diberi tegangan langkah $A = 12\text{ V}$. Kecepatan akhirnya $y_{ss} = 60\text{ rad/s}$, dan mencapai $0{,}632 \times 60 \approx 37{,}9\text{ rad/s}$ pada $t = 0{,}4\text{ s}$. Maka $K = 60/12 = 5\text{ (rad/s)/V}$ dan $\tau = 0{,}4\text{ s}$, memberi $H(s) = \frac{5}{0{,}4s + 1} = \frac{12{,}5}{s + 2{,}5}$. Latihan: uji kecocokan model jika pada $t = 0{,}8\text{ s}$ terukur $51{,}9\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup identifikasi sistem orde tinggi atau metode kuadrat terkecil statistik (di luar cakupan buku).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana hubungan Bab 4 dan Bab 5 bekerja mundur dari data ke model matematis.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi nilai tunak keluaran $y_{ss}$ dengan amplitudo masukan $A$ saat menghitung penguatan $K$.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan informasi fisik dari $h(t)$ dan $y_u(t)$</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tabel perbandingan strategis mengenai kapan lebih baik menguji atau menganalisis sistem memakai respon impuls versus respon langkah.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih uji masukan yang paling tepat berdasarkan kemudahan fisik eksperimen dan keterbacaan parameter transien [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Keunggulan eksperimental $y_u(t)$ (mudah dibuat dengan saklar, aman bagi perangkat); keunggulan analitis $h(t)$ (langsung masuk ke rumus konvolusi, melacak kutub cepat); bahaya lonjakan amplitudo impuls nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Keduanya memuat informasi matematis yang sepenuhnya ekuivalen untuk sistem LTI kausal, karena terhubung oleh operasi turunan dan integral bolak-balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi antar-data: $H(s) = \mathcal{L}\{h(t)\} = s\mathcal{L}\{y_u(t)\} = s^2\mathcal{L}\{y_r(t)\}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh praktis: pada jembatan atau gedung, memberikan impuls murni bisa merusak struktur; sehingga insinyur merekam respon langkah/pelepasan beban lalu menurunkan kurvanya secara terfilter untuk mengestimasi $h(t)$. Latihan: jelaskan mengapa pengukuran $y_u(t)$ lebih rentan menampakkan derau (noise) bila diturunkan menjadi $h(t)$ dibanding sebaliknya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pertimbangan analitis-matematis; pemrosesan sinyal digital diskrit berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok fungsi transfer dasar (Bab 1-5) dan membuka pintu menuju Teorema Konvolusi pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $h(t)$ dan $y_u(t)$ mewakili dua sistem fisik berbeda karena bentuk grafiknya berbeda tajam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema konvolusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan integral konvolusi kausal $(f * g)(t)$, membuktikan sifat aljabarnya (komutatif, asosiatif, distributif), dan menurunkan Teorema Konvolusi $\mathcal{L}\{f * g\} = F(s)G(s)$.</p>

  <details>
  <summary><h3>A. Definisi integral konvolusi kausal</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan operator konvolusi $(f * g)(t) = \int_0^t f(\tau) g(t - \tau)\,d\tau$ beserta tafsir geometris pencerminan, pergeseran, perkalian, dan integrasi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi integral konvolusi untuk dua fungsi pada $t \ge 0$ dan menguraikan makna setiap langkah geometrisnya [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Definisi untuk $t \ge 0$; peubah bantu integrasi $\tau$; pencerminan $g(-\tau)$, penggeseran ke kanan sejauh $t$ menjadi $g(t - \tau)$, perkalian dengan $f(\tau)$, lalu luas pada $[0, t]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi dua fungsi kontinu sepotong $f$ dan $g$ pada $[0, \infty)$ dinotasikan $(f * g)(t) = \int_0^t f(\tau) g(t - \tau)\,d\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$(f * g)(t) = \int_0^t f(\tau)\,g(t - \tau)\,d\tau$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f(t) = 1$ dan $g(t) = t$, $(1 * t)(t) = \int_0^t 1 \cdot (t - \tau)\,d\tau = \left[t\tau - \frac{\tau^2}{2}\right]_0^t = \frac{t^2}{2}$. Cek: ini tepat sama dengan integral $\int_0^t \tau\,d\tau = t^2/2$. Latihan: tuliskan bentuk integral untuk $(e^{-2t} * \sin t)(t)$ tanpa perlu mengevaluasinya.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konvolusi kausal satu sisi pada $[0, t]$; konvolusi dua sisi $(-\infty, \infty)$ untuk analisis Fourier di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep integral akumulasi respon langkah Bab 5B ke fungsi masukan $g$ sembarang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $(f * g)(t)$ sama dengan perkalian titik-demi-titik $f(t) \cdot g(t)$ atau menulis batas atas $\infty$ alih-alih $t$.</p>
  </details>

  <details>
  <summary><h3>B. Sifat aljabar: komutatif, asosiatif, distributif, dan identitas</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan sifat-sifat dasar aljabar operator konvolusi sehingga mempermudah penyusunan ulang urutan integral.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan komutativitas $f * g = g * f$ dengan substitusi peubah dan menerapkan sifat distributif serta asosiatif secara sah [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Bukti $f * g = g * f$ lewat substitusi $u = t - \tau$; sifat distributif $f * (g + h) = f * g + f * h$; sifat asosiatif $(f * g) * h = f * (g * h)$; sifat identitas dengan impuls Dirac $f * \delta = f$; peringatan $f * 1 \ne f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat identitas konvolusi dipegang oleh impuls Dirac $\delta(t)$, bukan fungsi konstan $1$ (sebab $f * 1 = \int_0^t f(\tau)\,d\tau$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Komutatif: substitusi $u = t - \tau$ ($du = -d\tau$): $\int_0^t f(\tau) g(t-\tau)\,d\tau = \int_0^t f(t-u) g(u)\,du = (g * f)(t)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menghitung $(t * e^t)$, kita bebas memilih mana yang digeser: $\int_0^t \tau e^{t-\tau}\,d\tau$ atau $\int_0^t (t - \tau) e^\tau\,d\tau = t(e^t - 1) - (te^t - e^t + 1) = e^t - t - 1$ (jauh lebih ringkas!). Latihan: buktikan secara singkat $(f * \delta)(t) = f(t)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bukti sifat asosiatif lewat teorema Fubini secara ukuran-teoretis; cukup dengan verifikasi pertukaran urutan integrasi segitiga.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi Bab 6A; mempermudah perhitungan langsung pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvolusi dengan $1$ membiarkan fungsi tetap ($f * 1 = f$), padahal $f * 1$ justru mengintegralkan $f$.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian teorema konvolusi Laplace</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa $\mathcal{L}\{(f * g)(t)\} = F(s) G(s)$ menggunakan integral lipat dua dan pertukaran urutan integrasi (Fubini).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan langkah demi langkah pembuktian Teorema Konvolusi dari produk dua integral Laplace [S1, S2, S4].</p>
  <h4>Poin bahasan</h4><p>Perkalian $F(s)G(s) = \int_0^\infty\int_0^\infty e^{-s(u+v)} f(u) g(v)\,du\,dv$; perubahan peubah $t = u + v, \tau = u$; daerah integrasi segitiga $0 \le \tau \le t < \infty$; syarat konvergensi mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $F(s) = \mathcal{L}\{f\}$ dan $G(s) = \mathcal{L}\{g\}$ ada untuk $s > a$, maka keduanya konvergen mutlak dan berlaku $\mathcal{L}\{f * g\} = F(s) G(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F(s)G(s) = \int_0^\infty \int_0^\infty e^{-s(\tau+v)} f(\tau) g(v)\,dv\,d\tau = \int_0^\infty e^{-st} \left(\int_0^t f(\tau) g(t-\tau)\,d\tau\right) dt = \mathcal{L}\{f * g\}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penerapan bukti pada $f(t)=1, g(t)=t$: $F(s) = 1/s, G(s) = 1/s^2 \implies F(s)G(s) = 1/s^3 = \mathcal{L}\{t^2/2\}$, cocok tepat dengan hasil Bab 6A. Latihan: gambar daerah segitiga integrasi di bidang $(u, t)$ untuk $0 \le u \le t < \infty$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $f, g$ kontinu sepotong dan berorde eksponensial agar pertukaran urutan integrasi sah menurut teorema Fubini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis utama untuk Bab 8 (konvolusi lewat transformasi) dan Bab 9 (respon masukan sembarang).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus salah $\mathcal{L}\{f(t) g(t)\} = F(s) G(s)$ alih-alih $\mathcal{L}\{(f * g)(t)\} = F(s) G(s)$.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk invers teorema konvolusi</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan Teorema Konvolusi dari arah sebaliknya: $\mathcal{L}^{-1}\{F(s) G(s)\} = (f * g)(t)$ sebagai alternatif pecahan parsial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih memfaktor produk $F(s)G(s)$ dan menginversnya melalui integral konvolusi ketika pecahan parsial rumit atau berulang [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Pernyataan $\mathcal{L}^{-1}\{F(s) G(s)\} = \int_0^t f(\tau) g(t - \tau)\,d\tau$; pemakaian untuk penyebut berfaktor $(s^2+a^2)^2$ atau faktor non-rasional seperti $1/\sqrt{s}$ atau fungsi khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathcal{L}^{-1}\{F(s)\} = f(t)$ dan $\mathcal{L}^{-1}\{G(s)\} = g(t)$, maka invers hasil kalinya adalah integral konvolusi $(f * g)(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}^{-1}\{F(s) G(s)\} = \int_0^t f(\tau) g(t - \tau)\,d\tau$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: invers dari $\frac{1}{(s^2+1)^2}$. Pilih $F(s) = G(s) = \frac{1}{s^2+1}$, sehingga $f(t)=g(t)=\sin t$. Maka $\int_0^t \sin\tau \sin(t-\tau)\,d\tau = \frac{1}{2}\int_0^t [\cos(2\tau-t) - \cos t]\,d\tau = \frac{1}{2}(\sin t - t\cos t)$. Latihan: cari $\mathcal{L}^{-1}\left\{\frac{1}{s(s^2+4)}\right\}$ lewat konvolusi.</p>
  <h4>Batas Cakupan</h4><p>Untuk pecahan rasional sederhana dengan akar real berbeda, pecahan parsial tetap lebih cepat; konvolusi unggul pada masukan abstrak atau kuadrat berulang.</p>
  <h4>Keterkaitan</h4><p>Memperluas perangkat invers transformasi dari Buku 13; langsung diterapkan pada Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathcal{L}^{-1}\{F(s) G(s)\} = f(t) g(t)$ (perkalian langsung).</p>
  </details>

  <details>
  <summary><h3>E. Domain konvergensi dan keberadaan konvolusi</h3></summary>

  <p><strong>Catatan:</strong> Mengecek absis konvergensi $s$ dari produk $F(s) G(s)$ serta kapan $(f * g)(t)$ terjamin kontinu meskipun $f$ atau $g$ memiliki loncatan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan irisan domain $s$ bagi $\mathcal{L}\{f * g\}$ dan menjelaskan sifat penghalusan (smoothing) dari operator konvolusi [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Absis konvergensi $\sigma = \max(a_f, a_g)$; sifat penghalusan: bila $f$ dan $g$ kontinu sepotong, maka $(f * g)(t)$ pasti kontinu di semua $t \ge 0$ dan bernilai $0$ di $t = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat perlu: jika $f, g$ berhingga pada $[0, T]$, maka $(f * g)(0) = \int_0^0 f(\tau)g(-\tau)\,d\tau = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Domain konvergensi: jika $F(s)$ ada untuk $s > a_f$ dan $G(s)$ ada untuk $s > a_g$, maka $F(s)G(s)$ ada untuk $s > \max(a_f, a_g)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $f(t) = u_0(t)$ dan $g(t) = u_0(t) - u_2(t)$ (melompat di $t=2$). Konvolusinya adalah fungsi tanjakan terpotong: $t$ untuk $[0,2)$ dan $2$ untuk $t \ge 2$ (kontinu di $t = 2$!). Domain $s > \max(0, 0) = 0$. Latihan: cek sifat kontinu dan absis konvergensi untuk $(e^{3t} * e^{-2t})$.</p>
  <h4>Batas Cakupan</h4><p>Catatan pengecualian: bila salah satu faktor adalah impuls $\delta(t)$, konvolusi tidak menghaluskan ($f * \delta = f$).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan kalkulasi eksplisit konvolusi langsung di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengambil domain minimum $\min(a_f, a_g)$ atau lupa menguji apakah $(f * g)(0) = 0$ pada fungsi biasa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menghitung konvolusi langsung</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih evaluasi analitik integral $\int_0^t f(\tau) g(t-\tau)\,d\tau$ secara langsung pada domain waktu, mulai dari pasangan fungsi mulus (eksponensial, polinomial, trigonometri) hingga fungsi terpotong (piecewise).</p>

  <details>
  <summary><h3>A. Konvolusi dua fungsi eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $(e^{at} * e^{bt})(t)$ langsung dengan integral untuk kedua kasus $a \ne b$ dan $a = b$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi integral konvolusi eksponensial secara teliti dan memverifikasi hasilnya di $t = 0$ maupun lewat limit $b \to a$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran $e^{bt}$ ke luar integral $\int_0^t e^{(a-b)\tau}\,d\tau$; pemisahan kasus $a \ne b$ dan $a = b$; verifikasi bahwa kedua bentuk saling menyambung mulus saat $b \to a$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan eksponensial: $(e^{at} * e^{bt})(t) = \int_0^t e^{a\tau} e^{b(t-\tau)}\,d\tau = e^{bt}\int_0^t e^{(a-b)\tau}\,d\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a \ne b$: $(e^{at} * e^{bt})(t) = \frac{e^{at} - e^{bt}}{a - b}$. Untuk $a = b$: $(e^{at} * e^{at})(t) = t e^{at}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(e^{-t} * e^{-3t}) = \frac{e^{-t} - e^{-3t}}{(-1)-(-3)} = \frac{1}{2}(e^{-t} - e^{-3t})$. Cek di $t=0$: $0$. Cek lewat Laplace: $\frac{1}{(s+1)(s+3)} = \frac{1}{2}(\frac{1}{s+1}-\frac{1}{s+3})$. Latihan: hitung $(e^{2t} * e^{2t})$ dan $(1 * e^{-4t})$ langsung lewat integral.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada eksponensial murni; kombinasi dengan sinusoid dibahas pada Bab 7C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6A-6B dan menjadi latihan wajib sebelum konvolusi fungsi terpotong di Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Membagi nol pada rumus $\frac{e^{at}-e^{bt}}{a-b}$ saat $a = b$ tanpa beralih ke kasus $t e^{at}$.</p>
  </details>

  <details>
  <summary><h3>B. Konvolusi polinomial dengan eksponensial atau polinomial lain</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi $(t^m * t^n)$ serta $(t * e^{at})$ menggunakan integrasi parsial atau identitas Beta.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan faktor paling sederhana untuk integrasi parsial dalam konvolusi polinomial [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Pilihan menggeser polinomial vs. eksponensial; hasil umum $(t^m * t^n) = \frac{m! n!}{(m+n+1)!} t^{m+n+1}$; integrasi parsial rapi untuk $(t * e^{at})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $(t^m * t^n) = \int_0^t \tau^m (t-\tau)^n\,d\tau$, hasil selalu berupa monomial berderajat $m + n + 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$(t^m * t^n)(t) = \frac{m!\,n!}{(m+n+1)!} t^{m+n+1}$ [S4]. Untuk $(t * e^{at})$: $\int_0^t (t-\tau) e^{a\tau}\,d\tau = \frac{e^{at} - at - 1}{a^2}$ ($a \ne 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(t^2 * t^1) = \frac{2!\,1!}{4!} t^4 = \frac{2}{24} t^4 = \frac{1}{12} t^4$. Cek lewat Laplace: $\frac{2}{s^3}\cdot\frac{1}{s^2} = \frac{2}{s^5} = \mathcal{L}\{\frac{2}{4!}t^4\} = \mathcal{L}\{\frac{1}{12}t^4\}$. Latihan: hitung $(t * e^{-2t})$ langsung dengan integral.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pangkat bulat tak negatif $m, n$; fungsi Beta untuk pangkat pecahan berada di luar cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsistensi langsung terhadap transformasi Laplace dari $t^n$ di Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa dalam integral $\int_0^t (t - \tau) e^{a\tau}\,d\tau$, variabel $t$ dianggap konstan terhadap integrasi $d\tau$.</p>
  </details>

  <details>
  <summary><h3>C. Konvolusi fungsi trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $(\sin(at) * \sin(bt))$ dan $(\sin(at) * \cos(bt))$ menggunakan identitas hasil kali ke jumlah trigonometri.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus perkalian sinus-cosinus untuk mengevaluasi integral konvolusi trigonometri termasuk kasus frekuensi resonansi $a = b$ [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Identitas $\sin A \sin B = \frac{1}{2}[\cos(A-B) - \cos(A+B)]$; identitas $\sin A \cos B = \frac{1}{2}[\sin(A+B) + \sin(A-B)]$; kasus khusus $a = b$ yang memunculkan suku resonansi $t\sin(at)$ atau $t\cos(at)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi dua fungsi periodik berfrekuensi sama ($a = b$) menghasilkan suku sekuler beramplitudo tumbuh linier terhadap $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a = b$: $(\sin at * \sin at) = \frac{1}{2a}(\sin at - at\cos at)$ dan $(\sin at * \cos at) = \frac{1}{2} t \sin(at)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(\sin t * \cos t) = \int_0^t \sin\tau \cos(t-\tau)\,d\tau = \frac{1}{2}\int_0^t [\sin t + \sin(2\tau - t)]\,d\tau = \frac{1}{2}[\tau\sin t - \frac{1}{2}\cos(2\tau-t)]_0^t = \frac{1}{2} t \sin t$ (suku cosinus saling meniadakan karena genap!). Latihan: hitung $(\cos 2t * \cos 2t)$ langsung lewat integral.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan identitas trigonometri elementer; tidak menggunakan integral residu kompleks.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa resonansi pada Buku 14 Bab 7D selalu memunculkan faktor $t$ kali sinus/cosinus.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengevaluasi batas bawah $\tau = 0$ pada fungsi cosinus hasil integrasi sehingga menghilangkan suku $\cos(t)$ atau menghasilkan tanda terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Konvolusi fungsi terpotong (piecewise) dan pulsa persegi</h3></summary>

  <p><strong>Catatan:</strong> Menangani konvolusi dua fungsi ketika salah satu atau keduanya berupa jendela waktu $u_a(t) - u_b(t)$ dengan memecah batas integrasi berdasarkan kasus nilai $t$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas irisan selang aktif antara $f(\tau)$ dan $g(t - \tau)$ untuk setiap wilayah waktu $t$ dan menghitung konvolusi pulsa persegi dengan tepat [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Gambar diagram pergeseran irisan selang; konvolusi dua pulsa persegi sama lebar membentuk pulsa segitiga; konvolusi dua pulsa berbeda lebar membentuk trapesium; pemecahan kasus $t < w$, $w \le t < 2w$, $t \ge 2w$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila $f(\tau)$ hanya tak nol pada $[a, b]$ dan $g(t-\tau)$ hanya tak nol pada $[t-d, t-c]$, maka integral konvolusi aktif hanya pada irisan $[\max(a, t-d), \min(b, t-c)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua pulsa satuan lebar $w$ pada $[0, w]$: $(f * f)(t) = \begin{cases} t, & 0 \le t < w \\ 2w - t, & w \le t < 2w \\ 0, & t \ge 2w \end{cases}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konvolusi $f(t) = u_0(t) - u_2(t)$ dengan $g(t) = u_0(t) - u_3(t)$ menghasilkan trapesium: naik linier $t$ di $[0,2)$, datar bernilai $2$ di $[2,3)$, turun linier $5-t$ di $[3,5)$, lalu $0$ di $t \ge 5$. Cek luas: luas trapesium $= \frac{1}{2}(5+1)(2) = 6$, sama dengan luas $f$ ($2$) dikali luas $g$ ($3$)! Latihan: hitung konvolusi $f(t) = e^{-t}$ dengan pulsa $g(t) = u_0(t) - u_1(t)$ pada $[0,1)$ dan $[1,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada maksimum dua fungsi terpotong sederhana; untuk banyak segmen lebih efisien memakai Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pulsa persegi Buku 14 Bab 1C dengan mekanisme geser Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Tetap mengintegralkan dari $0$ hingga $t$ tanpa memotong batas atas di $w$ saat $t > w$, sehingga menghasilkan nilai yang terus membesar palsu.</p>
  </details>

  <details>
  <summary><h3>E. Konvolusi dengan fungsi bertunda $u_c(t)$ dan sifat geser</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan sifat bahwa menggeser salah satu masukan sejauh $c$ menggeser seluruh hasil konvolusi sejauh $c$ pula.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan identitas $(f * u_c g_c)(t) = u_c(t) (f * g)(t - c)$ langsung dari batas integral maupun dari teorema Laplace [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Pemindahan batas bawah integral dari $0$ ke $c$ (atau batas atas ke $t - c$); pembuktian lewat Laplace: $F(s) e^{-cs} G(s) = e^{-cs}[F(s)G(s)]$; aplikasi praktis pada pulsa tunda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $c \ge 0$ dan $g_c(t) = g(t - c)$, berlaku sifat invarian waktu $(f * [u_c g_c])(t) = u_c(t) (f * g)(t - c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_0^t f(\tau) u_c(t-\tau) g(t-\tau-c)\,d\tau = u_c(t) \int_0^{t-c} f(\tau) g((t-c)-\tau)\,d\tau = u_c(t)(f * g)(t-c)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung $(e^{-t} * u_2(t) e^{-3(t-2)})$. Dari Bab 7A kita tahu $(e^{-t} * e^{-3t}) = \frac{1}{2}(e^{-t} - e^{-3t})$, sehingga hasilnya langsung $\frac{1}{2} u_2(t)(e^{-(t-2)} - e^{-3(t-2)})$. Latihan: hitung $(t * u_3(t)(t-3))$ memakai sifat ini.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pergeseran positif (kausal) $c \ge 0$.</p>
  <h4>Keterkaitan</h4><p>Menjembatani konvolusi langsung Bab 7 dengan teknik pergeseran waktu Buku 14 Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil konvolusi $(f * u_c)(t)$ bernilai tak nol sebelum $t = c$ karena lupa membatasi irisan selang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Menghitung konvolusi lewat transformasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan Teorema Konvolusi dari kedua arah: menghitung integral konvolusi rumit dengan bantuan transformasi Laplace dan menyelesaikan persamaan integral Volterra berjenis konvolusi.</p>

  <details>
  <summary><h3>A. Menghitung integral konvolusi melalui perkalian domain $s$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah masalah integral $\int_0^t f(\tau) g(t-\tau)\,d\tau$ menjadi tiga langkah aljabar: transformasi, kalikan, dan invers.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi integral konvolusi yang memakan waktu bila dihitung langsung dengan integrasi parsial berulang [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Alur tiga tahap $f, g \to F, G \to F G \to \mathcal{L}^{-1}\{FG\}$; perbandingan efisiensi terhadap integrasi parsial langsung; contoh pasangan $(t e^{-t} * \sin t)$ dan $(e^{-t} * t^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika integral yang diberikan sudah berpola konvolusi $\int_0^t f(\tau) g(t-\tau)\,d\tau$, maka transformasinya langsung $F(s) G(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$(f * g)(t) = \mathcal{L}^{-1}\{\mathcal{L}\{f(t)\} \cdot \mathcal{L}\{g(t)\}\}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung $I(t) = \int_0^t e^{-\tau} \sin(t-\tau)\,d\tau$. Di sini $F(s) = \frac{1}{s+1}$ dan $G(s) = \frac{1}{s^2+1}$. Pecahan parsial: $\frac{1}{(s+1)(s^2+1)} = \frac{1}{2}\left(\frac{1}{s+1} - \frac{s-1}{s^2+1}\right)$. Invers: $I(t) = \frac{1}{2}(e^{-t} - \cos t + \sin t)$. Cek $I(0) = 0$. Latihan: hitung $\int_0^t (t-\tau) e^{-2\tau}\,d\tau$ lewat transformasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk integral berbatas $[0, t]$ berkernel beda $(t - \tau)$; kernel umum $K(t, \tau)$ tidak dapat diselesaikan dengan metode ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6C dengan keahlian pecahan parsial Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat bahwa salah satu argumen harus $(t - \tau)$ sebelum menulis produk $F(s) G(s)$.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan integral Volterra jenis konvolusi</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan persamaan integral berbentuk $y(t) + \int_0^t k(t-\tau) y(\tau)\,d\tau = g(t)$ menggunakan transformasi Laplace.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali persamaan integral Volterra berjenis kedua dan mengubahnya menjadi persamaan aljabar linear $Y(s) = G(s)/[1 + K(s)]$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Definisi persamaan Volterra jenis pertama ($\int_0^t k(t-\tau)y(\tau)\,d\tau = g(t)$) dan jenis kedua; transformasi Laplace; isolasi $Y(s)$ dan invers; pengecekan kembali dengan substitusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel konvolusi $k(t - \tau)$ memungkinkan penulisan persamaan Volterra jenis kedua dalam bentuk ringkas $y(t) + (k * y)(t) = g(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Y(s) + K(s)Y(s) = G(s) \implies Y(s) = \frac{G(s)}{1 + K(s)}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan $y(t) + \int_0^t y(\tau)\,d\tau = 1$. Di sini $k(t) = 1 \implies K(s) = 1/s$, dan $G(s) = 1/s$. Maka $Y(s) = \frac{1/s}{1 + 1/s} = \frac{1}{s+1} \implies y(t) = e^{-t}$. Cek: $e^{-t} + \int_0^t e^{-\tau}\,d\tau = e^{-t} + (1 - e^{-t}) = 1$. Latihan: selesaikan $y(t) = t + \int_0^t \sin(t-\tau) y(\tau)\,d\tau$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kernel diferensi $k(t - \tau)$; persamaan Fredholm atau Volterra berkernel tak invarian di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan aplikasi langsung Teorema Konvolusi di luar ODE biasa.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa nilai awal $y(0) = g(0)$ yang wajib terpenuhi oleh solusi persamaan Volterra jenis kedua.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan integro-diferensial (rangkaian RLC dan model memori)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan persamaan yang memuat turunan sekaligus integral seperti $y'(t) + a y(t) + b \int_0^t y(\tau)\,d\tau = g(t)$ langsung tanpa menurunkannya terlebih dulu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mentransformasi suku turunan dan suku integral secara serempak menggunakan Laplace lalu memulihkan $y(t)$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Contoh hukum tegangan Kirchhoff $L i' + R i + \frac{1}{C}\int_0^t i(\tau)\,d\tau = v(t)$ dengan muatan awal $q(0)$; keuntungan metode Laplace yang langsung mempertahankan syarat awal $i(0)$ dan $q(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila ada muatan awal $q(0)$, tegangan kapasitor adalah $\frac{q(0)}{C} + \frac{1}{C}\int_0^t i(\tau)\,d\tau$ sehingga transformasinya $\frac{q(0)}{Cs} + \frac{I(s)}{Cs}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\left(Ls + R + \frac{1}{Cs}\right) I(s) = V(s) + L i(0) - \frac{q(0)}{Cs}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'(t) + 2y(t) + \int_0^t y(\tau)\,d\tau = 1$ dengan $y(0) = 0$. Transformasi: $(s + 2 + \frac{1}{s})Y(s) = \frac{1}{s} \implies Y(s) = \frac{1}{(s+1)^2} \implies y(t) = t e^{-t}$. Cek di $t=0$: $y(0)=0, y'(0)=1$ (cocok dengan ODE!). Latihan: selesaikan $i'(t) + 3i(t) + 2\int_0^t i(\tau)\,d\tau = 4u_0(t)$ dengan $i(0) = 1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk persamaan integro-diferensial linier berkoefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke pemodelan RLC Buku 14 Bab 18A dengan pendekatan arus langsung.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathcal{L}\{\int_0^t y(\tau)\,d\tau\}$ membutuhkan syarat awal baru padahal nilai integral pada batas $[0,0]$ selalu nol (kecuali ada konstanta terpisah seperti $q(0)/C$).</p>
  </details>

  <details>
  <summary><h3>D. Sifat luas dan momen konvolusi dari domain $s$</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan luas total $\int_0^\infty (f * g)(t)\,dt$ dan nilai rata-rata waktu tanpa menghitung fungsi $(f * g)(t)$ terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung integral total konvolusi menggunakan perkalian $F(0) G(0)$ untuk fungsi yang konvergen [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Bukti $\int_0^\infty (f * g)(t)\,dt = \lim_{s\to 0^+} F(s)G(s) = F(0)G(0)$; hukum kekekalan luas; rumus momen pertama (pusat massa waktu) $t_c(f*g) = t_c(f) + t_c(g)$ lewat turunan di $s = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen pertama atau rata-rata tunda suatu fungsi tak negatif $f$ terdefinisi sebagai $\mu_f = \frac{\int_0^\infty t f(t)\,dt}{\int_0^\infty f(t)\,dt} = -\frac{F'(0)}{F(0)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_0^\infty (f * g)(t)\,dt = F(0) G(0)$ dan $\mu_{f*g} = \mu_f + \mu_g$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada konvolusi dua pulsa di Bab 7D ($f$ pada $[0,2]$, $g$ pada $[0,3]$): luas $f = 2$ ($\mu_f = 1$), luas $g = 3$ ($\mu_g = 1{,}5$). Maka luas hasil trapesium pasti $2 \times 3 = 6$ dan pusat massanya pasti di $t = 1 + 1{,}5 = 2{,}5$ (benar, titik tengah $[0, 5]$!). Latihan: buktikan $\mu_{f*g} = \mu_f + \mu_g$ menggunakan aturan hasil kali turunan pada $F(s)G(s)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila $F(s)$ dan $G(s)$ konvergen pada lingkungan $s = 0$ (mis. fungsi peluruh atau pulsa berhingga).</p>
  <h4>Keterkaitan</h4><p>Memakai sifat diferensiasi domain $s$ dari Buku 13 bersama Teorema Konvolusi Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $F(0)G(0)$ untuk fungsi yang tidak terintegralkan pada $[0, \infty)$ seperti $\sin t$ atau $u_0(t)$.</p>
  </details>

  <details>
  <summary><h3>E. Memilih antara pecahan parsial dan konvolusi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun kriteria keputusan cepat kapan produk rasional lebih cepat dipecah secara parsial versus dievaluasi via konvolusi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode invers yang paling efisien untuk beragam soal transformasi maupun persamaan integral [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Kelebihan pecahan parsial (akar real berbeda/sederhana); kelebihan konvolusi (masukan tak dikenal $x(t)$, pembagi $s^2$ dengan trigonometri, verifikasi rumus umum respon).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria utama: bila masukan $x(t)$ bersifat umum atau tidak rasional di domain $s$, konvolusi menjadi satu-satunya jalan analitik tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: $F(s)G(s)$ rasional berderajat $\le 3$ umumnya lebih cepat lewat pecahan parsial; masukan simbolik $g(t)$ wajib lewat konvolusi $h * g$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan: pada $y'' + 4y = \sec(t)$ (input tak memiliki transformasi Laplace elementer!), kita tetap dapat menulis solusi keadaan-nolnya secara eksak sebagai $y(t) = \frac{1}{2}\int_0^t \sin(2(t-\tau))\sec(\tau)\,d\tau$ menggunakan $h(t) = \frac{1}{2}\sin(2t)$! Latihan: tentukan metode terbaik untuk menginvers $\frac{1}{(s+1)(s+4)}$ vs. $\frac{G(s)}{s^2+9}$.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai panduan taktis sebelum masuk ke respon masukan sembarang di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan jembatan langsung menuju Bab 9 (Respon atas masukan sembarang).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pecahan parsial ketika masukan $G(s)$ dibiarkan simbolik atau tidak rasional.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Respon atas masukan sembarang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan fungsi transfer, respon impuls, dan teorema konvolusi untuk menuliskan solusi keadaan-nol dan solusi total sistem LTI terhadap masukan $x(t)$ apa pun.</p>

  <details>
  <summary><h3>A. Rumus umum integral Duhamel (respon keadaan-nol)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa keluaran keadaan-nol setiap sistem LTI selalu sama dengan konvolusi respon impuls terhadap masukan: $y_{zs}(t) = (h * x)(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan solusi integral tertutup untuk ODE berkoefisien konstan dengan gaya luar $x(t)$ sembarang [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Dari $Y_{zs}(s) = H(s) X(s)$ langsung ke $y_{zs}(t) = \int_0^t h(t - \tau) x(\tau)\,d\tau$; interpretasi fisis sebagai jumlahan tak hingga respon impuls terbobot $x(\tau)\,d\tau$; bentuk ekivalen $\int_0^t h(\tau) x(t - \tau)\,d\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Integral $\int_0^t h(t - \tau) x(\tau)\,d\tau$ sering disebut integral konvolusi atau integral Duhamel (superposisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_{zs}(t) = \int_0^t h(t - \tau) x(\tau)\,d\tau = \int_0^t h(\tau) x(t - \tau)\,d\tau$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $y'' + \omega_0^2 y = x(t)$ (syarat awal nol), $h(t) = \frac{1}{\omega_0}\sin(\omega_0 t)$, sehingga solusi untuk sembarang $x(t)$ kontinu adalah $y(t) = \frac{1}{\omega_0}\int_0^t \sin(\omega_0(t - \tau)) x(\tau)\,d\tau$. Uji untuk $x(t) = 1$: $\frac{1}{\omega_0^2}(1 - \cos\omega_0 t)$. Latihan: tuliskan rumus integral solusi keadaan-nol untuk $y'' + 2y' + 5y = x(t)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberikan respon keadaan-nol; syarat awal tak nol ditambahkan pada Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Merupakan puncak sintesis dari Bab 1 sampai Bab 8; memperlihatkan kekuatan menyeluruh transformasi Laplace.</p>
  <h4>Kesalahan umum</h4><p>Menulis $h(t) \cdot x(t)$ atau lupa mengganti argumen $h$ menjadi $(t - \tau)$ di dalam integral.</p>
  </details>

  <details>
  <summary><h3>B. Solusi total sistem dengan syarat awal tak nol</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan respon masukan-nol $y_{zi}(t)$ dan integral konvolusi $y_{zs}(t)$ untuk memperoleh solusi paling umum bagi sembarang MNA LTI.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis solusi lengkap $y(t) = y_{zi}(t) + (h * x)(t)$ dan memverifikasi bahwa hasilnya sama dengan rumus variasi parameter [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Superposisi $y(t) = \mathcal{L}^{-1}\{Q(s)/P(s)\} + (h * x)(t)$; kesetaraan antara $(h * x)(t)$ dan rumus fungsi Green/variasi parameter untuk koefisien konstan; contoh dengan $x(t)$ tidak standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Respon total terbagi tegas: pengaruh masa lalu (syarat awal) dipegang oleh $y_{zi}(t)$ dan pengaruh masukan $t \ge 0$ dipegang oleh $(h * x)(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y(t) = y_{zi}(t) + \int_0^t h(t - \tau) x(\tau)\,d\tau$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y' + 2y = x(t)$ dengan $y(0) = 5$. Di sini $y_{zi}(t) = 5 e^{-2t}$ dan $h(t) = e^{-2t}$. Jadi $y(t) = 5 e^{-2t} + \int_0^t e^{-2(t-\tau)} x(\tau)\,d\tau$. Cek untuk $x(t) = 4$: $5e^{-2t} + 2(1 - e^{-2t}) = 2 + 3e^{-2t}$. Latihan: tuliskan solusi lengkap untuk $y'' + 9y = x(t)$ dengan $y(0) = 1, y'(0) = 3$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ODE koefisien konstan; variasi parameter untuk koefisien variabel berada di cabang lain (Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 14 Bab 6B dengan konvolusi Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap integral konvolusi otomatis ikut memuat pengaruh syarat awal $y(0)$.</p>
  </details>

  <details>
  <summary><h3>C. Masukan yang tak punya transformasi Laplace sederhana</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan integral konvolusi untuk menuliskan respon sistem terhadap fungsi seperti $\tan(t)$, $\sec(t)$, $1/(t+1)$, atau $e^{t^2}$ yang sulit/tidak bisa ditransformasi secara elementer.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperoleh representasi integral eksak respon sistem ketika metode transformasi langsung macet pada $X(s)$ [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Contoh $y'' + y = \tan(t)$ ($0 \le t < \pi/2$); evaluasi eksak memakai identitas $\sin(t-\tau) = \sin t \cos\tau - \cos t \sin\tau$; batas berhingga $[0, t]$ sehingga $e^{t^2}$ tetap aman diintegralkan secara lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Walaupun $e^{t^2}$ tidak berorde eksponensial (sehingga $\mathcal{L}\{e^{t^2}\}$ tidak ada), solusi lokal $y(t) = \int_0^t h(t-\tau) e^{\tau^2}\,d\tau$ tetap sah dan berhingga untuk setiap $t$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perluasan $\sin(\omega(t-\tau)) = \sin(\omega t)\cos(\omega\tau) - \cos(\omega t)\sin(\omega\tau)$ agar $t$ dapat dikeluarkan dari integral [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y' + y = e^{t^2}$ dengan $y(0) = 0$. Karena $h(t) = e^{-t}$, langsung diperoleh solusi eksak $y(t) = e^{-t} \int_0^t e^{\tau + \tau^2}\,d\tau$ yang dapat dihitung numerik untuk setiap $t \ge 0$. Latihan: tuliskan solusi integral keadaan-nol untuk $y'' + 4y = \frac{1}{t+1}$.</p>
  <h4>Batas Cakupan</h4><p>Beberapa integral akhir tidak memiliki antiturunan elementer; solusi dalam bentuk integral sudah dianggap tuntas secara analitik.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan jangkauan solusi yang melampaui syarat orde eksponensial pada Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena $\mathcal{L}\{e^{t^2}\}$ tidak ada maka ODE $y' + y = e^{t^2}$ juga tidak memiliki solusi.</p>
  </details>

  <details>
  <summary><h3>D. Keluaran terhadap masukan data terukur (pendekatan numerik sederhana)</h3></summary>

  <p><strong>Catatan:</strong> Mengaproksimasi integral konvolusi $\int_0^t h(t-\tau) x(\tau)\,d\tau$ menggunakan penjumlahan Riemann/trapesium ketika masukan hanya berupa data diskrit hasil pengukuran.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran keluaran $y(t_k)$ dari tabel data masukan $x(\tau_j)$ dan fungsi $h(t)$ yang diketahui [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Diskretisasi selang $[0, t]$ dengan langkah $\Delta t$; rumus trapesium $\Delta t \sum w_j h(t - \tau_j) x(\tau_j)$; ketelitian saat $\Delta t \ll \tau_{\text{sistem}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $t_n = n\Delta t$, hampiran Riemann kiri/tengah memberikan $y(t_n) \approx \Delta t \sum_{j=0}^{n-1} h(t_n - t_j) x(t_j)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan trapesium: $\int_0^{t_n} f(\tau)\,d\tau \approx \Delta t\left[\frac{1}{2}f(0) + \sum_{j=1}^{n-1} f(t_j) + \frac{1}{2}f(t_n)\right]$ dengan $f(\tau) = h(t_n - \tau)x(\tau)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $h(t) = e^{-t}$, data $x(0)=0, x(0{,}5)=2, x(1)=4$ ($\Delta t = 0{,}5$). Taksiran $y(1)$: $f(0) = e^{-1}(0) = 0$, $f(0{,}5) = e^{-0{,}5}(2) \approx 1{,}213$, $f(1) = e^0(4) = 4$. Hasil trapesium: $y(1) \approx 0{,}5[0 + 1{,}213 + 2] = 1{,}607$ (bandingkan eksak untuk $x(t)=4t$: $4(1 - 1 + e^{-1}) = 1{,}472$). Latihan: ulangi dengan $\Delta t = 0{,}25$ pada data linier yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pengenalan intuisi konvolusi numerik; tidak membahas algoritma FFT atau metode deret waktu lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integral teoritis Bab 9A dengan skenario pengolahan data eksperimen nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik urutan indeks $h(t_n - t_j)$ sehingga justru mengalikan $h(t_j) x(t_j)$.</p>
  </details>

  <details>
  <summary><h3>E. Batas kestabilan BIBO untuk masukan terbatas</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan batas atas $|y_{zs}(t)| \le M \int_0^\infty |h(\tau)|\,d\tau$ bila $|x(t)| \le M$ untuk semua $t \ge 0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas amplitudo terburuk (worst-case bound) keluaran sistem LTI stabil untuk sembarang sinyal masukan terbatas $|x(t)| \le M$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan segitiga integral $|\int h(\tau)x(t-\tau)\,d\tau| \le \int |h(\tau)||x(t-\tau)|\,d\tau$; pemfaktoran batas $M$; penegasan bahwa batas ini dapat dicapai dengan masukan tanda $\operatorname{sgn}(h(t-\tau))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Norma-$L^1$ dari respon impuls adalah $\|h\|_1 = \int_0^\infty |h(\tau)|\,d\tau$, yang berperan sebagai penguatan puncak maksimum sistem terhadap masukan terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $|x(t)| \le M$ untuk semua $t \ge 0$, maka $|y_{zs}(t)| \le M \int_0^\infty |h(\tau)|\,d\tau = M \|h\|_1$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $H(s) = \frac{6}{s+3}$, $h(t) = 6e^{-3t} \ge 0$, sehingga $\|h\|_1 = \int_0^\infty 6e^{-3t}\,dt = 2 = H(0)$. Maka sembarang masukan dengan $|x(t)| \le 10$ tidak akan pernah menghasilkan keluaran melebihi $2 \times 10 = 20$. Latihan: hitung $\|h\|_1$ untuk sistem $h(t) = e^{-t} - 2e^{-2t}$ (hati-hati: ia berganti tanda!).</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem berosilasi (tanda $h$ berubah), $\|h\|_1 > |H(0)|$; perhitungan eksak $\|h\|_1$ untuk orde dua memerlukan pemotongan per setengah periode.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok konvolusi (Bab 6-9) dan membuka analisis kutub-nol frekuensi kompleks di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $\int_0^\infty |h(t)|\,dt$ dengan $|\int_0^\infty h(t)\,dt| = |H(0)|$ saat $h(t)$ pernah bernilai negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Menafsirkan kutub fungsi transfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan letak kutub (pole) $p_k = \sigma_k + j\omega_k$ pada bidang kompleks-$s$ dengan sifat kestabilan, laju peluruhan eksponensial, frekuensi osilasi, dan dominasi mode respon waktu.</p>

  <details>
  <summary><h3>A. Peta bidang-$s$ dan klasifikasi kestabilan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan hubungan antara bagian real kutub ($\sigma_k < 0$, $\sigma_k = 0$, $\sigma_k > 0$) dan kestabilan BIBO sistem LTI.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah sistem stabil asimtotik/BIBO, stabil marginal, atau tak stabil hanya dari letak kutub fungsi transfer di bidang-$s$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Separuh bidang kiri terbuka (OLHP: $\operatorname{Re}(p) < 0$); sumbu imajiner (kutub tunggal vs. berulang!); separuh bidang kanan (ORHP: $\operatorname{Re}(p) > 0$); pembatalan kutub-nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bidang kompleks $s = \sigma + j\omega$ (digunakan $j$ atau $i$ konsisten), bagian real $\sigma$ menentukan selubung eksponensial $e^{\sigma t}$ dan bagian imajiner $\omega$ menentukan frekuensi osilasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria stabilitas BIBO untuk $H(s)$ tereduksi: seluruh kutub wajib memenuhi $\operatorname{Re}(p_k) < 0$. Satu kutub di $\operatorname{Re}(p) > 0$ atau kutub berulang di sumbu imajiner menyebabkan ketakstabilan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (1) $H_1(s) = \frac{5}{(s+1)(s+4)}$ (kutub $-1, -4$ di OLHP) stabil BIBO; (2) $H_2(s) = \frac{1}{s^2+4}$ (kutub tunggal $\pm 2i$) stabil marginal (tak stabil BIBO untuk masukan resonansi $\sin 2t$); (3) $H_3(s) = \frac{1}{(s^2+4)^2}$ (kutub ganda di sumbu imajiner) tak stabil karena $h(t)$ memuat $t\cos 2t$. Latihan: klasifikasikan $H(s) = \frac{s-1}{(s-1)(s+2)}$ dan $H(s) = \frac{1}{s(s+3)}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kriteria lokasi kutub eksplisit; metode aljabar Routh-Hurwitz penuh dan diagram Nyquist berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara struktural syarat integrabilitas mutlak $\int |h| < \infty$ dari Bab 3E dan Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut sistem dengan kutub tunggal di $s = 0$ atau $\pm i\omega$ sebagai stabil BIBO (padahal ia tak stabil terhadap masukan langkah/resonansi).</p>
  </details>

  <details>
  <summary><h3>B. Kutub real negatif dan laju peluruhan</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan jarak kutub real $-r$ dari sumbu imajiner dengan konstanta waktu $\tau = 1/r$ dan kecepatan respon.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kecepatan peluruhan dua sistem atau dua mode eksponensial langsung dari lokasi kutub realnya [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Mode $e^{-rt}$ untuk kutub $s = -r$ ($r > 0$); makin jauh ke kiri ($r$ besar), makin kecil $\tau = 1/r$ dan makin cepat meluruh; pengaruh kutub di $s = -0{,}1$ vs. $s = -10$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu mode real $s = -r$ adalah $\tau = 1/r$. Waktu menetap kriteria $2\%$ mode tersebut sekitar $4\tau = 4/r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $H(s) = \sum_k \frac{R_k}{s + r_k}$, maka $h(t) = \sum_k R_k e^{-r_k t}$ dengan laju peluruhan $r_k$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $H(s) = \frac{10}{(s+1)(s+10)}$, mode $e^{-10t}$ meluruh hingga $< 1\%$ dalam $0{,}46\text{ s}$, sedangkan mode $e^{-t}$ masih tersisa $63\%$! Jadi bentuk transien jangka menengah ditentukan oleh kutub $-1$. Latihan: hitung waktu menetap $2\%$ untuk masing-masing mode pada $H(s) = \frac{8}{(s+0{,}5)(s+4)}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi kutub real terpisah; kasus kutub kompleks dijelaskan pada Bab 10C.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan gagasan kutub dominan pada Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kutub di $s = -10$ lebih lambat karena angkanya lebih kecil secara bilangan real (seharusnya ditinjau besar nilai mutlak $|{-10}| = 10$).</p>
  </details>

  <details>
  <summary><h3>C. Pasangan kutub kompleks konjugat dan geometri bidang-$s$</h3></summary>

  <p><strong>Catatan:</strong> Memaknai koordinat kutub $p = -\alpha \pm i\omega_d$ melalui besaran geometri jarak asal $\omega_n$ dan sudut redaman $\theta$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca frekuensi alami $\omega_n$, laju redaman $\alpha$, rasio redaman $\zeta$, dan frekuensi osilasi $\omega_d$ langsung dari gambar bidang-$s$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Jarak dari titik asal $\omega_n = \sqrt{\alpha^2 + \omega_d^2}$; sudut terhadap sumbu real negatif $\theta = \arccos\zeta$; lingkaran $\omega_n$ konstan; garis lurus $\zeta$ konstan; garis vertikal $\alpha$ konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat polar kutub kompleks di kuadran II/III memenuhi $\alpha = \zeta\omega_n$, $\omega_d = \omega_n\sqrt{1-\zeta^2}$, dan $\cos\theta = \zeta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p_{1,2} = -\alpha \pm i\omega_d = -\zeta\omega_n \pm i\omega_n\sqrt{1-\zeta^2}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sepasang kutub berada di $s = -3 \pm 4i$. Langsung terbaca: laju redaman $\alpha = 3\text{ s}^{-1}$ ($t_s \approx 4/3 = 1{,}33\text{ s}$), frekuensi osilasi $\omega_d = 4\text{ rad/s}$, frekuensi alami $\omega_n = \sqrt{3^2+4^2} = 5\text{ rad/s}$, dan rasio redaman $\zeta = 3/5 = 0{,}6$. Latihan: tentukan letak kutub pada bidang-$s$ jika diminta $\omega_n = 10\text{ rad/s}$ dan $\zeta = 0{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami tempat kedudukan akar (root locus) untuk variasi penguatan kontrol.</p>
  <h4>Keterkaitan</h4><p>Menjembatani geometri bidang-$s$ dengan metrik transien orde dua pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\sin\theta = \zeta$ (yang benar $\cos\theta = \zeta$, karena sudut $\theta$ diukur dari sumbu real negatif).</p>
  </details>

  <details>
  <summary><h3>D. Pendekatan kutub dominan pada sistem orde tinggi</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cara mereduksi sistem orde tiga atau lebih menjadi model orde satu/dua dengan mengabaikan kutub yang letaknya jauh di sebelah kiri.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan rasio jarak $5\times$ dan mempertahankan penguatan DC $H(0)$ ketika membuat hampiran kutub dominan [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Syarat rasio $\operatorname{Re}(p_{\text{jauh}}) / \operatorname{Re}(p_{\text{dom}}) \ge 5$; pemeliharaan penguatan DC $H_{\text{red}}(0) = H(0)$; uji ketika ada zero dekat kutub dominan (batalnya dominasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Kutub dominan adalah kutub yang paling dekat ke sumbu imajiner sehingga memiliki laju peluruhan paling lambat dan paling lama bertahan dalam respon transien.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $H(s) = \frac{K}{(s+p_1)(s/p_2 + 1)}$ dengan $p_2 \ge 5 p_1$, aproksimasi orde satu adalah $H_{\text{dom}}(s) = \frac{K}{p_2(s+p_1)}$ (perhatikan $H_{\text{dom}}(0) = H(0)$!) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{20}{(s+1)(s+10)}$. Rasio kutub $= 10/1 = 10 \ge 5$. Hampiran kutub dominan: ganti $(s+10) \to 10$, sehingga $H_{\text{dom}}(s) = \frac{2}{s+1}$. Cek DC gain: $H(0) = 20/10 = 2 = H_{\text{dom}}(0)$. Latihan: reduksi $H(s) = \frac{50}{(s+10)(s^2+2s+5)}$ ke bentuk orde dua dan cek $H(0)$.</p>
  <h4>Batas Cakupan</h4><p>Hampiran hanya valid untuk respon waktu menengah-panjang dan tidak akurat tepat di dekat $t = 0^+$.</p>
  <h4>Keterkaitan</h4><p>Menggunakan Bab 10B-10C untuk menyederhanakan analisis sistem orde tinggi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghapus faktor $(s + 10)$ begitu saja tanpa menggantinya dengan konstanta $10$, sehingga penguatan DC melonjak $10$ kali lipat!</p>
  </details>

  <details>
  <summary><h3>E. Zero dan residu pecahan parsial di dekat kutub</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana jarak relatif sebuah zero terhadap kutub menentukan besar kecilnya bobot (residu) mode tersebut dalam respon waktu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah sebuah kutub berkoefisien besar atau kecil berdasarkan kedekatannya dengan zero di bidang-$s$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Residu $R_k = \lim_{s\to p_k} (s - p_k) H(s)$ sebagai perbandingan jarak dari zero terhadap jarak dari kutub lain; fenomena pasangan kutub-nol (dipole) yang hampir saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah zero $z$ berada sangat dekat ke kutub $p_k$, faktor $(p_k - z)$ pada pembilang membuat residu $R_k$ mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $H(s) = \frac{s + z}{(s + p_1)(s + p_2)}$: $R_1 = \frac{z - p_1}{p_2 - p_1}$ dan $R_2 = \frac{z - p_2}{p_1 - p_2}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $H(s) = \frac{s + 1{,}05}{(s+1)(s+5)}$, residu kutub lambat $-1$ adalah $R_1 = \frac{0{,}05}{4} = 0{,}0125$ (sangat kecil!), sedangkan $R_2 = \frac{-3{,}95}{-4} = 0{,}9875$. Jadi meskipun kutub $-1$ paling lambat, mode $e^{-t}$ hampir tak tampak! Latihan: hitung residu $R_1, R_2$ bila zero digeser ke $s = -10$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi residu real; sudut residu kutub kompleks hanya disinggung secara singkat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 10D agar pembaca tidak membabi buta mengabaikan pengaruh zero.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kutub paling lambat selalu mendominasi grafik tanpa memeriksa apakah ada zero yang hampir membatalkannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Sistem orde dua dan peredaman</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tuntas bentuk standar sistem orde dua, memetakan parameter $(\omega_n, \zeta)$ ke spesifikasi respon langkah ($t_r, t_p, M_p, t_s$), serta membahas perbandingan ketiga kasus peredaman secara kuantitatif.</p>

  <details>
  <summary><h3>A. Bentuk kanonik dan makna $(\omega_n, \zeta)$</h3></summary>

  <p><strong>Catatan:</strong> Membakukan setiap fungsi transfer orde dua tanpa zero ke dalam bentuk $H(s) = \frac{K \omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak penguatan DC $K$, frekuensi alami $\omega_n$, dan rasio redaman $\zeta$ dari sembarang fungsi transfer orde dua standar [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Koefisien standar $s^2 + 2\zeta\omega_n s + \omega_n^2$; perbandingan langsung dengan sistem mekanik ($\omega_n = \sqrt{k/m}, \zeta = c/(2\sqrt{mk})$) dan listrik RLC ($\omega_n = 1/\sqrt{LC}, \zeta = \frac{R}{2}\sqrt{C/L}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta $\zeta$ tak berdimensi menentukan bentuk respon; $\omega_n$ ($\text{rad/s}$) menskalakan sumbu waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = \frac{K \omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$, dengan $\omega_n = \sqrt{a_0/a_2}$ dan $\zeta = \frac{a_1}{2\sqrt{a_0 a_2}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{36}{2s^2 + 6s + 18} = \frac{18}{s^2 + 3s + 9}$. Di sini $\omega_n = \sqrt{9} = 3\text{ rad/s}$, $2\zeta(3) = 3 \implies \zeta = 0{,}5$, dan penguatan DC $K = 18/9 = 2$. Latihan: tentukan $K, \omega_n, \zeta$ dari $H(s) = \frac{50}{s^2 + 12s + 25}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penyebut orde dua kuadrat standar tanpa zero di pembilang.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konteks mekanik dan listrik Bab 2C-2D ke dalam satu bahasa universal.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\zeta = a_1 / (2 a_0)$ karena lupa mengambil akar kuadrat dari $a_0 a_2$.</p>
  </details>

  <details>
  <summary><h3>B. Waktu puncak $t_p$ dan persen overshoot $M_p$</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus eksak $t_p = \pi/\omega_d$ dan $M_p = 100 e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ dari turunan respon langkah teredam kurang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu puncak dan persen overshoot dari $\zeta$ dan $\omega_n$, serta membalik rumus untuk mencari $\zeta$ dari target $M_p$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Turunan $y_u'(t) = 0 \implies \sin(\omega_d t) = 0$; puncak pertama di $\omega_d t_p = \pi$; bukti bahwa $M_p$ hanya bergantung pada $\zeta$ (bebas dari $\omega_n$); angka patokan $\zeta = 0{,}707 \implies M_p \approx 4{,}3\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persen overshoot didefinisikan sebagai $M_p = \frac{y_u(t_p) - y_{ss}}{y_{ss}} \times 100\%$ untuk $0 < \zeta < 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$t_p = \frac{\pi}{\omega_d} = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}}$ dan $M_p = 100\exp\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $H(s) = \frac{18}{s^2+3s+9}$ ($\omega_n = 3, \zeta = 0{,}5$): $\omega_d = 3\sqrt{0{,}75} \approx 2{,}598\text{ rad/s}$, $t_p = \pi/2{,}598 \approx 1{,}209\text{ s}$, dan $M_p = 100 e^{-\pi(0{,}5)/\sqrt{0{,}75}} = 100 e^{-\pi/\sqrt{3}} \approx 16{,}3\%$. Latihan: cari $\zeta$ yang diperlukan agar $M_p = 10\%$.</p>
  <h4>Batas Cakupan</h4><p>Rumus eksak ini hanya berlaku untuk sistem orde dua standar tanpa zero dan tanpa tunda tambahan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan penurunan respon langkah Bab 4C menjadi metrik desain teknik siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $\omega_n$ ke dalam perhitungan $M_p$ atau menukar $\omega_d$ dengan $\omega_n$ pada rumus $t_p$.</p>
  </details>

  <details>
  <summary><h3>C. Waktu menetap $t_s$ dan waktu naik $t_r$</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan laju peluruhan $\alpha = \zeta\omega_n$ untuk menaksir waktu menetap $2\%$ ($4/\alpha$) dan $5\%$ ($3/\alpha$) serta waktu naik $0\%\to 100\%$ teredam kurang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran $t_s$ dan $t_r$ lalu mengevaluasi trade-off antara kecepatan respon dan redaman [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Kriteria pita toleransi $\pm 2\%$ ($t_s \approx 4/(\zeta\omega_n)$) dan $\pm 5\%$ ($t_s \approx 3/(\zeta\omega_n)$); waktu naik $0\to 100\%$: $t_r = (\pi - \theta)/\omega_d$; perbandingan dengan waktu naik $10\to 90\%$ untuk $\zeta \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu menetap $t_s$ adalah waktu terkecil setelah mana respon langkah selalu bertahan di dalam pita toleransi (mis. $\pm 2\%$) di sekitar nilai akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>$t_s(2\%) \approx \frac{4}{\zeta\omega_n}$, $t_s(5\%) \approx \frac{3}{\zeta\omega_n}$, dan $t_r(0\to 100\%) = \frac{\pi - \arccos\zeta}{\omega_d}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\omega_n = 3, \zeta = 0{,}5$: $\alpha = 1{,}5\text{ s}^{-1} \implies t_s(2\%) \approx 4/1{,}5 \approx 2{,}67\text{ s}$, $t_s(5\%) \approx 3/1{,}5 = 2{,}0\text{ s}$. Sudut $\theta = \arccos(0{,}5) = \pi/3$, sehingga $t_r = (2\pi/3)/2{,}598 \approx 0{,}806\text{ s}$. Latihan: hitung $t_s(2\%)$ dan $t_p$ untuk $\omega_n = 4, \zeta = 0{,}7$.</p>
  <h4>Batas Cakupan</h4><p>Nilai $t_s \approx 4/(\zeta\omega_n)$ adalah taksiran berbasis selubung eksponensial, bukan solusi persamaan transendental eksak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11B dan menjadi acuan langsung pada kajian kasus aktuator Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\zeta = 0{,}707$ selalu memberi $t_s$ paling kecil tanpa mempertimbangkan nilai $\omega_n$.</p>
  </details>

  <details>
  <summary><h3>D. Efek perubahan $\zeta$ pada $\omega_n$ tetap</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara sistematis kurva respon langkah saat $\zeta$ dinaikkan dari $0$, $0{,}2$, $0{,}5$, $0{,}707$, $1{,}0$, hingga $2{,}0$ dengan $\omega_n$ dijaga konstan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan kecepatan awal, overshoot, dan osilasi di setiap rentang $\zeta$ serta memilih nilai redaman optimum [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Rangkuman sifat $\zeta = 0$ (osilasi abadi, $M_p = 100\%$); $0 < \zeta < 0{,}5$ (berayun keras); $\zeta = 0{,}707$ (optimal kompromi cepat-mulus, $M_p = 4{,}3\%$); $\zeta = 1$ (kritis, tercepat tanpa overshoot); $\zeta > 1$ (lamban).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\omega_n$ tetap, kutub bergerak sepanjang setengah lingkaran berjari-jari $\omega_n$ saat $\zeta$ naik dari $0$ ke $1$, lalu terpisah di sumbu real negatif saat $\zeta > 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi nilai ekstrem: $\zeta = 0 \implies M_p = 100\%$; $\zeta = 0{,}5 \implies M_p = 16{,}3\%$; $\zeta = 1/\sqrt{2} \implies M_p = 4{,}32\%$; $\zeta \ge 1 \implies M_p = 0\%$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\omega_n = 1\text{ rad/s}$, perbandingan waktu menetap: $\zeta = 0{,}2$ butuh $\approx 20\text{ s}$ (berayun lama), $\zeta = 0{,}7$ butuh $\approx 5{,}7\text{ s}$ (paling seimbang), $\zeta = 1$ mencapai $98\%$ di $t \approx 5{,}8\text{ s}$, sedangkan $\zeta = 2$ (akar $-0{,}268, -3{,}732$) butuh $\approx 15\text{ s}$ karena kutub lambatnya! Latihan: hitung akar dan $t_s$ untuk $\zeta = 1{,}5, \omega_n = 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem dengan gesekan kering (Coulomb) atau redaman nonlinier.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh metrik Bab 11A-11C ke dalam satu gambaran desain.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar redaman $\zeta$ melebihi $1$ akan membuat sistem semakin cepat tenang (justru memperlambat karena kutub bergerak kembali mendekati sumbu imajiner).</p>
  </details>

  <details>
  <summary><h3>E. Perancangan mundur parameter sistem dari spesifikasi waktu</h3></summary>

  <p><strong>Catatan:</strong> Menentukan wilayah yang diizinkan bagi kutub $s = -\alpha \pm i\omega_d$ dari dua batasan desain seperti $M_p \le M_{\max}$ dan $t_s \le t_{\max}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan syarat performa waktu menjadi ketidaksamaan pada $\zeta$, $\omega_n$, dan parameter fisik $(R, L, C)$ atau $(c, k)$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Translasi $M_p \le M_{\max} \implies \zeta \ge \zeta_{\min}$; translasi $t_s \le t_{\max} \implies \zeta\omega_n \ge 4/t_{\max}$; translasi $t_p \le t_{\max} \implies \omega_d \ge \pi/t_{\max}$; pemecahan parameter fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas minimum rasio redaman dihitung dari $\zeta_{\min} = \frac{-\ln(M_{\max}/100)}{\sqrt{\pi^2 + [\ln(M_{\max}/100)]^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat gabungan pada bidang-$s$: $\alpha \ge 4/t_{s,\max}$ dan $\zeta \ge \zeta_{\min}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rancang rangkaian RLC ($L = 1\text{ H}$) agar $M_p \le 16{,}3\%$ ($\zeta \ge 0{,}5$) dan $t_s(2\%) \le 2\text{ s}$ ($\alpha \ge 2$). Pilih $\alpha = R/(2L) = 2 \implies R = 4\,\Omega$. Dengan $\zeta = 0{,}5 = \alpha/\omega_n$, diperoleh $\omega_n = 4 \implies 1/(LC) = 16 \implies C = 1/16 = 0{,}0625\text{ F}$. Latihan: hitung ulang $R$ dan $C$ jika dituntut $t_s \le 1\text{ s}$ dan $\zeta = 0{,}707$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua parameter fisik linier sederhana; optimasi multi-objektif otomatis di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan penerapan rekayasa mundur (inverse design) yang langsung dipakai di kajian kasus aktuator Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan syarat $t_s$ memakai $\omega_n$ saja alih-alih hasil kali $\zeta\omega_n$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel pasangan fungsi transfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengompilasi referensi cepat pasangan $(H(s), h(t), y_u(t))$, sifat aljabar konvolusi, serta rumus metrik orde dua dalam satu tempat yang seragam.</p>

  <details>
  <summary><h3>A. Tabel $(H(s), h(t), y_u(t))$ untuk blok sistem dasar</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan padanan lengkap tiga kolom antara fungsi transfer $H(s)$, respon impuls $h(t)$, dan respon langkah $y_u(t)$ bagi blok paling sering dipakai.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari langsung respon impuls dan langkah dari blok penguatan, integrator, diferensiator terbatas, dan orde satu tanpa menghitung pecahan parsial [S1, S2, S4].</p>
  <h4>Poin bahasan</h4><p>Penguatan murni $K$; tunda $e^{-Ts}$; integrator $1/s$; orde satu $K/(\tau s + 1)$; orde satu dengan zero $(s+z)/(s+p)$; pasangan high-pass $s/(s+p)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh entri berlaku untuk $t \ge 0$ (atau $0^-$ jika memuat $\delta(t)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan inti: (1) $K \to K\delta(t) \to K u_0(t)$; (2) $\frac{1}{s} \to u_0(t) \to t$; (3) $\frac{K}{\tau s+1} \to \frac{K}{\tau}e^{-t/\tau} \to K(1-e^{-t/\tau})$; (4) $\frac{s}{s+p} \to \delta(t)-pe^{-pt} \to e^{-pt}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemakaian cepat: pada $H(s) = \frac{5}{0{,}2s+1}$, baca $K=5, \tau=0{,}2$, langsung tulis $h(t) = 25e^{-5t}$ dan $y_u(t) = 5(1 - e^{-5t})$. Latihan: baca $h(t)$ dan $y_u(t)$ dari $H(s) = \frac{3s}{s+4}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada blok orde $\le 1$; blok orde dua dirangkum di Bab 12B.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 3 dan Bab 4 menjadi tabel kerja cepat.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara baris $\frac{1}{s+p}$ dan baris $\frac{p}{s+p}$ sehingga penguatan DC salah faktor $p$.</p>
  </details>

  <details>
  <summary><h3>B. Tabel $(H(s), h(t), y_u(t))$ sistem orde dua</h3></summary>

  <p><strong>Catatan:</strong> Merangkum respon impuls dan langkah untuk sistem orde dua murni pada ketiga kasus akar plus osilator tak teredam.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih entri yang tepat dari nilai $\zeta$ dan $\omega_n$ serta memeriksa hubungan $h = y_u'$ secara instan [S2, S3, S4].</p>
  <h4>Poin bahasan</h4><p>Kasus tak teredam ($\omega_n^2/(s^2+\omega_n^2)$); teredam kurang ($0<\zeta<1$); teredam kritis ($\omega_n^2/(s+\omega_n)^2$); teredam lebih ($ab/[(s+a)(s+b)]$).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri memiliki penguatan DC bernilai $1$ (dikalikan $K$ bila $H(0) = K$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kasus teredam lebih $H(s) = \frac{ab}{(s+a)(s+b)}$ ($a \ne b$): $h(t) = \frac{ab}{b-a}(e^{-at}-e^{-bt})$ dan $y_u(t) = 1 - \frac{b e^{-at} - a e^{-bt}}{b - a}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji cepat $a=1, b=3$: $h(t) = \frac{3}{2}(e^{-t}-e^{-3t})$ dan $y_u(t) = 1 - \frac{3e^{-t}-e^{-3t}}{2}$. Cek turunan: $y_u'(t) = -\frac{-3e^{-t}+3e^{-3t}}{2} = \frac{3}{2}(e^{-t}-e^{-3t}) = h(t)$. Latihan: verifikasi turunan $y_u'(t) = h(t)$ untuk kasus kritis $H(s) = \frac{a^2}{(s+a)^2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan orde dua dengan zero; gunakan kombinasi linier dari Bab 4D.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3C, Bab 4C, dan Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $a$ dan $b$ pada pembilang pecahan kedua di rumus $y_u(t)$ teredam lebih.</p>
  </details>

  <details>
  <summary><h3>C. Daftar sifat aljabar konvolusi dan pasangan kunci</h3></summary>

  <p><strong>Catatan:</strong> Mengumpulkan seluruh identitas konvolusi paling berguna ($f*g$, $f*\delta$, $f*1$, $e^{at}*e^{bt}$, $t^m*t^n$, $\sin*\sin$, $\sin*\cos$) dalam satu daftar referensi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan konvolusi baku saat mengerjakan persamaan Volterra maupun respon masukan [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Sifat dasar (komutatif, asosiatif, distributif, tunda, turunan); enam pasangan analitik terverifikasi untuk domain $t \ge 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat turunan konvolusi: bila $f(0) = 0$, maka $(f * g)' = f' * g$; secara umum $(f * g)' = f(0)g(t) + (f' * g)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan kunci: (1) $(1 * f) = \int_0^t f(\tau)\,d\tau$; (2) $(e^{at}*e^{bt}) = \frac{e^{at}-e^{bt}}{a-b}$ ($a \ne b$); (3) $(t^m*t^n) = \frac{m!n!}{(m+n+1)!}t^{m+n+1}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turunan dari $(e^{-t} * \sin t)$ dihitung tanpa integral: $f(0)g(t) + (f' * g) = \sin t - (e^{-t} * \sin t)$. Latihan: buktikan $(t * \cos t) = 1 - \cos t$ memakai sifat $(1 * f)$ atau integral langsung.</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada fungsi kausal untuk $t \ge 0$.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6 dan Bab 7 sebagai pegangan latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $(f * g)' = f' * g'$ (keliru karena meniru perkalian biasa).</p>
  </details>

  <details>
  <summary><h3>D. Rumus reduksi diagram blok dan metrik orde dua</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan rumus koneksi seri, paralel, umpan balik, serta keempat rumus metrik transien orde dua ($t_p, M_p, t_s, t_r$) dalam satu ringkasan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek cepat nilai parameter desain saat menyelesaikan soal cerita dan kajian kasus Bab 16-18 [S3].</p>
  <h4>Poin bahasan</h4><p>Koneksi seri/paralel/umpan balik negatif/positif; rumus $H(0)$ dan nilai awal $h(0^+)$; rumus $t_p, M_p, t_s(2\%), t_s(5\%), t_r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik negatif memakai penyebut $1 + G H$, sedangkan umpan balik positif memakai penyebut $1 - G H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Umpan balik: $H_{\text{cl}} = \frac{G}{1 \pm GH}$; metrik: $t_p = \pi/\omega_d$, $M_p = 100 e^{-\pi\zeta/\sqrt{1-\zeta^2}}$, $t_s(2\%) \approx 4/(\zeta\omega_n)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh cek cepat: untuk $\zeta = 0{,}6, \omega_n = 5$: $\alpha = 3, \omega_d = 4$, langsung terbaca $t_s(2\%) \approx 1{,}33\text{ s}$, $t_p = \pi/4 \approx 0{,}785\text{ s}$, $M_p = 100 e^{-3\pi/4} \approx 9{,}48\%$. Latihan: hitung seluruh metrik untuk $\zeta = 0{,}8, \omega_n = 10$.</p>
  <h4>Batas Cakupan</h4><p>Metrik transien hanya eksak untuk orde dua standar tanpa zero.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 1C dan Bab 11B-11C ke perhitungan praktis Bab 14, 16, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda minus pada penyebut $1 + GH$ saat menyederhanakan loop umpan balik negatif.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa konsistensi tabel sebelum dipakai</h3></summary>

  <p><strong>Catatan:</strong> Memberikan empat uji cepat (uji $t=0^+$, uji $t\to\infty$, uji $h = y_u'$, dan uji dimensi) untuk memvalidasi pasangan $(H, h, y_u)$ apa pun.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kebenaran setiap rumus tabel atau hasil invers mandiri sebelum melangkah ke interpretasi [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Uji 1: $y_u(0^+) = \lim_{s\to\infty} H(s)$; Uji 2: $y_u(\infty) = H(0)$ (bila stabil); Uji 3: $h(t) = y_u'(t)$; Uji 4: $[H] = [y]/[x]$ dan $[h] = [H]/\text{s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat uji berlaku serentak untuk setiap pasangan sistem LTI kausal stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek integritas wajib: $\lim_{s\to\infty} H(s) = y_u(0^+)$ dan $\lim_{s\to\infty} s H(s) = h(0^+)$ (bila $H$ strictly proper) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji $H(s) = \frac{2s+6}{s^2+3s+2}$, $y_u(t) = 3 - 4e^{-t} + e^{-2t}$: (1) $y_u(0^+) = 0 = \lim H(s)$; (2) $y_u(\infty) = 3 = 6/2 = H(0)$; (3) $h(t) = y_u'(t) = 4e^{-t} - 2e^{-2t}$, cek $h(0^+) = 2 = \lim s H(s)$ (lulus semua!). Latihan: deteksi kesalahan pada kandidat palsu $y_u(t) = 2 - e^{-t} - e^{-2t}$ untuk $H(s) = \frac{4}{(s+1)(s+2)}$.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai saringan verifikasi cepat sebelum katalog kesalahan umum Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebagai protokol penjaminan mutu seluruh perhitungan di Bab 14-18.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji $y_u(0^+)$ sehingga kesalahan satu tanda minus pada suku eksponensial lolos tanpa terdeteksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum fungsi transfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit lima sumber kesalahan paling sering dalam penggunaan fungsi transfer, konvolusi, dan analisis kutub, beserta contoh salah dan cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Mengabaikan syarat awal nol saat membentuk $H(s)$</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekeliruan memasukkan nilai $y(0), y'(0)$ ke dalam nisbah $Y(s)/X(s)$ dan menyebutnya sebagai fungsi transfer.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan respon masukan-nol dari definisi $H(s)$ dan memperbaiki perhitungan keluaran sistem dengan syarat awal tak nol [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Contoh salah: $y'+y = x, y(0)=2, x=u_0 \implies H(s) = (2s+1)/(s+1)$; bentuk benar $H(s) = 1/(s+1)$ ditambah $Y_{zi} = 2/(s+1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi transfer $H(s)$ adalah properti intrinsik sistem yang mutlak bebas dari kondisi awal maupun bentuk masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Benar: $Y(s) = \frac{Q(s)}{P(s)} + H(s) X(s)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaiki pernyataan bahwa $H(s) = \frac{s+2}{s+3}$ untuk $y' + 3y = 2x$ dengan $y(0)=1$. Nilai sebenarnya: $H(s) = \frac{2}{s+3}$, dan jika $x(t) = 5u_0(t)$ maka $Y(s) = \frac{1}{s+3} + \frac{10}{s(s+3)}$. Latihan: temukan kesalahan serupa pada $y'' + y = x$ dengan $y(0)=0, y'(0)=4$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan definisi $H(s)$; kesalahan konvolusi diulas di Bab 13B.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 1A-1B dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $Y(s)/X(s)$ pada satu contoh soal bersyarat awal tak nol lalu menggunakannya kembali untuk masukan baru.</p>
  </details>

  <details>
  <summary><h3>B. Menyamakan konvolusi dengan perkalian biasa</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cacat $\mathcal{L}\{f g\} = F(s) G(s)$ dan kesalahan menganggap $(f * g)(t) = f(t)g(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kekeliruan perkalian ranah waktu/frekuensi lewat uji contoh sederhana dan menggantinya dengan integral konvolusi [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Bukti tandingan cepat $f = 1, g = 1$: $f \cdot g = 1$ (transformasi $1/s$), sedangkan $F \cdot G = 1/s^2$ (invers $t = 1 * 1$); kesalahan melupakan pergeseran $(t - \tau)$ di dalam integral.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian di domain $s$ selalu berkorespondensi dengan integral konvolusi di domain $t$, tidak pernah perkalian titik-demi-titik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Benar: $\mathcal{L}^{-1}\{F(s) G(s)\} = \int_0^t f(\tau) g(t-\tau)\,d\tau$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\mathcal{L}^{-1}\{\frac{1}{(s+1)^2}\}$, jawaban salah $e^{-t} \cdot e^{-t} = e^{-2t}$; jawaban benar $(e^{-t} * e^{-t}) = t e^{-t}$. Cek di $t=0$: nilai salah $1$, nilai benar $0$. Latihan: beri contoh tandingan untuk membantah klaim $\mathcal{L}\{t \sin t\} = \frac{1}{s^2} \cdot \frac{1}{s^2+1}$.</p>
  <h4>Batas Cakupan</h4><p>Catatan: sifat perkalian waktu $f(t)g(t)$ hanya sederhana bila salah satunya $t^n$ atau $e^{at}$ (sifat Buku 13).</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 6 sampai Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sifat linearitas seolah-olah berlaku pula bagi perkalian dua fungsi waktu.</p>
  </details>

  <details>
  <summary><h3>C. Salah batas integrasi pada konvolusi fungsi terpotong</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi cacat tidak memotong selang $[0, t]$ saat salah satu fungsi berupa pulsa persegi atau fungsi bertunda $u_c(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi nilai palsu yang tidak kembali ke bentuk benar saat $t$ melewati batas lebar pulsa $w$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Contoh salah: $(e^{-t} * [u_0-u_2])(t) = \int_0^t e^{-\tau}\,d\tau$ untuk semua $t$; seharusnya untuk $t \ge 2$ batas atas terkunci di $\tau = 2$ (atau batas bawah $t - 2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $(f * g)(t) = \int_0^t f(t-\tau) g(\tau)\,d\tau$, bila $g(\tau) = 0$ untuk $\tau > w$, maka batas atas menjadi $\min(t, w)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $g(t) = u_0(t) - u_w(t)$: $(f * g)(t) = \int_0^{\min(t, w)} f(t - \tau)\,d\tau$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung $(e^{-t} * [u_0 - u_2])$ di $t = 4$. Jika salah memakai batas $[0, 4]$, hasilnya $1 - e^{-4} \approx 0{,}982$. Nilai benar memakai batas $[0, 2]$: $\int_0^2 e^{-(4-\tau)}\,d\tau = e^{-2} - e^{-4} \approx 0{,}117$ (kecil karena pulsa sudah mati sejak $t=2$!). Latihan: temukan kesalahan batas untuk konvolusi $(1 * [u_1 - u_3])$ di $t = 5$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan batas integrasi di domain waktu.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 7D dan Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti batas bawah atau atas dengan nilai $\max$/$\min$ sehingga integral mencakup wilayah nol sebagai bukan nol.</p>
  </details>

  <details>
  <summary><h3>D. Salah menafsirkan stabilitas dari kutub dan pembatalan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekeliruan menyebut kutub di sumbu imajiner stabil BIBO, atau mengabaikan bahaya pembatalan kutub-nol tak stabil.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan stabilitas BIBO ($H$ tereduksi) dari stabilitas internal (semua akar $A(s)$ sebelum pembatalan) [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pembatalan $(s - 1)/(s - 1)$ yang menyembunyikan mode $e^{+t}$ dari keluaran masukan-nol; kutub tunggal di $s = 0$ (integrator) vs. kutub berulang di $\pm i\omega$; salah baca tanda $s + 2$ sebagai kutub $+2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem yang membatalkan kutub ORHP ($\operatorname{Re}(p) > 0$) dengan zero ORHP mungkin tampak stabil BIBO dari $H(s)$ tereduksi, namun tetap <strong>tak stabil secara internal</strong>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu akar $A(s) = 0$ sebelum melakukan pembatalan faktor $(s - r)$ untuk menilai stabilitas internal [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $H(s) = \frac{s - 2}{(s - 2)(s + 3)}$, setelah dicoret menjadi $\frac{1}{s+3}$ (tampak stabil BIBO), namun apabila ada syarat awal tak nol atau derau internal, mode $e^{+2t}$ akan meledak. Latihan: jelaskan mengapa $H(s) = \frac{1}{s}$ tidak stabil BIBO meskipun tidak ada kutub di $\operatorname{Re}(s) > 0$.</p>
  <h4>Batas Cakupan</h4><p>Analisis kontrol stabilitas internal (observabilitas/keterkontrolan) mendalam berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 2B dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menulis kutub $H(s) = \frac{1}{s + 5}$ berada di $s = +5$ karena tidak menyelesaikan persamaan $s + 5 = 0$.</p>
  </details>

  <details>
  <summary><h3>E. Salah memakai rumus orde dua pada sistem ada zero/orde tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kesalahan menerapkan langsung $M_p = 100 e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ pada sistem orde dua yang memiliki zero dekat atau orde tiga dengan kutub lambat.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa syarat validitas rumus metrik orde dua sebelum memakainya [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Contoh sistem dengan zero dekat $s = -1$: overshoot aktual bisa jauh melampaui rumus $M_p$ standar; contoh sistem orde tiga dengan rasio kutub $< 5$ yang membuat respon lebih lamban dari $t_s = 4/(\zeta\omega_n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus tertutup $t_p, M_p, t_s$ di Bab 11 hanya eksak untuk $H(s) = \frac{K\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ tanpa zero dan tanpa kutub tambahan dekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist validitas: (1) apakah penyebut tepat berderajat $2$ (atau ada kutub dominan dengan rasio $\ge 5$)? (2) apakah pembilang konstan (tanpa zero)? (3) apakah $0 < \zeta < 1$? [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{2(s+1)}{s^2+2s+2}$ memiliki $\zeta = 0{,}707$, sehingga rumus naif memberi $M_p = 4{,}3\%$. Padahal nilai aktual $y_u(t) = 1 - e^{-t}(\cos t - \sin t)$ mencapai puncak $1 + e^{-\pi/2} \approx 1{,}208$ ($20{,}8\%$ overshoot, hampir $5\times$ lebih besar!). Latihan: cek syarat validitas untuk $H(s) = \frac{10}{(s+1)(s^2+2s+10)}$.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok teori dan audit diri (Bab 1-13) sebelum paket latihan (Bab 14-15).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengawal utama bagi Bab 10D, Bab 11, dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus $M_p$ dan menerapkannya pada sembarang sistem tanpa memeriksa keberadaan zero di pembilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan fungsi transfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi paket latihan terstruktur tentang penyusunan fungsi transfer dari ODE/sistem fisik, diagram blok, respon impuls, respon langkah, dan analisis kutub-metrik orde dua.</p>

  <details>
  <summary><h3>A. Paket menyusun fungsi transfer dari ODE dan sistem fisik</h3></summary>

  <p><strong>Catatan:</strong> Latihan menurunkan $H(s)$, pole, zero, $H(0)$, dan satuan dari persamaan diferensial, rangkaian RLC, serta pegas-peredam.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $H(s)$ dengan tepat dari deskripsi matematis maupun fisis dan memeriksa dimensi serta penguatan DC-nya [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Soal ODE dengan turunan masukan; soal pegas-massa-peredam (posisi & kecepatan); soal pembagi tegangan RC/RL/RLC; soal tunda transportasi pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib menyebutkan semua asumsi (syarat awal nol, satuan SI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $H(s) = B(s)/A(s)$ atau pembagi tegangan $Z_{\text{out}}(s)/Z_{\text{total}}(s)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: rangkaian RL seri ($R = 4\,\Omega, L = 2\text{ H}$) dengan keluaran tegangan resistor $V_R$. $H(s) = \frac{4}{2s+4} = \frac{2}{s+2}$, $H(0) = 1$ (DC lewat mulus!), pole di $s = -2$, satuan tak berdimensi ($\text{V/V}$). Latihan lanjutan: (1) $y'' + 6y' + 8y = 4x' + 16x$; (2) RLC seri dengan keluaran tegangan induktor $V_L$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem SISO satu loop.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembagian koefisien tertinggi sehingga salah membaca pole atau penguatan DC.</p>
  </details>

  <details>
  <summary><h3>B. Paket penyederhanaan diagram blok</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyederhanakan rangkaian blok seri, paralel, dan loop umpan balik bertingkat menjadi satu fungsi transfer tunggal $H_{\text{eq}}(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan reduksi bertahap dari loop terdalam ke luar tanpa kesalahan aljabar pecahan [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Seri-paralel gabungan; umpan balik negatif dengan $H(s) \ne 1$; loop bersarang dua tingkat; cek kestabilan loop tertutup terhadap penguatan $K$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sederhanakan selalu loop terdalam terlebih dulu sebelum menggabungkannya dengan blok seri di luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Loop negatif: $\frac{G(s)}{1 + G(s)H(s)}$; loop paralel: $G_1(s) + G_2(s)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $G(s) = \frac{K}{s(s+2)}$ dalam loop umpan balik negatif satuan ($H(s)=1$). $H_{\text{cl}}(s) = \frac{K}{s^2+2s+K}$. Perhatikan untuk $K > 0$, seluruh kutub di OLHP (stabil!), dan untuk $K = 1$ sistem teredam kritis. Latihan lanjutan: cari $H_{\text{cl}}(s)$ bila sensornya $H(s) = \frac{1}{s+4}$ dan $G(s) = \frac{8}{s+1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aturan sinyal aliran Mason yang kompleks.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 1C dan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlahkan pecahan saat menyederhanakan $1 + G(s)H(s)$ sehingga kehilangan faktor penyebut di pembilang akhir.</p>
  </details>

  <details>
  <summary><h3>C. Paket respon impuls $h(t)$ dan respon langkah $y_u(t)$</h3></summary>

  <p><strong>Catatan:</strong> Latihan menurunkan keduanya dari $H(s)$ serta saling menurunkan/mengintegralkan satu dari yang lain.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi timbal balik antara $H(s)$, $h(t)$, dan $y_u(t)$ dan menjalankan keempat uji konsistensi Bab 12E [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Orde satu; orde dua ketiga rezim; fungsi transfer proper (dengan $\delta(t)$); identifikasi $H(s)$ dari data respon langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh jawaban wajib menyertakan uji $h(t) = y_u'(t)$ dan $y_u(\infty) = H(0)$ (bila stabil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan tabel Bab 12A-12B dan cek $y_u(0^+)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $H(s) = \frac{4}{s^2+4s+4} = \frac{4}{(s+2)^2}$. Maka $h(t) = 4 t e^{-2t}$ dan $y_u(t) = 1 - e^{-2t}(1 + 2t)$. Uji: $y_u'(t) = 2e^{-2t}(1+2t) - 2e^{-2t} = 4t e^{-2t} = h(t)$ (cocok!), $y_u(\infty) = 1 = H(0)$. Latihan lanjutan: (1) $H(s) = \frac{2s+1}{s+3}$; (2) cari $H(s)$ bila $y_u(t) = 4(1 - e^{-5t})$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada respon dasar tanpa input sembarang.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 3, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa $y_u(0^+) = 0$ untuk fungsi transfer strictly proper.</p>
  </details>

  <details>
  <summary><h3>D. Paket analisis kutub, kestabilan, dan dominasi</h3></summary>

  <p><strong>Catatan:</strong> Latihan memetakan lokasi kutub pada bidang-$s$, mengklasifikasi kestabilan BIBO, dan mereduksi sistem orde tiga ke orde satu/dua.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kestabilan, menghitung $\omega_n, \zeta$ dari koordinat kutub, serta menerapkan reduksi kutub dominan sambil menjaga $H(0)$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Klasifikasi lima fungsi transfer (stabil, marginal, tak stabil, pembatalan); pembacaan bidang-$s$; reduksi orde tiga dengan rasio $\ge 5$; identifikasi dipole pole-zero.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembatalan faktor $(s-a)$ diwajibkan ditandai sebagai risiko kestabilan internal jika $a \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada reduksi $H(s) = \frac{K}{(s+p_1)(s+p_2)}$ dengan $p_2 \ge 5p_1$, hasil adalah $H_{\text{red}}(s) = \frac{K/p_2}{s+p_1}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $H(s) = \frac{120}{(s+12)(s^2+2s+10)}$. Kutub: $-12$ dan $-1 \pm 3i$. Rasio bagian real $12/1 = 12 \ge 5$. Reduksi: $H_{\text{dom}}(s) = \frac{10}{s^2+2s+10}$. Cek DC gain: keduanya $1$. Latihan lanjutan: hitung $\omega_n, \zeta, \omega_d$ dan klasifikasi kestabilan untuk $H(s) = \frac{2s+1}{(s^2+6s+25)(s+20)}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta plot bidang-$s$ grafis; cukup daftar koordinat dan klasifikasi.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji pembatalan faktor ketika pembilang dan penyebut memiliki akar kembar di sumbu kanan.</p>
  </details>

  <details>
  <summary><h3>E. Paket metrik transien dan perancangan mundur orde dua</h3></summary>

  <p><strong>Catatan:</strong> Latihan menghitung $t_p, M_p, t_s, t_r$ serta menentukan parameter fisik $(m, c, k)$ atau $(R, L, C)$ dari spesifikasi waktu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu bolak-balik antara parameter fungsi transfer dan metrik performa waktu dengan akurasi numerik yang baik [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Hitung keempat metrik dari $H(s)$ diberikan; cari $\zeta$ dari target $M_p = 5\%, 10\%, 20\%$; rancang nilai redaman $c$ agar $M_p \le 10\%$ dan $t_s \le 4\text{ s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan validitas bahwa sistem berupa orde dua standar tanpa zero sebelum menerapkan rumus tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\zeta = \frac{-\ln(M_p/100)}{\sqrt{\pi^2 + [\ln(M_p/100)]^2}}$ dan $t_s(2\%) \approx 4/(\zeta\omega_n)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: tentukan $\zeta$ untuk $M_p = 5\%$. $\ln(0{,}05) \approx -2{,}9957$, maka $\zeta = \frac{2{,}9957}{\sqrt{9{,}8696 + 8{,}9744}} = \frac{2{,}9957}{4{,}3410} \approx 0{,}690$. Jika dituntut $t_s(2\%) = 2\text{ s}$, maka $\omega_n = \frac{4}{2 \times 0{,}690} \approx 2{,}90\text{ rad/s}$. Latihan lanjutan: hitung ulang untuk target $M_p = 15\%$ dan $t_p = 1\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan analitik orde dua murni.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $M_p$ dalam persen dengan $100$ sebelum menghitung logaritma natural $\ln(M_p/100)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan konvolusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji keterampilan menghitung konvolusi secara langsung, memanfaatkan Teorema Konvolusi lewat Laplace, menyelesaikan persamaan integral Volterra/integro-diferensial, dan menuliskan respon masukan sembarang.</p>

  <details>
  <summary><h3>A. Paket konvolusi langsung pasangan fungsi mulus</h3></summary>

  <p><strong>Catatan:</strong> Latihan mengevaluasi integral $\int_0^t f(\tau) g(t-\tau)\,d\tau$ secara langsung untuk eksponensial, polinomial, dan trigonometri.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi integral konvolusi analitik tanpa salah tanda dan memverifikasinya di $t = 0$ serta via Laplace [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Soal $(e^{-at} * e^{-bt})$; soal $(e^{-at} * e^{-at})$; soal $(t * e^{2t})$; soal $(\sin 2t * \cos 2t)$; soal $(t^2 * t^3)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib mengecek hasil dengan nilai batas $(f * g)(0) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan komutativitas untuk memilih faktor paling sederhana yang digeser ke $(t - \tau)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: hitung $(1 * \sin 3t) = \int_0^t \sin(3\tau)\,d\tau = \frac{1}{3}(1 - \cos 3t)$. Cek di $t=0$: $0$; cek via Laplace: $\frac{3}{s(s^2+9)} = \frac{1}{3}(\frac{1}{s}-\frac{s}{s^2+9})$. Latihan lanjutan: (1) $(e^{t} * e^{-2t})$; (2) $(t * \sin t)$; (3) $(\sin t * \sin 2t)$.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup fungsi terpotong (lihat Bab 15B).</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 7A-7C.</p>
  <h4>Kesalahan umum</h4><p>Tidak mengevaluasi batas bawah $\tau = 0$ pada integral fungsi eksponensial atau cosinus.</p>
  </details>

  <details>
  <summary><h3>B. Paket konvolusi fungsi terpotong dan pulsa</h3></summary>

  <p><strong>Catatan:</strong> Latihan memecah selang integrasi untuk konvolusi pulsa persegi, pulsa segitiga, dan eksponensial berinput pulsa.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel irisan selang yang tepat dan memverifikasi kontinuitas hasil di setiap simpul batas [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Pulsa sama lebar; pulsa beda lebar; konvolusi $e^{-t}$ dengan pulsa $[0, 1)$; konvolusi $u_2(t)$ dengan $t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hasil wajib ditulis dalam bentuk sepotong untuk seluruh wilayah $t \ge 0$ dan diuji kontinuitasnya di setiap titik batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas integrasi aktif adalah $[\max(a, t-d), \min(b, t-c)]$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: hitung $(e^{-t} * [u_0 - u_1])$. Untuk $0 \le t < 1$: $\int_0^t e^{-(t-\tau)}\,d\tau = 1 - e^{-t}$. Untuk $t \ge 1$: $\int_0^1 e^{-(t-\tau)}\,d\tau = e^{1-t} - e^{-t} = (e - 1)e^{-t}$. Cek di $t=1$: kiri $1 - e^{-1}$, kanan $1 - e^{-1}$ (kontinu!). Latihan lanjutan: hitung $(t * [u_0 - u_2])$ untuk semua $t \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan maksimum dua segmen per fungsi.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 7D-7E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ekspresi integral $[0, t]$ tetap berlaku setelah $t$ melewati lebar pulsa $w$.</p>
  </details>

  <details>
  <summary><h3>C. Paket invers transformasi memakai Teorema Konvolusi</h3></summary>

  <p><strong>Catatan:</strong> Latihan memfaktorkan $F(s)G(s)$ yang rumit di domain frekuensi dan menginversnya melalui integral konvolusi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pemfaktoran terbaik lalu menuntaskan integral konvolusi untuk menemukan inversnya [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Soal $\frac{1}{s(s^2+a^2)}$; soal $\frac{1}{(s^2+a^2)^2}$; soal $\frac{1}{(s+1)^2(s+2)}$; soal $\frac{s}{(s^2+4)^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan minimal satu hasil invers dengan metode pecahan parsial Buku 13 sebagai verifikasi silang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\mathcal{L}^{-1}\{F(s)G(s)\} = (f * g)(t)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: invers dari $\frac{1}{s^2(s+1)}$. Faktorkan $\frac{1}{s^2} \cdot \frac{1}{s+1}$, sehingga $f(t)=t, g(t)=e^{-t}$. Integral: $\int_0^t (t-\tau)e^{-\tau}\,d\tau = t(1-e^{-t}) - (1 - e^{-t} - t e^{-t}) = t - 1 + e^{-t}$. Cek di $t=0$: $0$. Latihan lanjutan: cari invers dari $\frac{1}{(s^2+4)^2}$ dan $\frac{s}{(s^2+1)^2}$ via konvolusi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada invers aljabar rasional tanpa konteks Volterra.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 6D dan Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih pemfaktoran sehingga justru menciptakan integral yang lebih rumit dari pecahan parsialnya.</p>
  </details>

  <details>
  <summary><h3>D. Paket persamaan integral Volterra dan integro-diferensial</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan persamaan Volterra jenis pertama, jenis kedua, dan persamaan rangkaian integro-diferensial langsung lewat Laplace.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah integral konvolusi menjadi $K(s)Y(s)$, menyelesaikan $Y(s)$, dan memverifikasi solusi dengan substitusi kembali [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Volterra jenis kedua $y = g + k * y$; Volterra jenis pertama $k * y = g$; integro-diferensial $y' + ay + b\int y = g$ dengan syarat awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh hasil wajib diuji nilai batas $y(0)$ terhadap persamaan asalnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi: $y + k*y = g \implies Y(s) = \frac{G(s)}{1 + K(s)}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $y(t) = 1 + 2\int_0^t e^{-\tau} y(t-\tau)\,d\tau$. Transformasi: $Y(s) = \frac{1}{s} + \frac{2}{s+1}Y(s) \implies \frac{s-1}{s+1}Y(s) = \frac{1}{s} \implies Y(s) = \frac{s+1}{s(s-1)} = -\frac{1}{s} + \frac{2}{s-1}$. Solusi: $y(t) = 2e^t - 1$. Cek $y(0) = 1$ (cocok!). Latihan lanjutan: (1) $y(t) + \int_0^t (t-\tau)y(\tau)\,d\tau = t$; (2) $y' + 4y + 3\int_0^t y = 2u_0(t)$, $y(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kernel diferensi konvolusi linier.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 8B-8C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah tanda minus saat memindahkan suku $K(s)Y(s)$ ke ruas kiri.</p>
  </details>

  <details>
  <summary><h3>E. Paket respon masukan sembarang (Duhamel)</h3></summary>

  <p><strong>Catatan:</strong> Latihan menulis rumus integral eksak untuk keluaran ODE terhadap masukan $x(t)$ umum, non-eksponensial, atau data diskrit.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun solusi total $y_{zi} + h * x$ dan menghitung nilai aproksimasi numerik trapesium bila masukan berupa data tabel [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Soal $y'' + y = \sec(t)$; soal $y' + 2y = e^{-t^2}$; soal estimasi trapesium dari tabel $x(t_j)$ berjarak $\Delta t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan memaksakan mencari antiturunan elementer bila integralnya memang tak elementer; rapikan ekspresi integralnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $y(t) = y_{zi}(t) + \int_0^t h(t-\tau) x(\tau)\,d\tau$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $y'' + 4y = f(t)$ dengan $y(0)=1, y'(0)=0$. Di sini $y_{zi}(t) = \cos 2t$ dan $h(t) = \frac{1}{2}\sin 2t$. Solusi eksak: $y(t) = \cos 2t + \frac{1}{2}\int_0^t \sin(2(t-\tau)) f(\tau)\,d\tau$. Latihan lanjutan: tuliskan solusi keadaan-nol untuk $y'' + 2y' + 2y = \ln(t+1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan penggunaan perangkat lunak numerik kompleks.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan suku syarat awal $y_{zi}(t)$ saat soal meminta solusi total, bukan sekadar respon keadaan-nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita respon sistem terhadap beban</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan fungsi transfer, respon impuls, dan konvolusi pada empat kasus teknik nyata: jembatan/pegas terbeban pulsa, tangki tercemar sementara, sensor suhu dinamis, dan sistem suspensi kendaraan.</p>

  <details>
  <summary><h3>A. Respon struktur pegas terhadap beban angin berdurasi singkat</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan bangunan/menara satu derajat kebebasan sebagai $H(s) = \frac{1}{ms^2+cs+k}$ yang menerima hembusan angin berbentuk pulsa persegi atau setengah sinus.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon simpangan puncak $x_{\max}$ terhadap beban angin dan mengevaluasi apakah melebihi batas aman struktur [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Parameter $m, c, k$; fungsi transfer $H(s)$; respon impuls $h(t)$; evaluasi simpangan lewat konvolusi $(h * F)(t)$ atau $H(s)F(s)$; rasio beban puncak terhadap simpangan statis $F_0/k$ (dynamic load factor).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor beban dinamis (DLF) adalah perbandingan simpangan puncak dinamis $x_{\max}$ terhadap simpangan statis $x_{\text{st}} = F_0/k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem tak teredam di bawah beban langkah mendadak $F_0 u_0(t)$: $x_{\max} = 2 F_0/k$ ($\text{DLF} = 2$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menara uji $m = 1\text{ ton} = 1000\text{ kg}$, $k = 4000\text{ N/m}$ ($\omega_n = 2\text{ rad/s}$), $c = 800\text{ N}\cdot\text{s/m}$ ($\zeta = 0{,}2$). Angin mendadak $F_0 = 2000\text{ N}$ ($x_{\text{st}} = 0{,}5\text{ m}$). Persen overshoot $\zeta = 0{,}2$: $M_p = 100 e^{-0{,}2\pi/\sqrt{0{,}96}} \approx 52{,}7\%$, sehingga $x_{\max} \approx 0{,}5(1{,}527) = 0{,}763\text{ m}$ ($\text{DLF} \approx 1{,}53$). Latihan: hitung ulang $x_{\max}$ jika peredam dinaikkan agar $\zeta = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan (SISO); analisis gempa multi-lantai berbasis matriks merupakan ranah lanjut.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2C dan Bab 11B ke dalam konteks rekayasa struktur.</p>
  <h4>Kesalahan umum</h4><p>Mengira simpangan puncak akibat beban yang diterapkan tiba-tiba hanya sebesar simpangan statis $F_0/k$.</p>
  </details>

  <details>
  <summary><h3>B. Pencemaran sementara pada tangki atau kolam pengolahan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung konsentrasi zat pencemar di saluran keluar $C_{\text{out}}(t)$ menggunakan konvolusi respon impuls tangki $h(t) = \frac{1}{\tau}e^{-t/\tau}$ terhadap profil tumpahan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi konsentrasi puncak polutan di outlet akibat tumpahan impuls maupun tumpahan segitiga [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Model tangki $H(s) = \frac{1}{\tau s + 1}$; luas total zat yang keluar sama dengan massa tumpahan; perbandingan puncak keluaran untuk tumpahan instan vs. bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika massa polutan $M$ ($\text{g}$) tumpah instan pada tangki bervolume $V$ ($\text{L}$) dan laju alir $q$ ($\text{L/min}$), konsentrasi awal sesaat adalah $C_0 = M/V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_{\text{out}}(t) = (h * C_{\text{in}})(t) = \frac{1}{\tau}\int_0^t e^{-(t-\tau_0)/\tau} C_{\text{in}}(\tau_0)\,d\tau_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolam $V = 200\text{ L}$, $q = 40\text{ L/min}$ ($\tau = 5\text{ min}$). Polutan $C_{\text{in}} = 20\text{ g/L}$ masuk pada $[0, 5)$ min lalu bersih. Menggunakan Bab 15B: puncak terjadi di $t = 5\text{ min}$ dengan $C_{\text{out}}(5) = 20(1 - e^{-1}) \approx 12{,}64\text{ g/L}$. Latihan: hitung total massa polutan yang keluar $\int_0^\infty q C_{\text{out}}(t)\,dt$ dan bandingkan dengan massa masuk $q \times 5 \times 20 = 4000\text{ g}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pencampuran sempurna seketika (CSTR ideal) tanpa gradien spasial.</p>
  <h4>Keterkaitan</h4><p>Memakai model konvolusi Bab 15B dalam konteks lingkungan/proses.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kekekalan massa bahwa $\int_0^\infty h(t)\,dt = 1$ (tidak boleh ada polutan hilang atau tercipta).</p>
  </details>

  <details>
  <summary><h3>C. Keterlambatan dinamis sensor suhu pada pengukuran tanjakan</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi galat pembacaan termometer atau termokopel $H(s) = \frac{1}{\tau s + 1}$ saat suhu lingkungan naik linier maupun berosilasi pelan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu tunda pembacaan sensor terhadap masukan tanjakan $T_{\text{in}}(t) = T_0 + r t$ serta mengecek apakah sensor cukup cepat untuk kebutuhan eksperimen [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Konstanta waktu termal $\tau$; respon tanjakan $T_{\text{out}}(t) = T_0 + r[t - \tau(1 - e^{-t/\tau})]$; galat tunak $e_{ss} = r\tau$; waktu tunda pembacaan $\Delta t = \tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada laju kenaikan suhu $r$ ($^\circ\text{C/s}$) dan konstanta waktu sensor $\tau$ ($\text{s}$), galat tunak selalu berbanding lurus dengan produk $r\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$T_{\text{in}}(t) - T_{\text{out}}(t) = r\tau(1 - e^{-t/\tau}) \xrightarrow{t\to\infty} r\tau$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: termometer dengan $\tau = 3\text{ s}$ dipakai memantau oven yang dipanaskan pada laju $r = 2^\circ\text{C/s}$. Saat tunak, pembacaan termometer selalu tertinggal $3\text{ s}$, yaitu lebih rendah $2 \times 3 = 6^\circ\text{C}$ dari suhu oven sebenarnya! Latihan: tentukan batas maksimum $\tau$ yang diizinkan bila galat pembacaan tidak boleh melebihi $1{,}5^\circ\text{C}$ pada laju $r = 0{,}5^\circ\text{C/s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas masukan tanjakan linier; masukan sinusoidal acak ditangani lewat respon frekuensi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil respon tanjakan Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena penguatan DC sensor bernilai $H(0) = 1$, maka pembacaan sensor selalu akurat untuk suhu yang sedang berubah cepat.</p>
  </details>

  <details>
  <summary><h3>D. Suspensi kendaraan melewati polisi tidur (road bump)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan sistem suspensi seperempat mobil sebagai $H(s) = \frac{cs + k}{ms^2 + cs + k}$ ketika roda melewati tonjolan jalan berbentuk langkah atau setengah sinus.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan fungsi transfer yang memuat zero $cs + k$ akibat perpindahan dasar jalan $y_{\text{road}}(t)$ dan menganalisis lonjakan penumpang [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Persamaan gerak relatif $m x'' + c(x' - y') + k(x - y) = 0$; pemindahan suku jalan ke ruas kanan $m x'' + c x' + k x = c y' + k y$; fungsi transfer dengan satu zero $z = -k/c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perpindahan jalan $y(t)$ ($\text{m}$) adalah masukan; perpindahan bodi mobil $x(t)$ ($\text{m}$) adalah keluaran. Perhatikan $H(0) = k/k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = \frac{X(s)}{Y(s)} = \frac{cs + k}{ms^2 + cs + k} = \frac{2\zeta\omega_n s + \omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mobil $m = 250\text{ kg}$, $k = 10000\text{ N/m}$ ($\omega_n = \sqrt{40} \approx 6{,}32\text{ rad/s}$), $c = 2000\text{ N}\cdot\text{s/m}$ ($\zeta = \frac{2000}{2\sqrt{2{,}5\times 10^6}} \approx 0{,}632$). Pengaruh zero $s + 5$ membuat kurva naik lebih cepat dari orde dua murni dan menambah sedikit overshoot akibat gaya redam awal. Latihan: cek bahwa saat $t \to \infty$ melewati trotoar setinggi $0{,}1\text{ m}$, bodi mobil akhirnya naik $0{,}1\text{ m}$ ($H(0)=1$).</p>
  <h4>Batas Cakupan</h4><p>Model seperempat mobil 1-DOF mengabaikan dinamika ban dan pitch/roll bodi.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan munculnya zero alami di pemodelan mekanik (Bab 2B & Bab 4D).</p>
  <h4>Kesalahan umum</h4><p>Menulis ruas kanan hanya $k y(t)$ tanpa menyertakan gaya peredam $c y'(t)$ akibat kecepatan vertikal roda.</p>
  </details>

  <details>
  <summary><h3>E. Penyaringan sinyal derau sederhana dengan RC low-pass</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan rangkaian seri RC sebagai filter pelewat rendah yang meredam gangguan cepat (pulsa sempit) sambil meloloskan komponen sinyal lambat (DC).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar energi gangguan pulsa singkat teredam oleh filter menggunakan perbandingan lebar pulsa $w$ terhadap konstanta waktu $\tau = RC$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Filter $H(s) = \frac{1}{\tau s + 1}$; respon terhadap sinyal utama konstan $V_0$ vs. lonjakan derau $V_n[u_a(t)-u_{a+w}(t)]$ dengan $w \ll \tau$; taksiran atenuasi $w/\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Atenuasi pulsa pendek oleh filter orde satu terukur dari rasio puncak keluaran terhadap tinggi derau masukan: $A_p \approx 1 - e^{-w/\tau} \approx w/\tau$ ($w \ll \tau$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluaran total (superposisi): $v_{\text{out}}(t) = V_0 + V_n[u_a(t)(1-e^{-(t-a)/\tau}) - u_{a+w}(t)(1-e^{-(t-a-w)/\tau})]$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal sensor $5\text{ V}$ terganggu lonjakan derau $V_n = 2\text{ V}$ selebar $w = 0{,}01\text{ s}$. Jika dipakai filter RC dengan $\tau = 0{,}5\text{ s}$ ($w/\tau = 0{,}02$), maka lonjakan di keluaran tertekan menjadi hanya $\approx 2 \times 0{,}02 = 0{,}04\text{ V}$ ($98\%$ teredam!), sementara sinyal $5\text{ V}$ tetap utuh $100\%$. Latihan: hitung sisa lonjakan derau jika $\tau$ diperkecil menjadi $0{,}05\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami grafik Bode/desibel atau desain filter orde tinggi Butterworth/Chebyshev.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan aplikasi praktis pemrosesan sinyal domain waktu.</p>
  <h4>Kesalahan umum</h4><p>Memilih $\tau$ terlalu besar tanpa menyadari bahwa hal itu juga memperlambat respons terhadap perubahan sinyal utama yang diinginkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir bentuk respon</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan cepat bentuk kualitatif keluaran $y(t)$ (monoton vs. berosilasi, cepat vs. lambat, lompatan awal, overshoot, dan nilai tunak) langsung dari inspeksi visual $H(s)$ tanpa melakukan invers penuh.</p>

  <details>
  <summary><h3>A. Taksiran nilai awal dan kemiringan awal dari derajat relatif</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan derajat relatif $r = \deg D - \deg N$ untuk menebak seketika apakah $y_u(t)$ melompat ($r=0$), mulai miring ($r=1$), atau mulai datar/halus ($r \ge 2$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan orde turunan pertama yang tak nol di $t = 0^+$ bagi respon impuls maupun respon langkah hanya dengan membandingkan derajat pembilang dan penyebut [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Kasus $r = 0$: $y_u(0^+) = K_g \ne 0$; kasus $r = 1$: $y_u(0^+) = 0, y_u'(0^+) = K_g$; kasus $r = 2$: $y_u(0^+) = y_u'(0^+) = 0, y_u''(0^+) = K_g$; interpretasi kelembaman fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $K_g = b_m/a_n$ dan $r = n - m$, berlaku $y_u^{(r)}(0^+) = K_g$ dan seluruh turunan lebih rendah bernilai $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema nilai awal turunan: $\lim_{s\to\infty} s^{r+1} Y_u(s) = \lim_{s\to\infty} s^r H(s) = b_m/a_n$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{12}{s^3 + 4s^2 + 6s + 4}$ memiliki $r = 3 - 0 = 3$ dan $K_g = 12$. Maka di $t = 0^+$: $y_u = y_u' = y_u'' = 0$, dan $y_u'''(0^+) = 12$ (kurva sangat datar saat baru menyala!). Latihan: tebak sifat awal $y_u(t)$ di $t = 0^+$ untuk $H(s) = \frac{5s+2}{s^2+3s+2}$ dan $H(s) = \frac{3s-1}{s+2}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fungsi transfer rasional kausal ($r \ge 0$).</p>
  <h4>Keterkaitan</h4><p>Memperluas Teorema Nilai Awal Buku 13 dan Bab 1D ke aturan visual cepat.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa $y_u(0^+)$ hanya bernilai nol jika $H(s)$ strictly proper ($r \ge 1$).</p>
  </details>

  <details>
  <summary><h3>B. Membaca sifat osilasi dan peluruhan dari lokasi kutub</h3></summary>

  <p><strong>Catatan:</strong> Menentukan bentuk selubung dan ada tidaknya ayunan hanya dengan memeriksa bagian real serta imajiner kutub penyebut $A(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan empat fungsi transfer dengan empat sketsa grafik respon langkah secara tepat tanpa kalkulasi invers [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Semua kutub real negatif tanpa zero $\implies$ monoton; ada kutub kompleks di OLHP $\implies$ osilasi teredam; kutub imajiner murni $\implies$ osilasi tak teredam; kutub positif $\implies$ divergen eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $|\omega_d / \alpha|$ memberi gambaran langsung seberapa banyak ayunan terlihat sebelum selubung eksponensial mereda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Patokan cepat: bila $|\omega_d/\alpha| < 1$ ($\zeta > 0{,}707$), ayunan nyaris tak terlihat; bila $|\omega_d/\alpha| > 3$ ($\zeta < 0{,}316$), grafik berayun kuat beberapa siklus [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $H_A(s) = \frac{10}{(s+1)(s+10)}$ (monoton lambat menuju $1$), $H_B(s) = \frac{10}{s^2+2s+10}$ ($\alpha=1, \omega_d=3$, berayun kuat menuju $1$), $H_C(s) = \frac{10}{s^2+6s+10}$ ($\alpha=3, \omega_d=1$, hampir tanpa ayunan menuju $1$). Latihan: cocokkan waktu menetap tercepat antara $H_A, H_B, H_C$.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem dengan zero di separuh bidang kanan, perhatikan tambahan cek undershoot di Bab 17C.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 10B-10C dengan keterampilan sketsa cepat.</p>
  <h4>Kesalahan umum</h4><p>Menyangka setiap fungsi transfer yang memiliki akar kompleks pasti menghasilkan overshoot besar di atas $20\%$.</p>
  </details>

  <details>
  <summary><h3>C. Mendeteksi tanda awal terbalik (undershoot) dari zero kanan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan aturan praktis mengapa jumlah ganjil zero real positif ($z > 0$) memaksa respon langkah memulai geraknya ke arah berlawanan dari nilai tunak $H(0)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali sistem non-minimum phase sederhana yang mengalami undershoot hanya dengan memeriksa tanda akar pembilang $B(s) = 0$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Contoh $H(s) = \frac{1 - s}{(s+1)(s+2)}$: $H(0) = +0{,}5$, tetapi kemiringan awal $y_u'(0^+) = -1 < 0$; kasus dua zero kanan (arah awal sama dengan tunak tetapi bisa menyilang dua kali).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem yang memiliki zero di separuh bidang kanan terbuka ($\operatorname{Re}(z) > 0$) disebut sistem fase tak minimum (non-minimum phase).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tanda awal: jika $H(0) > 0$ namun koefisien terdepan $K_g = b_m/a_n < 0$, maka $y_u^{(r)}(0^+) < 0$ sehingga respon <strong>wajib</strong> turun lebih dahulu (undershoot) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H(s) = \frac{2 - s}{(s+1)(s+2)}$ memiliki $H(0) = +1 > 0$, derajat relatif $r = 1$, dan $K_g = -1 < 0$. Jadi $y_u'(0^+) = -1$: respon mula-mula turun ke nilai negatif sebelum berbalik naik menuju $+1$. Latihan: periksa apakah $H(s) = \frac{3(1-0{,}5s)}{(s+1)(s+3)}$ mengalami undershoot.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami analisis fasa Bode atau kompensasi kendali non-minimum phase.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman efek zero Bab 4D dan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Mengira tanda minus di pembilang $(2 - s)$ hanya membalik keseluruhan kurva ke nilai tunak negatif (lupa bahwa $H(0)$ tetap $+1$).</p>
  </details>

  <details>
  <summary><h3>D. Menaksir bentuk respon terhadap masukan kompleks via skala waktu</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan skala waktu masukan $T_{\text{in}}$ terhadap skala waktu sistem $t_s$ untuk langsung menaksir apakah keluaran menyalin masukan ($T_{\text{in}} \gg t_s$), meratakan masukan ($T_{\text{in}} \ll t_s$), atau berinteraksi penuh.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan karakter kualitatif keluaran terhadap sinyal kotak atau sinusoid tanpa melakukan perhitungan konvolusi [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Rezim kuasi-statis ($T_{\text{in}} \gg t_s$): $y(t) \approx H(0) x(t)$; rezim perata/integrator ($T_{\text{in}} \ll t_s$): keluaran mengecil dan hanya merespons luas/rata-rata; rezim transisi ($T_{\text{in}} \approx t_s$).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu sistem diwakili oleh waktu menetap $t_s \approx 4\tau$ (orde satu) atau $4/\alpha$ (orde dua).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika masukan berubah sangat lambat dibanding $t_s$, berlaku hampiran kuasi-statis $y(t) \approx H(0) x(t)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem RC dengan $\tau = 0{,}01\text{ s}$ ($t_s = 0{,}04\text{ s}$) diberi gelombang kotak periode $T = 10\text{ s}$ ($T \gg t_s$): keluaran tampak nyaris kotak sempurna mengikuti masukan. Jika diberi pulsa cepat $T = 0{,}001\text{ s}$ ($T \ll t_s$): keluaran berubah menjadi segitiga sangat kecil (hampir rata DC!). Latihan: klasifikasikan respon bila periode $T = 0{,}05\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai estimasi perilaku kualitatif; analisis respon frekuensi sinusoidal tepat dikerjakan di materi transformasi Fourier/Bode.</p>
  <h4>Keterkaitan</h4><p>Memperluas intuisi rezim pulsa Buku 14 Bab 17E ke sembarang sistem fungsi transfer.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem selalu dapat mengikuti sinyal berfrekuensi tinggi sama baiknya dengan sinyal DC.</p>
  </details>

  <details>
  <summary><h3>E. Protokol enam pertanyaan pembacaan cepat $H(s)$</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh teknik Bab 17 ke dalam enam langkah inspeksi visual yang memakan waktu kurang dari satu menit sebelum mulai menghitung.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan enam pertanyaan kunci (stabil? $H(0)$? $r$ dan nilai awal? kutub dominan? osilasi? zero kanan?) untuk memprediksi sketsa $y_u(t)$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>1. Stabil BIBO? 2. Nilai akhir $H(0)$? 3. Derajat relatif $r$ dan $y_u(0^+)$? 4. Tipe akar (monoton/osilasi)? 5. Kecepatan $t_s$ dari kutub dominan? 6. Ada zero kanan (undershoot)?</p>
  <h4>Definisi &amp; notasi</h4><p>Keenam pertanyaan ini membentuk kerangka pemeriksaan kewajaran (sanity check) sebelum dan sesudah perhitungan invers Laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan analisis: $\text{Stabilitas} \to H(0) \to (r, K_g) \to (\text{pole}, \zeta) \to t_s \to \text{zero kanan}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: terapkan ke $H(s) = \frac{4(1-0{,}2s)}{(s+2)(s+12)}$. (1) Stabil (kutub $-2, -12$); (2) $H(0) = 4/24 = 1/6$; (3) $r = 1, K_g = -0{,}8 < 0$; (4) Real semua (dominan $-2$, rasio $6 \ge 5$); (5) $t_s \approx 4/2 = 2\text{ s}$; (6) Ada zero kanan di $s=+5 \implies$ turun sedikit dulu (undershoot) lalu naik mulus ke $1/6$ dalam $\sim 2\text{ s}$. Latihan: terapkan enam pertanyaan pada $H(s) = \frac{16}{s^2+4s+16}$.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai panduan estimasi kualitatif, bukan pengganti perhitungan eksak bila angka presisi diminta.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan langsung diterapkan di kajian kasus terpadu aktuator Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke pecahan parsial panjang tanpa memprediksi bentuk jawaban sehingga gagal menyadari salah tanda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus respon aktuator</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh konsep Buku 15 dalam satu kajian kasus lengkap: aktuator elektromekanis linier/motor DC posisi yang diberi masukan perintah langkah, pulsa, dan tanjakan, ditambah penutup batas kurikulum menuju Buku 16.</p>

  <details>
  <summary><h3>A. Pemodelan fungsi transfer aktuator posisi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun fungsi transfer $H(s) = \Theta(s)/V(s)$ dari persamaan motor DC tereduksi dengan pengabaian induktansi kecil agar menghasilkan model orde dua standar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $H(s) = \frac{K_m}{s(\tau_m s + 1)}$ untuk kecepatan maupun bentuk loop tertutup posisi $H_{\text{cl}}(s) = \frac{K_p K_m}{\tau_m s^2 + s + K_p K_m}$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Model kecepatan terbuka $\tau_m \omega' + \omega = K_m v(t)$; integrasi posisi $\theta' = \omega$; kontrol proporsional $v(t) = K_p(\theta_{\text{ref}} - \theta)$; pembentukan fungsi transfer loop tertutup orde dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter motor: penguatan $K_m$ ($\text{rad/(s}\cdot\text{V)}$), konstanta waktu mekanik $\tau_m$ ($\text{s}$), penguatan proporsional $K_p$ ($\text{V/rad}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$H_{\text{cl}}(s) = \frac{\Theta(s)}{\Theta_{\text{ref}}(s)} = \frac{K_p K_m / \tau_m}{s^2 + (1/\tau_m) s + K_p K_m / \tau_m}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh spesifikasi kasus: $K_m = 4\text{ rad/(s}\cdot\text{V)}$, $\tau_m = 0{,}5\text{ s}$ ($1/\tau_m = 2\text{ s}^{-1}$). Maka $H_{\text{cl}}(s) = \frac{8 K_p}{s^2 + 2s + 8 K_p}$. Di sini $\alpha = 1\text{ s}^{-1}$ tetap (tidak bergantung $K_p$), sedangkan $\omega_n = \sqrt{8 K_p}$ dan $\zeta = 1/\sqrt{8 K_p}$. Latihan: hitung nilai $K_p$ agar sistem teredam kritis ($\zeta = 1$).</p>
  <h4>Batas Cakupan</h4><p>Model mengabaikan induktansi armatur, gesekan statis, dan kejenuhan tegangan aktuator.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan diagram blok Bab 1C, sistem berintegrator Bab 4E, dan kanonik orde dua Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa penambahan penguatan $K_p$ menurunkan rasio redaman $\zeta$ (menambah overshoot) meskipun $\omega_n$ naik.</p>
  </details>

  <details>
  <summary><h3>B. Respon impuls dan respon langkah untuk dua nilai $K_p$</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan respon sudut $\theta(t)$ terhadap perintah langkah satuan $\theta_{\text{ref}} = u_0(t)$ pada $K_p = 0{,}125$ (kritis) dan $K_p = 0{,}625$ (teredam kurang).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $h(t)$, $y_u(t)$, $t_p$, $M_p$, dan $t_s$ untuk kedua setelan $K_p$ dan memverifikasi $h = y_u'$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Untuk $K_p = 0{,}125$: $8K_p = 1 \implies H_{\text{cl}}(s) = \frac{1}{(s+1)^2}$; untuk $K_p = 0{,}625$: $8K_p = 5 \implies H_{\text{cl}}(s) = \frac{5}{s^2+2s+5}$; perbandingan langsung kecepatan dan lonjakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kedua kasus berlaku penguatan DC $H_{\text{cl}}(0) = 1$, sehingga galat tunak terhadap perintah langkah selalu nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kasus 1 ($K_p = 0{,}125$): $h_1(t) = t e^{-t}$, $y_{u,1}(t) = 1 - e^{-t}(1+t)$. Kasus 2 ($K_p = 0{,}625$): $h_2(t) = \frac{5}{2}e^{-t}\sin(2t)$, $y_{u,2}(t) = 1 - e^{-t}(\cos 2t + \frac{1}{2}\sin 2t)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan metrik: Kasus 1 tanpa overshoot ($M_p = 0\%$) tetapi lebih lambat ($t_{98\%} \approx 5{,}83\text{ s}$); Kasus 2 memiliki $\zeta = 1/\sqrt{5} \approx 0{,}447$, $t_p = \pi/2 \approx 1{,}57\text{ s}$, $M_p = 100 e^{-\pi/2} \approx 20{,}8\%$, dan $t_s(2\%) \approx 4\text{ s}$. Latihan: hitung $K_p$ dan respon langkah untuk kompromi optimum $\zeta = 0{,}707$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada variasi satu parameter $K_p$; penambahan aksi derivatif $K_d$ dibahas singkat di luar scope utama.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 3C, Bab 4C, dan Bab 11B-11C pada satu objek fisis nyata.</p>
  <h4>Kesalahan umum</h4><p>Salah menyimpulkan bahwa $K_p = 0{,}625$ pasti memperpanjang $t_s$ (nyatanya pita toleransi dicapai di sekitar $4\text{ s}$, lebih cepat dari kritis $5{,}83\text{ s}$).</p>
  </details>

  <details>
  <summary><h3>C. Respon aktuator terhadap perintah lintasan tanjakan</h3></summary>

  <p><strong>Catatan:</strong> Menguji kemampuan aktuator Kasus 2 ($K_p = 0{,}625$) melacak perintah sudut yang bergerak konstan $\theta_{\text{ref}}(t) = r t$ menggunakan konvolusi dan invers langsung.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respon tanjakan $y_r(t)$ serta galat pelacakan tunak $e_{ss} = 2r\zeta/\omega_n = 2r/(8K_p)$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Perhitungan $Y_r(s) = \frac{r \cdot 5}{s^2(s^2+2s+5)}$; bukti bahwa galat tunak berbanding terbalik dengan $K_p$; trade-off klasik: $K_p$ besar memperkecil galat tanjakan tetapi memperbesar overshoot langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pelacakan tunak tanjakan sistem orde dua standar tanpa zero adalah $e_{ss} = \frac{2\zeta}{\omega_n} r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $H_{\text{cl}}(s) = \frac{5}{s^2+2s+5}$ dan $r = 1$: $e_{ss} = \frac{2}{5} = 0{,}4\text{ rad}$ (cek: $\lim_{s\to 0} s \cdot \frac{s^2+2s}{s^2+2s+5} \cdot \frac{1}{s^2} = \frac{2}{5}$) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $K_p = 0{,}625$ ($8K_p = 5$), jika aktuator disuruh berputar $1\text{ rad/s}$, ia selalu tertinggal $0{,}4\text{ rad}$. Bila $K_p$ dinaikkan $4\times$ menjadi $2{,}5$ ($8K_p = 20$), galat turun menjadi $2/20 = 0{,}1\text{ rad}$, tetapi $\zeta$ jatuh ke $1/\sqrt{20} \approx 0{,}224$ ($M_p \approx 48{,}6\%$!). Latihan: buktikan rumus $e_{ss} = 2/ (8K_p)$ menggunakan Teorema Nilai Akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang kompensator integral (PID) untuk menolkan galat tanjakan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5C dan Bab 16C pada kendala desain aktuator nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat tanjakan $e_{ss}$ sama dengan nol karena $H_{\text{cl}}(0) = 1$.</p>
  </details>

  <details>
  <summary><h3>D. Respon aktuator terhadap beban gangguan sesaat via konvolusi</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi simpangan sudut akibat gangguan torsi pulsa singkat $d(t) = D_0[u_a(t) - u_{a+w}(t)]$ memakai integral konvolusi respon impuls Kasus 2.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek gangguan dengan memisahkan respon perintah (setpoint) dan respon gangguan (disturbance) melalui superposisi [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Superposisi $\theta(t) = \theta_{\text{ref-resp}}(t) + (h_d * d)(t)$; evaluasi eksak untuk pulsa torsi pendek; pemulihan kembali ke sudut target setelah gangguan berakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena sistem LTI, gangguan dapat dianalisis terpisah dengan mengnolkan perintah referensi $\theta_{\text{ref}} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\theta_d(t) = \int_0^t h_d(t - \tau) d(\tau)\,d\tau$, dengan $h_d(t) = \frac{1}{2} e^{-t}\sin(2t)$ bila $H_d(s) = \frac{1}{s^2+2s+5}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada saat aktuator sudah diam di sudut target, gangguan pulsa $d(t) = 5[u_0(t) - u_{0{,}2}(t)]$ ($w = 0{,}2\text{ s}$) menghantam poros. Impuls efektif $I = 5 \times 0{,}2 = 1$. Hampiran puncak gangguan dari $h_d(t)$: puncak $h_d$ terjadi di $2t = \arctan(2) \approx 1{,}107 \implies t \approx 0{,}554\text{ s}$, bernilai $h_d \approx 0{,}257\text{ rad}$, lalu meluruh kembali ke $0$ dalam $t_s \approx 4\text{ s}$. Latihan: hitung galat posisi tepat di $t = 0{,}2\text{ s}$ secara eksak lewat integral.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan gangguan bersifat deterministik; gangguan acak stokastik berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memakai penuh Bab 9A dan Bab 15B pada evaluasi ketahanan aktuator.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan torsi gangguan ke fungsi transfer perintah $H_{\text{cl}}(s)$ tanpa menyesuaikan faktor penguatan pembilangnya.</p>
  </details>

  <details>
  <summary><h3>E. Taksiran cepat enam langkah dan uji verifikasi akhir</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan protokol verifikasi lengkap Bab 12E dan Bab 17E terhadap seluruh hasil Kasus 1 dan Kasus 2 untuk memastikan nol kesalahan aljabar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit hasil model aktuator secara menyeluruh dari dimensi fisik, syarat awal, batas tunak, hingga konsistensi turunan [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Uji dimensi ($\text{rad/rad}$ tak berdimensi); uji derajat relatif $r = 2$ ($y_u = y_u' = 0$ di $0^+$); uji $y_u''(0^+) = 8K_p$; uji $H_{\text{cl}}(0) = 1$; uji $h = y_u'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap model yang sudah diaudit wajib lulus seluruh lima kriteria konsistensi tersebut secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek Kasus 2 ($H = \frac{5}{s^2+2s+5}$): $y_u(0^+) = 0, y_u'(0^+) = 0, y_u''(0^+) = 5, y_u(\infty) = 1, h(t) = y_u'(t)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit: turunkan $y_{u,2}(t) = 1 - e^{-t}(\cos 2t + \frac{1}{2}\sin 2t)$: $y'_{u,2}(t) = e^{-t}(\cos 2t + \frac{1}{2}\sin 2t + 2\sin 2t - \cos 2t) = \frac{5}{2}e^{-t}\sin 2t = h_2(t)$ (lulus!). Turunan kedua: $y''_{u,2}(0^+) = 5\cos(0) = 5 = 8K_p$ (lulus!). Latihan: lakukan audit lima kriteria yang sama untuk setelan $\zeta = 0{,}707$ ($K_p = 0{,}25$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi matematis model tertutup, bukan pengujian perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian pemodelan dan analisis Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada angka akhir $t_p, M_p, t_s$ tanpa memverifikasi kecocokan turunan awal $y_u''(0^+)$ terhadap pembilang $H(s)$.</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan buku dan jembatan ke Buku 16</h3></summary>

  <p><strong>Catatan:</strong> Menutup Buku 15 dengan peta navigasi jelas yang memisahkan sistem satu masukan-keluaran (SISO) dan konvolusi dari sistem persamaan diferensial linier multi-peubah pada Buku 16.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan masalah yang melibatkan dua atau lebih peubah terikat tergandeng ke metode aljabar sistem pada Buku 16 [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Rangkuman tuntas Buku 15 (fungsi transfer $H(s)$, $h(t)$, $y_u(t)$, konvolusi, persamaan Volterra, peta kutub-nol, sistem orde dua); batas ke Buku 16 (sistem 2-3 peubah, aturan Cramer, matriks fungsi transfer).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria transisi: satu peubah keluaran $Y(s)/X(s)$ (SISO) dikerjakan dengan Buku 15; dua atau lebih persamaan terkopel $x(t), y(t)$ (MIMO/multi-loop) dialihkan ke Buku 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta Rumpun 04: $\text{Buku 13 (dasar)} \to \text{Buku 14 (step, impuls, MNA)} \to \text{Buku 15 (transfer, konvolusi)} \to \text{Buku 16 (sistem linier)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasifikasi: (a) cari respon konvolusi $y'' + 3y' + 2y = f(t)$ milik Buku 15; (b) selesaikan sistem dua tangki terhubung $x' = -2x + y + u(t)$ dan $y' = x - 2y$ dengan transformasi Laplace diarahkan ke Buku 16; (c) analisis nilai eigen ruang fasa diarahkan ke Rumpun 05. Latihan: petakan tiga soal berikut ke Buku 15, Buku 16, atau Rumpun 05.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperkenalkan matriks fungsi transfer atau aturan Cramer secara teknis; murni menjadi jembatan kurikulum.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh 18 bab Buku 15 dan mengantar pembaca menuju buku terakhir Rumpun 04 (Buku 16).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan reduksi satu persamaan orde tinggi secara manual untuk sistem tergandeng besar, padahal metode sistem Laplace di Buku 16 jauh lebih ringkas.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). John Wiley &amp; Sons. Chapter 6 (Section 6.6: The Convolution Integral). ePub ISBN 978-1-119-37792-4; BRV ISBN 978-1-119-25600-7.</li>
  <li><strong>[S2]</strong> Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning. Chapter 7 (Section 7.4: Operational Properties II - Transforms of Integrals and Convolution). ISBN 978-1-305-96572-0.</li>
  <li><strong>[S3]</strong> Kreyszig, E., Kreyszig, H., &amp; Norminton, E. J. (2011). <em>Advanced Engineering Mathematics</em> (10th ed.). John Wiley &amp; Sons. Chapter 6 (Section 6.5: Convolution, Integral Equations). ISBN 978-0-470-45836-5.</li>
  <li><strong>[S4]</strong> Spiegel, M. R. (1965). <em>Schaum's Outline of Laplace Transforms</em>. McGraw-Hill. ISBN 0-070-60231-X.</li>
</ul>
