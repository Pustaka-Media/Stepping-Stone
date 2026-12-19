<h1>Transformasi Laplace: Definisi, Sifat, dan Invers</h1>

<p><strong>Identitas Buku:</strong> Bidang 01 Matematika | Cabang 09. Persamaan Diferensial | Rumpun 04. Transformasi Laplace | Buku 13 | Total: 18 Bab, 91 Subbab.</p>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Blueprint ini merancang pembahasan lengkap transformasi Laplace satu sisi meliputi definisi integral tak wajar, syarat keberadaan (kontinu sepotong dan orde eksponensial), sifat linearitas, transformasi fungsi dasar, trigonometri, hiperbolik, pergeseran frekuensi pertama, transformasi turunan dan integral, diferensiasi dan integrasi dalam domain $s$, penskalaan, teorema nilai awal dan akhir, fungsi periodik dasar, invers melalui dekomposisi pecahan parsial (linear berbeda, berulang, kuadrat tak tereduksi, dan melengkapi kuadrat), pemakaian tabel, serta aplikasi MNA dasar berinput kontinu. Teknik kalkulus dasar (turunan dan integral parsial/tak wajar) dirujuk sebagai prasyarat dari cabang Calculus. Fungsi langkah Heaviside, impuls Dirac, dan MNA diskontinu menjadi milik Buku 14; konvolusi, fungsi transfer, dan respon impuls menjadi milik Buku 15; sedangkan penyelesaian sistem linier berpasangan menjadi milik Buku 16.</p>

<details>
<summary><h2>Bab 1: Gagasan dan Definisi Integral Transformasi Laplace</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan peran transformasi integral Laplace sebagai jembatan dari domain waktu ke domain frekuensi aljabar, merumuskan definisi integral tak wajarnya beserta daerah konvergensi, dan meninjau contoh dasar perhitungan langsung dari definisi.</p>

  <details>
  <summary><h3>A. Motivasi peralihan dari kalkulus diferensial ke aljabar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa operator integral mengubah turunan fungsi waktu menjadi perkalian aljabar dalam variabel $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami gagasan inti metode operasional Laplace serta membedakannya dari metode koefisien konstan dan deret daya.</p>
  <h4>Poin bahasan</h4><p>Kontras penyelesaian ODE di domain $t$ versus domain $s$; analogi logaritma yang mengubah perkalian menjadi penjumlahan; diagram alur transformasi-pecahkan-invers.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Laplace $\mathcal{L}$; fungsi domain waktu $f(t)$ ($t \ge 0$); fungsi domain frekuensi $F(s) = \mathcal{L}\{f(t)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur tiga tahap: (1) transformasikan ODE dan syarat awal ke domain $s$; (2) selesaikan persamaan aljabar untuk $Y(s)$; (3) kembalikan lewat invers $y(t) = \mathcal{L}^{-1}\{Y(s)\}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y' + 3y = 0$ dengan $y(0) = 2$, transformasi mengubahnya menjadi $(s+3)Y(s) = 2$, sehingga $Y(s) = 2/(s+3)$ dan $y(t) = 2e^{-3t}$. Latihan: sketsakan alur tiga tahap tersebut untuk $y' - 5y = 0$, $y(0) = 4$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fungsi langkah Heaviside dan impuls Dirac diserahkan ke Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka seluruh Rumpun 04 dan langsung diikuti definisi integral pada Subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengira transformasi Laplace menyelesaikan ODE tanpa perlu menghitung transformasi invers.</p>
  </details>

  <details>
  <summary><h3>B. Definisi formal integral tak wajar Laplace</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan rumus baku transformasi Laplace satu sisi untuk $t \ge 0$ beserta batas limit $b \to \infty$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan definisi $\mathcal{L}\{f(t)\} = \int_0^\infty e^{-st} f(t)\,dt$ sebagai limit integral tentu.</p>
  <h4>Poin bahasan</h4><p>Kernel eksponensial $e^{-st}$; variabel transformasi real $s$; penulisan limit $\lim_{b\to\infty} \int_0^b e^{-st} f(t)\,dt$; notasi pasangan $f(t) \leftrightarrow F(s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F(s) = \mathcal{L}\{f(t)\} = \lim_{b \to \infty} \int_0^b e^{-st} f(t)\,dt$, berlaku pada seluruh $s > \alpha$ di mana limit ada dan berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $f(t)$ ke dalam integran, hitung antiturunan terhadap $t$ sambil memperlakukan $s$ sebagai konstanta, lalu evaluasi limit $b \to \infty$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = 1$: $\int_0^b e^{-st}\,dt = \frac{1 - e^{-sb}}{s}$. Saat $s > 0$, $e^{-sb} \to 0$ sehingga $F(s) = 1/s$. Untuk $s \le 0$, limit divergen. Latihan: hitung langsung $\mathcal{L}\{e^{2t}\}$ beserta syarat domain $s$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Transformasi Laplace dua sisi ($-\infty$ hingga $\infty$) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prasyarat integral tak wajar dari Calculus dan mendasari Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan batas syarat $s > 0$ atau $s > a$ ketika mengambil limit $e^{-(s-a)b} \to 0$.</p>
  </details>

  <details>
  <summary><h3>C. Daerah konvergensi (absisa konvergensi) pada garis real</h3></summary>

  <p><strong>Catatan:</strong> Menentukan rentang nilai $s$ tempat integral Laplace bernilai hingga.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari absisa konvergensi $\alpha$ bagi fungsi konstan, eksponensial, dan fungsi yang bertumbuh lebih cepat dari eksponensial.</p>
  <h4>Poin bahasan</h4><p>Definisi absisa konvergensi $\alpha$; daerah konvergensi $s > \alpha$; contoh fungsi yang tidak memiliki transformasi Laplace ($e^{t^2}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Absisa konvergensi $\alpha = \inf\{s \in \mathbb{R} : \int_0^\infty e^{-st}|f(t)|\,dt < \infty\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan laju tumbuh $|f(t)|$ terhadap $e^{st}$ saat $t \to \infty$; integral hanya konvergen bila faktor peluruh $e^{-st}$ mendominasi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = e^{-4t}$, integran $e^{-(s+4)t}$ konvergen saat $s > -4$ ($\alpha = -4$). Sebaliknya $f(t) = e^{t^2}$ memiliki $\alpha = +\infty$ sehingga tidak punya transformasi Laplace. Latihan: tentukan $\alpha$ untuk $e^{7t}$, $e^{-t} + e^{3t}$, dan $1/\sqrt{t}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Analisis bidang kompleks $\operatorname{Re}(s) > \alpha$ dan invers Bromwich tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan syarat orde eksponensial Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan $e^{-t}$ ($s > -1$) dan $e^{3t}$ ($s > 3$) lalu keliru memilih irisan $s > -1$ alih-alih $s > 3$.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi langsung fungsi tangga berhingga dari definisi</h3></summary>

  <p><strong>Catatan:</strong> Menghitung transformasi fungsi sepotong-sepotong sederhana dengan memecah batas integral.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi $\int_0^\infty$ menjadi penjumlahan integral pada tiap sub-interval definisi fungsi sepotong-sepotong.</p>
  <h4>Poin bahasan</h4><p>Pemecahan batas integral $[0, c]$ dan $[c, \infty)$; penanganan titik lompatan hingga; contoh pulsa persegi tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $f(t) = k$ pada $0 \le t < c$ dan $0$ pada $t \ge c$, maka $\mathcal{L}\{f(t)\} = k \int_0^c e^{-st}\,dt = \frac{k(1 - e^{-sc})}{s}$ ($s \neq 0$, dan $kc$ saat $s = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang integral menjadi jumlah dari sub-interval yang masing-masing mulus, evaluasi satu per satu, lalu gabungkan hasilnya [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = 3$ pada $0 \le t < 2$ dan $f(t) = 0$ pada $t \ge 2$: $F(s) = 3\left[-\frac{e^{-st}}{s}\right]_0^2 = \frac{3(1-e^{-2s})}{s}$ untuk $s \neq 0$. Latihan: hitung dari definisi $\mathcal{L}\{f(t)\}$ bila $f(t)=t$ pada $0\le t<1$ dan $f(t)=0$ untuk $t\ge 1$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Formulasi umum menggunakan fungsi Heaviside $u_c(t)$ dikaji mendalam pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kelenturan definisi integral sebelum masuk teorema keberadaan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membuang kontribusi nilai batas bawah $t = 0$ atau salah tanda pada $\int_0^2 e^{-st}\,dt$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan notasi baku dan konvensi domain $t \ge 0$</h3></summary>

  <p><strong>Catatan:</strong> Menyelaraskan notasi huruf kecil/kapital dan penekanan bahwa nilai $f(t)$ untuk $t < 0$ diabaikan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konvensi $f(t) \to F(s)$, $y(t) \to Y(s)$, dan limit kanan $f(0^+)$ secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Konvensi huruf $t$ (waktu) dan $s$ (frekuensi); pengabaian $t < 0$; makna limit kanan $0^+$ untuk fungsi dengan lompatan di nol.</p>
  <h4>Definisi &amp; notasi</h4><p>$f(0^+) = \lim_{t \to 0^+} f(t)$; notasi operator $\mathcal{L}\{f(t)\}(s) = F(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh rumus memakai huruf kecil untuk domain waktu dan huruf kapital padanannya untuk domain $s$, serta catat apakah syarat awal diberikan pada $0^+$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi $e^{at}$ dan $e^{at}$ yang diubah nilainya hanya di $t = 0$ tetap memiliki transformasi Laplace identik $1/(s-a)$ karena satu titik tidak mengubah integral Riemann. Latihan: tuliskan konvensi pasangan dan domain $s$ untuk lima fungsi elementer [S4].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada seluruh Buku 13; konvensi impuls di $t=0^-$ dibahas khusus pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penulisan simbolik untuk Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan huruf $s$ ganda sebagai variabel transformasi sekaligus variabel dummy integral pada baris yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Syarat Keberadaan: Kontinu Sepotong dan Orde Eksponensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan teorema kondisi cukup keberadaan transformasi Laplace melalui sifat kontinu sepotong-sepotong dan orde eksponensial, lengkap dengan contoh fungsi yang memenuhi, contoh pelanggaran, dan batas ketajamannya.</p>

  <details>
  <summary><h3>A. Definisi fungsi kontinu sepotong-sepotong pada $[0, \infty)$</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi lompatan hingga sebagai diskontinuitas yang masih diizinkan dalam integral Laplace.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah fungsi memiliki paling banyak hingga titik diskontinuitas pada setiap interval tertutup $[0, T]$ dengan limit kiri dan kanan berhingga.</p>
  <h4>Poin bahasan</h4><p>Limit kiri $f(c^-)$ dan limit kanan $f(c^+)$; diskontinuitas lompatan (jump) versus asimtot tegak; fungsi tangga dan gigi gergaji.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontinu sepotong pada $[0, T]$: kontinu kecuali pada hingga titik $c_1, \ldots, c_m$, dan $|f(c_j^-)|, |f(c_j^+)| < \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua hal pada tiap interval $[0, T]$: (1) apakah jumlah titik tak kontinu berhingga? (2) apakah limit satu sisi di setiap titik tersebut bukan $\pm\infty$? [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi $f(t) = 1/(t-2)$ gagal kontinu sepotong pada $[0, 3]$ karena meledak menuju $\pm\infty$ di $t=2$. Sebaliknya $f(t) = \lfloor t \rfloor$ (fungsi tangga lantai) kontinu sepotong pada setiap $[0, T]$. Latihan: uji $f(t) = \tan t$ pada $[0, 2]$ dan $f(t) = \sin(1/t)$ pada $[0, 1]$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Teori integral Lebesgue tidak dipakai; analisis tetap pada integral Riemann sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan salah satu hipotesis utama teorema keberadaan Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $f(t) = 1/\sqrt{t}$ gagal punya transformasi Laplace hanya karena tidak kontinu sepotong di $t=0$ (lihat Subbab 2D).</p>
  </details>

  <details>
  <summary><h3>B. Definisi fungsi berorde eksponensial $\alpha$</h3></summary>

  <p><strong>Catatan:</strong> Membatasi laju pertumbuhan $|f(t)|$ agar dapat ditahan oleh faktor peluruh $e^{-st}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan konstanta $M > 0$, $\alpha \in \mathbb{R}$, dan $T \ge 0$ sehingga $|f(t)| \le M e^{\alpha t}$ untuk seluruh $t \ge T$.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan $|f(t)| \le M e^{\alpha t}$; arti limit $\lim_{t\to\infty} e^{-\alpha t} |f(t)| < \infty$; fungsi terbatas, polinomial, dan eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>$f$ berorde eksponensial $\alpha \iff \exists M > 0, T \ge 0 : |f(t)| \le M e^{\alpha t}$ untuk semua $t \ge T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\lim_{t\to\infty} |f(t)| e^{-ct}$. Jika limit bernilai nol atau hingga untuk suatu $c$, maka $f$ berorde eksponensial $c$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi $t^3$ berorde eksponensial $\alpha$ untuk setiap $\alpha > 0$ karena $\lim_{t\to\infty} t^3 e^{-\alpha t} = 0$. Fungsi $\cos(t^2)$ juga berorde eksponensial $0$ karena $|\cos(t^2)| \le 1 = 1 \cdot e^{0\cdot t}$. Latihan: uji orde eksponensial bagi $e^{5t}\sin(3t)$, $t^{10} e^{-2t}$, dan $e^{t^3}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak semua fungsi berorde eksponensial kontinu; perlu digabung dengan Subbab 2A.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Subbab 2A menuju teorema keberadaan Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka $\cos(e^{t^2})$ gagal berorde eksponensial padahal nilainya selalu terkurung di $[-1, 1]$.</p>
  </details>

  <details>
  <summary><h3>C. Teorema kondisi cukup keberadaan transformasi Laplace</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara ringkas bahwa gabungan kontinu sepotong dan orde eksponensial menjamin eksistensi $F(s)$ untuk $s > \alpha$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan batas perbandingan $|e^{-st} f(t)| \le M e^{-(s-\alpha)t}$ untuk membuktikan konvergensi mutlak integral.</p>
  <h4>Poin bahasan</h4><p>Pecahan integral $[0, T]$ (pasti berhingga) dan $[T, \infty)$ (dibatasi integral eksponensial konvergen); konsekuensi $\lim_{s\to\infty} F(s) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\left|\int_T^\infty e^{-st} f(t)\,dt\right| \le \int_T^\infty M e^{-(s-\alpha)t}\,dt = \frac{M e^{-(s-\alpha)T}}{s - \alpha}$ untuk $s > \alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kedua hipotesis (Subbab 2A dan 2B), nyatakan nilai $\alpha$, dan simpulkan $\mathcal{L}\{f(t)\}$ eksis untuk semua $s > \alpha$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = t^2 e^{3t}$, $f$ kontinu pada $[0, \infty)$ dan berorde eksponensial $3 + \varepsilon$ untuk tiap $\varepsilon > 0$; maka $\mathcal{L}\{f\}$ pasti ada untuk $s > 3$. Latihan: buktikan keberadaan transformasi bagi $f(t) = e^{2t} \cos(5t)$ beserta batas bawah $s$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Syarat ini merupakan syarat cukup, bukan syarat perlu (dijelaskan pada Subbab 2D).</p>
  <h4>Keterkaitan</h4><p>Menjadi jaminan eksistensi bagi seluruh tabel Bab 3 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis syarat $s > 0$ pada setiap fungsi tanpa memeriksa apakah $\alpha > 0$.</p>
  </details>

  <details>
  <summary><h3>D. Contoh tandingan: syarat cukup bukan syarat perlu</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan fungsi tak terbatas di $t = 0$ yang tetap memiliki transformasi Laplace valid.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi $\mathcal{L}\{t^{-1/2}\} = \sqrt{\pi/s}$ ($s > 0$) memakai substitusi $u = \sqrt{st}$ dan fungsi Gamma.</p>
  <h4>Poin bahasan</h4><p>Integral tak wajar ganda (singularitas terintegralkan di $t=0$ dan batas $\infty$); definisi $\Gamma(1/2) = \sqrt{\pi}$; ketiadaan sifat kontinu sepotong di $t=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{t^{-1/2}\} = \int_0^\infty e^{-st} t^{-1/2}\,dt = \frac{\Gamma(1/2)}{s^{1/2}} = \sqrt{\frac{\pi}{s}}, \quad s > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan substitusi $u = st$ ($t = u/s, dt = du/s$) untuk mereduksi ke bentuk fungsi Gamma $\Gamma(p+1) = \int_0^\infty u^p e^{-u}\,du$ ($p > -1$) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $p = -1/2$, diperoleh $\Gamma(1/2)/s^{1/2} = \sqrt{\pi/s}$ ($s>0$), valid meskipun $\lim_{t\to 0^+} t^{-1/2} = +\infty$. Latihan: hitung $\mathcal{L}\{t^{-1/3}\}$ dalam notasi $\Gamma(2/3)$ dan bandingkan terhadap $t^{-1}$ yang divergen [S4].</p>
  <h4>Batas Cakupan</h4><p>Teori lanjut fungsi Gamma hanya dipakai secukupnya untuk pangkat $p > -1$.</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan pangkat Bab 3 Subbab B ke bilangan real $p > -1$.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $\mathcal{L}\{t^{-1/2}\}$ tidak ada karena melanggar syarat kontinu sepotong di nol.</p>
  </details>

  <details>
  <summary><h3>E. Sifat peluruhan di tak hingga: $\lim_{s\to\infty} F(s) = 0$</h3></summary>

  <p><strong>Catatan:</strong> Memakai syarat perlu sederhana untuk menyaring calon $F(s)$ yang mustahil berasal dari fungsi berorde eksponensial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah fungsi rasional $P(s)/Q(s)$ memenuhi $\lim_{s\to\infty} F(s) = 0$ (yakni $\deg P < \deg Q$).</p>
  <h4>Poin bahasan</h4><p>Batas atas $|F(s)| \le \frac{M}{s - \alpha}$ saat $s \to \infty$; penolakan fungsi seperti $s$, $1$, atau $s/(s+1)$ sebagai invers fungsi biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $f$ memenuhi syarat keberadaan (Subbab 2C), maka $\lim_{s\to\infty} F(s) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum melakukan inversi, bandingkan derajat pembilang dan penyebut pecahan rasional. Bila $\deg P \ge \deg Q$, fungsi bukan transformasi Laplace dari fungsi kontinu sepotong biasa [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi $F(s) = \frac{s^2 + 1}{s^2 + 4}$ memiliki limit $1 \neq 0$ saat $s \to \infty$, sehingga tidak dapat diinvers menjadi fungsi kontinu sepotong berorde eksponensial. Latihan: saring empat fungsi $F(s)$ berikut untuk menentukan mana yang lolos syarat peluruhan [S3].</p>
  <h4>Batas Cakupan</h4><p>Konstanta $1$ merupakan transformasi impuls Dirac $\delta(t)$ yang baru dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi penjaga konsistensi sebelum memasuki pecahan parsial Bab 13 sampai 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pecahan parsial langsung pada pecahan tak wajar $\deg P \ge \deg Q$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat Linearitas dan Transformasi Fungsi Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun tabel inti transformasi Laplace pertama yang mencakup konstanta, pangkat bulat dan real $p > -1$, serta fungsi eksponensial, lalu memadukannya dengan sifat linearitas operator integral.</p>

  <details>
  <summary><h3>A. Sifat linearitas operator $\mathcal{L}$ dan $\mathcal{L}^{-1}$</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan kombinasi linear fungsi waktu menjadi jumlah transformasi masing-masing suku.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan $\mathcal{L}\{c_1 f(t) + c_2 g(t)\} = c_1 F(s) + c_2 G(s)$ beserta domain irisan $s > \max(\alpha_f, \alpha_g)$.</p>
  <h4>Poin bahasan</h4><p>Asal linearitas dari sifat integral tentu; perluasan ke kombinasi $n$ suku; irisan absisa konvergensi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{c_1 f + c_2 g\} = c_1 \mathcal{L}\{f\} + c_2 \mathcal{L}\{g\}$ untuk $s > \max(\alpha_f, \alpha_g)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah setiap suku penjumlahan, tarik konstanta pengali keluar dari operator $\mathcal{L}$, lalu transformasikan satu per satu dan ambil batas bawah $s$ terbesar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = 4 - 3e^{-2t} + 5e^{t}$, diperoleh $F(s) = \frac{4}{s} - \frac{3}{s+2} + \frac{5}{s-1}$ dengan domain irisan $s > \max(0, -2, 1) = 1$. Latihan: hitung $\mathcal{L}\{2e^{3t} - 7 + 4e^{-5t}\}$ beserta domain $s$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Linearitas tidak berlaku untuk hasil kali $\mathcal{L}\{f\cdot g\} \neq \mathcal{L}\{f\}\mathcal{L}\{g\}$.</p>
  <h4>Keterkaitan</h4><p>Digunakan di setiap bab selanjutnya pada Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathcal{L}\{f(t) g(t)\} = F(s) G(s)$ atau lupa mengambil nilai maksimum dari batas bawah $s$.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi fungsi pangkat $t^n$ dan perluasan Gamma</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus $\mathcal{L}\{t^n\} = n!/s^{n+1}$ dengan integrasi parsial berulang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan pola rekursif $\mathcal{L}\{t^n\} = \frac{n}{s} \mathcal{L}\{t^{n-1}\}$ dan menerapkannya pada polinomial.</p>
  <h4>Poin bahasan</h4><p>Integrasi parsial $u = t^n, dv = e^{-st}dt$; suku batas $t^n e^{-st}\to 0$ saat $s>0$; perluasan ke $t^p$ ($p > -1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{t^n\} = \frac{n!}{s^{n+1}}$ ($n \in \mathbb{N}_0, s > 0$); $\mathcal{L}\{t^p\} = \frac{\Gamma(p+1)}{s^{p+1}}$ ($p > -1, s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan eksponen $s$ di penyebut selalu satu tingkat lebih tinggi daripada pangkat $t$, dan pembilangnya adalah $n!$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = 2t^3 - 5t + 6$: $F(s) = 2\cdot\frac{3!}{s^4} - 5\cdot\frac{1!}{s^2} + 6\cdot\frac{1}{s} = \frac{12}{s^4} - \frac{5}{s^2} + \frac{6}{s}$ ($s > 0$). Latihan: hitung $\mathcal{L}\{(t^2 - 1)^2\}$ dan $\mathcal{L}\{t^{3/2}\}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Pangkat $p \le -1$ seperti $t^{-1}$ dan $t^{-2}$ tidak memiliki transformasi Laplace.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan baku pada invers pecahan parsial akar berulang Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $\mathcal{L}\{t^3\} = 3!/s^3$ karena lupa bahwa penyebutnya harus $s^{n+1} = s^4$.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi fungsi eksponensial $e^{at}$ dan $b^{ct}$</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan kasus eksponensial berparameter real $a$ dan mengonversi basis sembarang $b > 0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah $b^{ct}$ menjadi $e^{(c \ln b)t}$ sebelum menerapkan rumus $\mathcal{L}\{e^{at}\} = 1/(s-a)$.</p>
  <h4>Poin bahasan</h4><p>Sifat tanda pada $s - a$ (negatif bila $a > 0$, positif bila $a < 0$); konversi basis $b^t = e^{t\ln b}$; domain $s > a$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{e^{at}\} = \frac{1}{s - a}$ ($s > a$); $\mathcal{L}\{b^{ct}\} = \frac{1}{s - c\ln b}$ ($s > c\ln b$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hati-hati pada tanda $a$: untuk $e^{-5t}$, penyebutnya adalah $s - (-5) = s + 5$ dengan $s > -5$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = 3^{2t} = e^{(2\ln 3)t}$, diperoleh $F(s) = \frac{1}{s - 2\ln 3}$ ($s > 2\ln 3$). Latihan: transformasikan $e^{3t+2} = e^2 e^{3t}$ dan $2^{-t}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Eksponensial kompleks $e^{(a+ib)t}$ dipakai ringkas di Bab 4 untuk menurunkan sinus dan kosinus.</p>
  <h4>Keterkaitan</h4><p>Mendasari teorema pergeseran frekuensi pertama pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda di penyebut sehingga menulis $\mathcal{L}\{e^{-4t}\} = 1/(s-4)$.</p>
  </details>

  <details>
  <summary><h3>D. Kombinasi linear polinomial dan eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Melatih transformasi ekspresi campuran yang memerlukan penyederhanaan aljabar terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan ekspresi seperti $(e^{t} + 2)^2$ atau $(t - e^{-t})^2$ menjadi jumlah suku dasar sebelum mentransformasikan.</p>
  <h4>Poin bahasan</h4><p>Penguraian kuadrat dan pangkat tiga; identitas $e^{at} e^{bt} = e^{(a+b)t}$; penentuan absisa konvergensi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{(e^{at} + e^{bt})^2\} = \frac{1}{s-2a} + \frac{2}{s-a-b} + \frac{1}{s-2b}$ ($s > 2\max(a,b)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ekspansikan perkalian dan pangkat sebelum menerapkan operator $\mathcal{L}$, jangan transformasikan faktor di dalam kurung secara terpisah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = (e^{2t} - 1)^2 = e^{4t} - 2e^{2t} + 1$, diperoleh $F(s) = \frac{1}{s-4} - \frac{2}{s-2} + \frac{1}{s}$ ($s > 4$). Latihan: hitung $\mathcal{L}\{(e^t + e^{-t})^3\}$ beserta syarat $s$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Perkalian silang $t^n e^{at}$ dibahas tersendiri menggunakan pergeseran $s$ pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin aljabar sebelum Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mathcal{L}\{(e^{2t} - 1)^2\} = (1/(s-2) - 1/s)^2$ yang salah besar.</p>
  </details>

  <details>
  <summary><h3>E. Pembacaan mundur awal untuk invers fungsi rasional sederhana</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca mengenali bentuk $1/(s-a)$ dan $1/s^{n+1}$ secara langsung tanpa pecahan parsial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan $\mathcal{L}^{-1}\{F(s)\}$ untuk suku tunggal dengan penyesuaian konstanta faktorial $n!/n!$.</p>
  <h4>Poin bahasan</h4><p>Penyelarasan konstanta $1/s^4 = \frac{1}{3!} \frac{3!}{s^4}$; pengenalan faktor koefisien $c$ pada $\frac{c}{s-a}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{1}{s^n}\right\} = \frac{t^{n-1}}{(n-1)!}$ ($n \ge 1$); $\mathcal{L}^{-1}\left\{\frac{1}{s-a}\right\} = e^{at}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dan bagi dengan $(n-1)!$ bila pembilang belum tepat sama dengan $(n-1)!$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{5}{s^4} - \frac{2}{s+7}$: $f(t) = \frac{5}{6} t^3 - 2e^{-7t}$. Latihan: hitung invers dari $\frac{4}{s^5} + \frac{3}{2s - 6}$ (ingat faktorkan $2$ keluar!) [S1].</p>
  <h4>Batas Cakupan</h4><p>Pecahan berpenyebut hasil kali multi-faktor dibahas mulai Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan refleks dasar invers untuk Bab 12 sampai 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi koefisien $5$ dengan $3! = 6$ saat menginvers $5/s^4$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Transformasi Fungsi Trigonometri dan Hiperbolik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan pasangan transformasi Laplace untuk sinus, kosinus, sinus hiperbolik, dan kosinus hiperbolik baik lewat identitas eksponensial Euler maupun integrasi parsial, lalu melatih penggunaan identitas trigonometri untuk produk dan pangkat.</p>

  <details>
  <summary><h3>A. Penurunan $\mathcal{L}\{\cos kt\}$ dan $\mathcal{L}\{\sin kt\}$</h3></summary>

  <p><strong>Catatan:</strong> Memperoleh dua pasangan trigonometri paling dasar beserta perbedaan pembilangnya ($s$ vs $k$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus Euler $e^{ikt} = \cos kt + i\sin kt$ pada $\mathcal{L}\{e^{ikt}\} = 1/(s-ik)$ lalu memisahkan bagian real dan imajiner.</p>
  <h4>Poin bahasan</h4><p>Rasionalisasi $\frac{1}{s-ik} = \frac{s+ik}{s^2+k^2}$; bagian real menghasilkan $\cos kt$ dan imajiner $\sin kt$; domain $s > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{\cos kt\} = \frac{s}{s^2 + k^2}$ dan $\mathcal{L}\{\sin kt\} = \frac{k}{s^2 + k^2}$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat pembeda visual: kosinus memiliki **$s$** di pembilang (mirip huruf S di co**s**), sedangkan sinus memiliki konstanta **$k$** di pembilang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = 3\cos(4t) - 5\sin(2t)$, diperoleh $F(s) = \frac{3s}{s^2+16} - \frac{10}{s^2+4}$ ($s > 0$). Latihan: verifikasi invers dari $\frac{7}{s^2+9}$ (tulis $7 = \frac{7}{3}\cdot 3$) [S1].</p>
  <h4>Batas Cakupan</h4><p>Bukti integrasi parsial dua kali menjadi latihan pendukung tanpa menggantikan pendekatan Euler yang ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan baku pada Bab 5, 15, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar pembilang sehingga menulis $\mathcal{L}\{\sin 3t\} = s/(s^2+9)$ atau lupa menguadratkan $k$ menjadi $k^2$.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan $\mathcal{L}\{\cosh kt\}$ dan $\mathcal{L}\{\sinh kt\}$</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan definisi eksponensial hiperbolik dan sifat linearitas untuk memperoleh bentuk $s^2 - k^2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan $\cosh kt = (e^{kt}+e^{-kt})/2$ dan $\sinh kt = (e^{kt}-e^{-kt})/2$, lalu menyamakan penyebut.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tanda penyebut: $+k^2$ (trigonometri) versus $-k^2$ (hiperbolik); absisa konvergensi $s > |k|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{\cosh kt\} = \frac{s}{s^2 - k^2}$ dan $\mathcal{L}\{\sinh kt\} = \frac{k}{s^2 - k^2}$ ($s > |k|$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa karena memuat $e^{|k|t}$, batas konvergensi fungsi hiperbolik adalah $s > |k|$, bukan $s > 0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\sinh(3t)$: $\frac{1}{2}\left(\frac{1}{s-3} - \frac{1}{s+3}\right) = \frac{1}{2}\cdot\frac{6}{s^2-9} = \frac{3}{s^2-9}$ ($s > 3$). Latihan: hitung $\mathcal{L}\{4\cosh(2t) - 6\sinh(5t)\}$ beserta domain irisan $s$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas sifat geometri kurva katenari.</p>
  <h4>Keterkaitan</h4><p>Sangat sering muncul bersama akar real berlawanan tanda pada Bab 13 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan syarat konvergensi $s > 0$ untuk $\cosh(2t)$ padahal divergen di $s = 2$.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi fungsi pangkat $\sin^2 kt$ dan $\cos^2 kt$</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan identitas sudut rangkap sebelum menerapkan operator Laplace.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah $\sin^2 kt = \frac{1 - \cos 2kt}{2}$ dan $\cos^2 kt = \frac{1 + \cos 2kt}{2}$ agar menjadi linear.</p>
  <h4>Poin bahasan</h4><p>Identitas sudut rangkap; penjumlahan pecahan menjadi bentuk rasional tunggal; domain $s > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{\sin^2 kt\} = \frac{2k^2}{s(s^2 + 4k^2)}$; $\mathcal{L}\{\cos^2 kt\} = \frac{s^2 + 2k^2}{s(s^2 + 4k^2)}$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap pangkat trigonometri dengan bentuk linear sudut rangkap lebih dahulu; verifikasi hasil dengan identitas $\mathcal{L}\{\sin^2 kt + \cos^2 kt\} = 1/s$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Cek identitas: $\frac{2k^2 + s^2 + 2k^2}{s(s^2+4k^2)} = \frac{s^2+4k^2}{s(s^2+4k^2)} = \frac{1}{s}$. Cocok tepat! Latihan: hitung $\mathcal{L}\{\sinh^2(kt)\}$ dan $\mathcal{L}\{\cos^3 t\}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pangkat kecil ($2$ dan $3$); pangkat umum dapat memakai rekursi pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memperkuat aturan larangan distribusi perkalian pada Bab 3 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menguadratkan $\mathcal{L}\{\sin kt\}$ menjadi $k^2/(s^2+k^2)^2$ saat diminta $\mathcal{L}\{\sin^2 kt\}$.</p>
  </details>

  <details>
  <summary><h3>D. Produk trigonometri $\sin at \cos bt$, $\sin at \sin bt$, dan $\cos at \cos bt$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah perkalian sinus/kosinus berfrekuensi beda menjadi jumlah atau selisih sudut.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas produk-ke-jumlah sebelum memanggil tabel Bab 4A.</p>
  <h4>Poin bahasan</h4><p>Tiga identitas produk-ke-jumlah baku; penanganan kasus khusus $a = b$ (kembali ke sudut rangkap).</p>
  <h4>Definisi &amp; notasi</h4><p>$\sin at \cos bt = \frac{1}{2}[\sin(a+b)t + \sin(a-b)t]$; $\cos at \cos bt = \frac{1}{2}[\cos(a-b)t + \cos(a+b)t]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis terlebih dahulu hasil produk-ke-jumlah, sederhanakan $\sin(-ct) = -\sin(ct)$ dan $\cos(-ct) = \cos(ct)$, lalu transformasikan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\sin(3t)\cos(t) = \frac{1}{2}[\sin(4t) + \sin(2t)]$, diperoleh $F(s) = \frac{1}{2}\left(\frac{4}{s^2+16} + \frac{2}{s^2+4}\right) = \frac{2}{s^2+16} + \frac{1}{s^2+4}$. Latihan: hitung $\mathcal{L}\{\sin(5t)\sin(2t)\}$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Identitas jumlah sudut $\sin(at+\phi)$ dibahas sebagai kasus perluasan latihan pada Subbab 4E.</p>
  <h4>Keterkaitan</h4><p>Menyediakan bahan kasus kuadrat dua faktor berbeda pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $1/2$ pada identitas produk-ke-jumlah.</p>
  </details>

  <details>
  <summary><h3>E. Pergeseran fasa $\sin(\omega t + \phi)$ dan $\cos(\omega t + \phi)$</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan gelombang berfasa awal $\phi$ dalam bentuk kombinasi linear sinus dan kosinus murni.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan $\sin(\omega t + \phi) = \sin\omega t \cos\phi + \cos\omega t \sin\phi$ untuk menghitung transformasinya.</p>
  <h4>Poin bahasan</h4><p>Konstanta tetap $\cos\phi$ dan $\sin\phi$; bentuk rasional tunggal $\frac{s\sin\phi + \omega\cos\phi}{s^2 + \omega^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{\sin(\omega t + \phi)\} = \frac{s\sin\phi + \omega\cos\phi}{s^2 + \omega^2}$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansikan fasa $\phi$ dengan identitas penjumlahan sudut, perlakukan $\sin\phi$ dan $\cos\phi$ sebagai konstanta skalar, lalu transformasikan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\cos(2t - \pi/3) = \frac{1}{2}\cos 2t + \frac{\sqrt{3}}{2}\sin 2t$, diperoleh $F(s) = \frac{s/2 + \sqrt{3}}{s^2 + 4}$. Latihan: tulis balik $F(s) = \frac{3s + 4}{s^2 + 1}$ menjadi $A\cos(t - \phi)$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas diagram fasor rangkaian listrik AC (domain teknik elektro).</p>
  <h4>Keterkaitan</h4><p>Berguna langsung untuk menafsirkan bentuk invers kuadrat Bab 15 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\sin(\omega t + \phi)$ dapat digeser langsung memakai teorema pergeseran waktu tanpa memotong bagian $t < 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Teorema Pergeseran Pertama (Pergeseran Frekuensi $s$)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teorema pergeseran pertama yang mengaitkan perkalian eksponensial $e^{at} f(t)$ di domain waktu dengan translasi variabel $s \to s - a$ di domain frekuensi, baik dalam arah maju maupun invers.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti teorema pergeseran pertama</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan aturan $\mathcal{L}\{e^{at} f(t)\} = F(s - a)$ langsung dari definisi integral.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan $e^{-st} e^{at} = e^{-(s-a)t}$ dan mengidentifikasi daerah konvergensi baru $s > \alpha + a$.</p>
  <h4>Poin bahasan</h4><p>Substitusi variabel $u = s - a$; pergeseran absisa konvergensi dari $\alpha$ menjadi $\alpha + a$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathcal{L}\{f(t)\} = F(s)$ untuk $s > \alpha$, maka $\mathcal{L}\{e^{at} f(t)\} = F(s - a)$ untuk $s > \alpha + a$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) abaikan sementara $e^{at}$ dan cari $F(s) = \mathcal{L}\{f(t)\}$; (2) ganti setiap kemunculan $s$ dengan $(s - a)$; (3) geser syarat domain menjadi $s > \alpha + a$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $\mathcal{L}\{\cos 3t\} = s/(s^2+9)$ ($s>0$), diperoleh $\mathcal{L}\{e^{-2t}\cos 3t\} = \frac{s+2}{(s+2)^2+9}$ untuk $s > -2$. Latihan: buktikan rumus ini langsung dari substitusi $s\to s+2$ pada integral definisi [S1].</p>
  <h4>Batas Cakupan</h4><p>Pergeseran kedua (pergeseran waktu $u_c(t)f(t-c)$) adalah materi Buku 14, bukan Buku 13.</p>
  <h4>Keterkaitan</h4><p>Memperluas seketika seluruh tabel Bab 3 dan 4 ke fungsi teredam eksponensial.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $s$ menjadi $s + a$ saat mengalikan dengan $e^{+at}$ (tanda terbalik).</p>
  </details>

  <details>
  <summary><h3>B. Transformasi $t^n e^{at}$ dan polinomial terboboti eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan pergeseran $s$ pada pangkat bulat $t^n$ untuk memperoleh pecahan berulang $n!/(s-a)^{n+1}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung transformasi ekspresi seperti $t^3 e^{-4t}$ dan $(t^2 + 3t - 1)e^{2t}$.</p>
  <h4>Poin bahasan</h4><p>Pasangan baku $t^n e^{at} \leftrightarrow \frac{n!}{(s-a)^{n+1}}$; penyesuaian tanda $a$; domain $s > a$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{t^n e^{at}\} = \frac{n!}{(s - a)^{n+1}}$ ($n \in \mathbb{N}_0, s > a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dahulu transformasi polinomial tanpa eksponensial, lalu ganti tiap $s$ menjadi $(s-a)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = (t^2 - 4t + 2)e^{3t}$: tanpa $e^{3t}$ didapat $\frac{2}{s^3} - \frac{4}{s^2} + \frac{2}{s}$, maka hasil akhirnya $\frac{2}{(s-3)^3} - \frac{4}{(s-3)^2} + \frac{2}{s-3}$ ($s > 3$). Latihan: hitung $\mathcal{L}\{t^4 e^{-t}\}$ dan $\mathcal{L}\{(t+1)^2 e^{5t}\}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Untuk $t^n$ dikali fungsi trigonometri, kombinasikan Bab 5 dengan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi invers langsung bagi pecahan parsial akar real berulang pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengurai $(s-3)^3$ di penyebut secara tidak perlu saat melakukan transformasi maju.</p>
  </details>

  <details>
  <summary><h3>C. Osilasi teredam $e^{at}\sin(kt)$ dan $e^{at}\cos(kt)$</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pasangan baku untuk solusi getaran teredam dan rangkaian RLC di domain $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah $e^{at}\cos(kt)$ dan $e^{at}\sin(kt)$ ke bentuk $\frac{s-a}{(s-a)^2+k^2}$ dan $\frac{k}{(s-a)^2+k^2}$.</p>
  <h4>Poin bahasan</h4><p>Faktor $e^{at}$ meluruh ($a<0$) atau tumbuh ($a>0$); konsistensi kemunculan $(s-a)$ di pembilang maupun penyebut pada kosinus.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{e^{at}\cos kt\} = \frac{s-a}{(s-a)^2+k^2}$; $\mathcal{L}\{e^{at}\sin kt\} = \frac{k}{(s-a)^2+k^2}$ ($s > a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kosinus teredam, pastikan **kedua** $s$ (di pembilang dan di dalam kuadrat penyebut) diganti dengan $(s - a)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $e^{-3t}\cos(5t)$: $F(s) = \frac{s+3}{(s+3)^2 + 25} = \frac{s+3}{s^2 + 6s + 34}$ ($s > -3$). Latihan: transformasikan $e^{2t}(3\cos 4t - 2\sin 4t)$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas klasifikasi redaman mekanik (underdamped/overdamped) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi target utama teknik melengkapi kuadrat pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $s$ di penyebut dengan $(s+3)$ namun membiarkan pembilang tetap $s$ bukannya $s+3$.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk invers teorema pergeseran pertama</h3></summary>

  <p><strong>Catatan:</strong> Membaca mundur $\mathcal{L}^{-1}\{F(s-a)\} = e^{at} f(t)$ untuk mengekstraksi faktor eksponensial keluar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggeser kembali variabel $s - a \to s$ di dalam operator invers setelah mengeluarkan pengali $e^{at}$.</p>
  <h4>Poin bahasan</h4><p>Notasi praktis $\mathcal{L}^{-1}\{F(s-a)\} = e^{at} \mathcal{L}^{-1}\{F(s)\}$; trik penulisan ulang pembilang $s = (s-a) + a$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{s}{(s+2)^2 + 9}\right\} = \mathcal{L}^{-1}\left\{\frac{(s+2)-2}{(s+2)^2 + 9}\right\} = e^{-2t}\left(\cos 3t - \frac{2}{3}\sin 3t\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Paksa seluruh kemunculan $s$ di pembilang menjadi berbentuk $(s - a)$, pisahkan konstanta sisanya, keluarkan $e^{at}$, lalu invers sisa ekspresi baku [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{2s + 1}{(s-3)^4}$, tulis $2s+1 = 2(s-3) + 7$, sehingga $f(t) = e^{3t}\mathcal{L}^{-1}\left\{\frac{2}{s^3} + \frac{7}{s^4}\right\} = e^{3t}\left(t^2 + \frac{7}{6}t^3\right)$. Latihan: invers $\frac{3s - 5}{(s+1)^2 + 16}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Pecahan kuadrat umum $s^2 + bs + c$ yang belum terfaktorkan dibahas penuh di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama dari sifat transformasi menuju teknik invers Bab 14 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mathcal{L}^{-1}\{s/((s+2)^2+9)\} = e^{-2t}\cos 3t$ dengan melupakan suku $-2$ di pembilang.</p>
  </details>

  <details>
  <summary><h3>E. Kombinasi pergeseran $s$ dengan identitas hiperbolik</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $\mathcal{L}\{e^{at}\cosh(kt)\}$ dan $\mathcal{L}\{e^{at}\sinh(kt)\}$ dengan dua cara berbeda.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil pergeseran $s$ pada Bab 4B terhadap penjabaran langsung menjadi dua eksponensial terpisah.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi $\frac{s-a}{(s-a)^2 - k^2} = \frac{1}{2}\left(\frac{1}{s-(a+k)} + \frac{1}{s-(a-k)}\right)$; domain $s > a + |k|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{e^{at}\cosh kt\} = \frac{s-a}{(s-a)^2 - k^2}$; $\mathcal{L}\{e^{at}\sinh kt\} = \frac{k}{(s-a)^2 - k^2}$ ($s > a + |k|$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pergeseran $s$ untuk ekspresi singkat atau pecah menjadi dua eksponensial bila langsung hendak dicocokkan dengan pecahan parsial [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $e^{t}\sinh(2t)$, pergeseran memberi $\frac{2}{(s-1)^2 - 4} = \frac{2}{(s-3)(s+1)}$ ($s > 3$), identik dengan $\frac{1}{2}\left(\frac{1}{s-3} - \frac{1}{s+1}\right)$. Latihan: verifikasi kesamaan kedua cara untuk $e^{-2t}\cosh(3t)$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fungsi khusus atau deret tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan transformasi aljabar awal sebelum masuk transformasi turunan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa batas konvergensi adalah $s > a + |k|$, bukan $s > a$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Transformasi Turunan dan Persamaan Diferensial Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan teorema transformasi turunan pertama hingga orde-$n$ yang memasukkan syarat awal secara otomatis, serta menerapkannya untuk menurunkan pasangan baru dan menyelesaikan masalah nilai awal berkoefisien konstan sederhana.</p>

  <details>
  <summary><h3>A. Transformasi turunan pertama $\mathcal{L}\{f'(t)\}$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan rumus $\mathcal{L}\{f'(t)\} = s F(s) - f(0^+)$ beserta syarat kekontinuan $f(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan integrasi parsial pada $\int_0^\infty e^{-st} f'(t)\,dt$ dan menjelaskan mengapa $f$ harus kontinu pada $[0, \infty)$.</p>
  <h4>Poin bahasan</h4><p>Integrasi parsial $u = e^{-st}, dv = f'(t)dt$; suku batas $-f(0^+)$; kontribusi lompatan bila $f$ tak kontinu di $c>0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{f'(t)\} = s F(s) - f(0^+)$ untuk $s > \alpha$ (jika $f$ kontinu dan $f'$ kontinu sepotong, keduanya berorde eksponensial $\alpha$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $f(t)$ tidak memiliki lompatan di $(0, \infty)$ sebelum menerapkan rumus tunggal; bila ada lompatan, pecah integral di titik lompatan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan pada $f(t) = \sin(kt)$ ($f(0)=0, f'(t)=k\cos kt$): $k\mathcal{L}\{\cos kt\} = s\frac{k}{s^2+k^2} - 0 \implies \mathcal{L}\{\cos kt\} = \frac{s}{s^2+k^2}$. Latihan: turunkan $\mathcal{L}\{\sin kt\}$ dari $f(t) = \cos(kt)$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Kasus fungsi dengan lompatan Heaviside dianalisis tuntas pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan turunan orde lebih tinggi pada Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus pada suku $-f(0^+)$ atau lupa bahwa rumus standar menuntut $f$ kontinu.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi turunan kedua dan orde-$n$</h3></summary>

  <p><strong>Catatan:</strong> Menggeneralisasi aturan turunan secara rekursif hingga $\mathcal{L}\{f^{(n)}(t)\}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus turunan pertama secara berulang pada $f', f'', \ldots, f^{(n-1)}$ untuk memperoleh ekspresi polinomial $s^n$.</p>
  <h4>Poin bahasan</h4><p>Pola penurunan pangkat $s$ dari $s^n F(s)$ menuju $f^{(n-1)}(0)$; seluruh tanda suku syarat awal negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{f''\} = s^2 F(s) - s f(0) - f'(0)$; $\mathcal{L}\{f^{(n)}\} = s^n F(s) - \sum_{k=0}^{n-1} s^{n-1-k} f^{(k)}(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis suku pertama $s^n F(s)$, lalu kurangkan satu per satu mulai $s^{n-1} f(0)$, $s^{n-2} f'(0)$, hingga $f^{(n-1)}(0)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f'''(t)$ dengan $f(0)=1, f'(0)=-2, f''(0)=4$: $\mathcal{L}\{f'''\} = s^3 F(s) - s^2(1) - s(-2) - 4 = s^3 F(s) - s^2 + 2s - 4$. Latihan: tuliskan $\mathcal{L}\{y^{(4)}\}$ untuk $y(0)=0, y'(0)=1, y''(0)=-1, y'''(0)=2$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Bila syarat awal diberikan di $t_0 \neq 0$, lakukan translasi waktu $u = t - t_0$ terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam aplikasi MNA dasar Bab 18 dan Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menukar pasangan $s f'(0) + f(0)$ padahal seharusnya $s f(0) + f'(0)$.</p>
  </details>

  <details>
  <summary><h3>C. Menurunkan pasangan transformasi baru dari sifat turunan</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan sifat turunan untuk mendapatkan rumus $\mathcal{L}\{\sin^2 kt\}$ atau $\mathcal{L}\{t e^{at}\}$ tanpa integrasi parsial langsung.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih fungsi $f(t)$ yang turunannya memuat bentuk target lalu memecahkan persamaan aljabar untuk $\mathcal{L}\{f\}$.</p>
  <h4>Poin bahasan</h4><p>Strategi diferensiasi balik; contoh $f(t) = \sin^2 kt$ dengan $f'(t) = k\sin 2kt$ dan $f(0)=0$; efisiensi simbolik.</p>
  <h4>Definisi &amp; notasi</h4><p>$s \mathcal{L}\{\sin^2 kt\} - 0 = k \mathcal{L}\{\sin 2kt\} = \frac{2k^2}{s^2 + 4k^2} \implies \mathcal{L}\{\sin^2 kt\} = \frac{2k^2}{s(s^2+4k^2)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek $f(0)$, turunkan $f(t)$ sampai sederhana, transformasikan kedua ruas, lalu bagi dengan $s$ atau $s^2$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = t\sin kt$: $f(0)=0, f'(0)=0$, $f''(t) = 2k\cos kt - k^2 t\sin kt$. Jadi $(s^2+k^2)F(s) = \frac{2ks}{s^2+k^2} \implies F(s) = \frac{2ks}{(s^2+k^2)^2}$. Latihan: turunkan $\mathcal{L}\{t\cos kt\} = \frac{s^2-k^2}{(s^2+k^2)^2}$ dengan cara sama [S3].</p>
  <h4>Batas Cakupan</h4><p>Verifikasi silang dapat dilakukan lewat diferensiasi domain $s$ pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pasangan trigonometri berkuadrat untuk Bab 15 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan nilai $f'(0) = k$ ketika memakai $f(t) = \sin kt$ atau $f(t) = t\cos kt$ ($f'(0)=1$).</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan MNA orde satu dengan transformasi Laplace</h3></summary>

  <p><strong>Catatan:</strong> Mempraktikkan siklus penuh penyelesaian masalah nilai awal linier orde satu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah $y' + ay = g(t)$, $y(0)=y_0$ menjadi $Y(s) = \frac{y_0 + G(s)}{s+a}$ lalu menginversnya.</p>
  <h4>Poin bahasan</h4><p>Pecahan aljabar $Y(s)$; respons transien ($y_0/(s+a)$) vs respons paksa ($G(s)/(s+a)$); verifikasi akhir di ODE.</p>
  <h4>Definisi &amp; notasi</h4><p>$y(t) = y_0 e^{-at} + \mathcal{L}^{-1}\left\{\frac{G(s)}{s+a}\right\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasikan setiap suku, kumpulkan semua $Y(s)$ di ruas kiri, pindahkan syarat awal ke ruas kanan, bagi koefisien $Y(s)$, lalu invers [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan $y' + 2y = e^{-t}$, $y(0)=3$: $(s+2)Y(s) - 3 = \frac{1}{s+1} \implies Y(s) = \frac{3}{s+2} + \frac{1}{(s+1)(s+2)} = \frac{1}{s+1} + \frac{2}{s+2}$. Maka $y(t) = e^{-t} + 2e^{-2t}$. Latihan: selesaikan $y' - 3y = 6$, $y(0) = 1$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Suku pemaksa diskontinu/impulsif dikhususkan bagi Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan pengantar menuju MNA orde dua pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mentransformasikan konstanta pemaksa $6$ menjadi $6/s$ dan malah membiarkannya tetap $6$.</p>
  </details>

  <details>
  <summary><h3>E. Efek syarat awal tak nol pada polinomial pembilang $Y(s)$</h3></summary>

  <p><strong>Catatan:</strong> Memahami struktur aljabar $Y(s) = \frac{P(s)}{Q(s)}$ yang muncul dari MNA orde dua homogen.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mentransformasikan $a y'' + b y' + c y = 0$ beserta $y(0)=y_0, y'(0)=v_0$ hingga memperoleh bentuk rasional baku $Y(s)$.</p>
  <h4>Poin bahasan</h4><p>Polinomial karakteristik $as^2 + bs + c$ di penyebut; polinomial syarat awal $(as+b)y_0 + a v_0$ di pembilang; keterkaitan dengan akar karakteristik Rumpun 02.</p>
  <h4>Definisi &amp; notasi</h4><p>$Y(s) = \frac{(as + b)y_0 + a v_0}{as^2 + bs + c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa pembilang selalu berderajat paling tinggi satu kurangnya dari penyebut sehingga memenuhi $\lim_{s\to\infty} Y(s) = 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' + 4y' + 13y = 0$, $y(0)=2, y'(0)=-1$: $(s^2+4s+13)Y(s) = 2(s+4) - 1 = 2s+7$, sehingga $Y(s) = \frac{2s+7}{(s+2)^2+9}$. Latihan: susun $Y(s)$ untuk $2y'' - 3y' + y = 0$, $y(0)=1, y'(0)=4$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Penerapan lengkap pada MNA tak homogen orde dua dan lebih tinggi diulas pada Bab 18 dan Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan hubungan langsung antara Bab 6 dan invers Bab 13 sampai 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengali $b y_0$ pada suku pertama transformasi $b y'$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Transformasi Integral dan Hubungannya dengan Operator $1/s$</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sifat transformasi integral $\mathcal{L}\{\int_0^t f(\tau)\,d\tau\} = F(s)/s$, bentuk inversnya, serta penggunaannya untuk menyelesaikan persamaan integro-diferensial linier sederhana tanpa memasuki teorema konvolusi umum.</p>

  <details>
  <summary><h3>A. Teorema transformasi integral $\int_0^t f(\tau)\,d\tau$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa integrasi dari $0$ sampai $t$ di domain waktu setara dengan pembagian oleh $s$ di domain frekuensi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Subbab 6A pada fungsi $g(t) = \int_0^t f(\tau)\,d\tau$ dengan $g(0)=0$ dan $g'(t)=f(t)$.</p>
  <h4>Poin bahasan</h4><p>Teorema Dasar Kalkulus; sifat $g(0) = 0$; pembagian oleh $s$ dan syarat konvergensi $s > \max(0, \alpha)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\left\{\int_0^t f(\tau)\,d\tau\right\} = \frac{F(s)}{s}$ untuk $s > \max(0, \alpha)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan batas bawah integral adalah $0$ dan fungsi dummy $\tau$ tidak bercampur dengan batas atas $t$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $\mathcal{L}\{\sin 2t\} = \frac{2}{s^2+4}$, diperoleh $\mathcal{L}\{\int_0^t \sin(2\tau)\,d\tau\} = \frac{2}{s(s^2+4)}$. Cek langsung: $\int_0^t \sin 2\tau\,d\tau = \frac{1-\cos 2t}{2} \to \frac{1}{2}\left(\frac{1}{s}-\frac{s}{s^2+4}\right) = \frac{2}{s(s^2+4)}$. Latihan: hitung transformasi $\int_0^t e^{-3\tau}\,d\tau$ dengan dua cara [S3].</p>
  <h4>Batas Cakupan</h4><p>Bila batas bawah $a \neq 0$, pecah menjadi $\int_0^t - \int_0^a$ dan perlakukan $\int_0^a$ sebagai konstanta.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat transformasi turunan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas domain konvergensi tetap $s > \alpha$ padahal untuk $\alpha < 0$ faktor $1/s$ memaksa $s > 0$.</p>
  </details>

  <details>
  <summary><h3>B. Integral berulang dan pembagian oleh $s^n$</h3></summary>

  <p><strong>Catatan:</strong> Menggeneralisasi teorema integral untuk integrasi bertingkat dua dan tiga kali.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat pembagian oleh $s$ secara berurutan untuk menghitung $\mathcal{L}\left\{\int_0^t \int_0^u f(\tau)\,d\tau\,du\right\}$.</p>
  <h4>Poin bahasan</h4><p>Iterasi operator $1/s$; kaitan dengan $\mathcal{L}^{-1}\{F(s)/s^n\}$; contoh pada fungsi eksponensial dan kosinus.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\left\{\int_0^t \cdots \int_0^{t_2} f(t_1)\,dt_1 \cdots dt_n\right\} = \frac{F(s)}{s^n}$ ($s > \max(0, \alpha)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap satu lapis integral berbatas $0$ sampai variabel terluar menambahkan satu faktor $1/s$ pada hasil transformasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\int_0^t \int_0^u e^{2\tau}\,d\tau\,du$, diperoleh $\frac{1}{s^2(s-2)}$ ($s > 2$). Latihan: invers $\frac{1}{s^2(s+1)}$ dengan dua kali integrasi dari $e^{-t}$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Pengaitan dengan integral konvolusi Cauchy $(t^{n-1}/(n-1)!) * f(t)$ adalah ranah Buku 15.</p>
  <h4>Keterkaitan</h4><p>Memperkuat variasi teknik invers pada Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas integral bertingkat yang memakai variabel sama $t$ sebagai batas maupun integran.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan invers $\mathcal{L}^{-1}\{F(s)/s\} = \int_0^t f(\tau)\,d\tau$</h3></summary>

  <p><strong>Catatan:</strong> Menemukan invers fungsi rasional yang memuat faktor $1/s$ atau $1/s^2$ secara cepat tanpa pecahan parsial panjang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung invers $\frac{1}{s(s^2 + k^2)}$ dan $\frac{1}{s^2(s^2 + k^2)}$ melalui integrasi berurutan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan faktor $1/s$; integrasi tentu dari $0$ hingga $t$; pengecekan silang dengan pecahan parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{F(s)}{s}\right\} = \int_0^t \mathcal{L}^{-1}\{F(s)\}(\tau)\,d\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup faktor $1/s$, invers sisanya menjadi $f(\tau)$, lalu integrasikan terhadap $\tau$ dari $0$ sampai $t$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\frac{1}{s(s^2+9)}$: $\mathcal{L}^{-1}\{\frac{1}{s^2+9}\} = \frac{1}{3}\sin 3\tau$, lalu integrasikan: $\int_0^t \frac{1}{3}\sin 3\tau\,d\tau = \frac{1 - \cos 3t}{9}$. Latihan: invers $\frac{1}{s^2(s+4)}$ dengan dua kali integrasi dan cek via pecahan parsial [S2].</p>
  <h4>Batas Cakupan</h4><p>Untuk faktor $(s-a)$ dengan $a \neq 0$ selain $1/s$, gabungkan dengan pergeseran pertama Bab 5.</p>
  <h4>Keterkaitan</h4><p>Memberi jalan pintas elegan sebelum Bab 13 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengevaluasi batas bawah $\tau = 0$ pada $\int_0^t \cos(k\tau)\,d\tau$ atau $\int_0^t e^{a\tau}\,d\tau$.</p>
  </details>

  <details>
  <summary><h3>D. Penyelesaian persamaan integro-diferensial dasar</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan sifat turunan dan integral secara serentak untuk menyelesaikan ODE yang memuat suku $\int_0^t y(\tau)\,d\tau$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mentransformasikan persamaan seperti $y' + 2y + \int_0^t y(\tau)\,d\tau = 1$ dengan $y(0) = 0$.</p>
  <h4>Poin bahasan</h4><p>Konversi integral menjadi $Y(s)/s$; penyamaan penyebut ke polinomial kuadrat $(s^2+2s+1)Y(s)/s$; invers akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\left\{y' + a y + b\int_0^t y(\tau)\,d\tau\right\} = \left(s + a + \frac{b}{s}\right)Y(s) - y(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasikan langsung seluruh suku (jangan menurunkan persamaan menjadi orde dua secara manual), kumpulkan $Y(s)$, kalikan pembilang dan penyebut dengan $s$, lalu invers [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y' + 2y + \int_0^t y(\tau)\,d\tau = 1$, $y(0)=0$: $\left(s+2+\frac{1}{s}\right)Y(s) = \frac{1}{s} \implies Y(s) = \frac{1}{(s+1)^2}$, sehingga $y(t) = t e^{-t}$. Latihan: selesaikan $y' + 5y + 4\int_0^t y(\tau)\,d\tau = 2$, $y(0) = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Persamaan integral Volterra tipe konvolusi umum $\int_0^t K(t-\tau)y(\tau)\,d\tau$ berada di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh terapan penting sebelum beralih ke sifat perkalian $t^n$ di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan kedua ruas dengan $s$ saat membersihkan pecahan $b/s$ sehingga tersisa $1/s$ liar di penyebut.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan dualitas turunan versus integral domain waktu</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara berdampingan efek diferensiasi ($\times s$) dan integrasi ($\div s$) pada domain frekuensi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih apakah lebih hemat menurunkan atau mengintegrasikan sebuah ekspresi saat mencari transformasi atau invers.</p>
  <h4>Poin bahasan</h4><p>Tabel dualitas operasi domain $t$ dan $s$; peran syarat awal $f(0)$ pada diferensiasi vs ketiadaan konstanta integrasi pada $\int_0^t$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{d}{dt} \leftrightarrow s F(s) - f(0^+)$; $\int_0^t (\cdot)\,d\tau \leftrightarrow \frac{1}{s} F(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel ringkas ini saat meninjau soal campuran agar tidak terbalik antara mengalikan dan membagi dengan $s$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Cek konsistensi: untuk $f(t)=t$, $f'(t)=1 \to s(1/s^2)-0 = 1/s$; $\int_0^t \tau\,d\tau = t^2/2 \to (1/s^2)/s = 1/s^3$. Latihan: lengkapi tabel perbandingan untuk $\cos kt$, $\sin kt$, dan $e^{-t}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Dualitas kebalikannya (operasi pada domain $s$) dibahas khusus pada Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan simetri langsung ke Bab 8 (diferensiasi domain $s$).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan pembagian oleh $s$ dengan diferensiasi terhadap $s$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Diferensiasi dalam Domain $s$ (Perkalian dengan $t^n$)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji teorema diferensiasi transformasi $\mathcal{L}\{t^n f(t)\} = (-1)^n F^{(n)}(s)$, baik untuk menghitung transformasi fungsi perkalian $t^n$ dengan sinus/kosinus maupun untuk membantu mencari invers fungsi rasional yang memuat pangkat kuadrat berulang.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti teorema $\mathcal{L}\{t f(t)\} = -F'(s)$</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan hubungan antara perkalian $t$ di domain waktu dan turunan negatif di domain $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiferensialkan definisi integral $\int_0^\infty e^{-st} f(t)\,dt$ terhadap parameter $s$ di bawah tanda integral.</p>
  <h4>Poin bahasan</h4><p>Aturan Leibniz diferensiasi terhadap parameter $s$; kemunculan faktor $(-t)$ dari $\partial_s e^{-st} = -t e^{-st}$; generalisasi $(-1)^n F^{(n)}(s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{t^n f(t)\} = (-1)^n \frac{d^n}{ds^n} F(s)$ untuk $s > \alpha$ ($n \in \mathbb{N}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari $F(s) = \mathcal{L}\{f(t)\}$ terlebih dahulu, turunkan terhadap $s$ sebanyak $n$ kali, lalu kalikan dengan $(-1)^n$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = t e^{at}$: $F(s) = 1/(s-a) \implies F'(s) = -1/(s-a)^2 \implies -F'(s) = 1/(s-a)^2$, cocok tepat dengan Bab 5B! Latihan: hitung $\mathcal{L}\{t^2 e^{3t}\}$ melalui dua kali diferensiasi terhadap $s$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Justification formal pertukaran limit turunan dan integral dirujuk ke analisis real.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat dualitas Bab 7E dan langsung dipakai pada Subbab 8B sampai 8E.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus $(-1)^n$ ketika $n$ ganjil sehingga hasil transformasi bertanda negatif keliru.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi $t\sin(kt)$, $t\cos(kt)$, $t\sinh(kt)$, dan $t\cosh(kt)$</h3></summary>

  <p><strong>Catatan:</strong> Menghitung rumus baku perkalian $t$ dengan fungsi trigonometri dan hiperbolik.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan hasil bagi untuk menurunkan $k/(s^2+k^2)$ dan $s/(s^2+k^2)$ secara akurat.</p>
  <h4>Poin bahasan</h4><p>Rumus $\frac{2ks}{(s^2+k^2)^2}$ dan $\frac{s^2-k^2}{(s^2+k^2)^2}$; padanan tanda pada versi hiperbolik.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{t\sin kt\} = \frac{2ks}{(s^2+k^2)^2}$; $\mathcal{L}\{t\cos kt\} = \frac{s^2-k^2}{(s^2+k^2)^2}$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanda negatif di depan turunan: $-\frac{d}{ds}\left(\frac{s}{s^2+k^2}\right) = -\frac{(s^2+k^2)-2s^2}{(s^2+k^2)^2} = \frac{s^2-k^2}{(s^2+k^2)^2}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $t\sinh(2t)$: $-\frac{d}{ds}\left(\frac{2}{s^2-4}\right) = \frac{4s}{(s^2-4)^2}$ ($s > 2$). Latihan: verifikasi bahwa $\mathcal{L}\{t\cosh(kt)\} = \frac{s^2+k^2}{(s^2-k^2)^2}$ ($s > |k|$) [S2].</p>
  <h4>Batas Cakupan</h4><p>Kombinasi $t^2 \sin kt$ diolah dengan satu langkah turunan lagi bila diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menjadi senjata kunci untuk menginvers faktor $(s^2+k^2)^2$ pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada pembilang $\mathcal{L}\{t\cos kt\}$ menjadi $k^2 - s^2$ atau melupakan kuadrat penyebut.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan diferensiasi domain $s$ dan pergeseran pertama</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan fungsi kompleks bertipe $t e^{at} \sin(kt)$ atau $t e^{at} \cos(kt)$ dengan urutan yang paling ringkas.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua urutan: (1) cari $\mathcal{L}\{t\sin kt\}$ lalu geser $s \to s-a$; (2) cari $\mathcal{L}\{e^{at}\sin kt\}$ lalu turunkan terhadap $s$.</p>
  <h4>Poin bahasan</h4><p>Komutativitas operator translasi $s \to s-a$ dan turunan $d/ds$; pengurangan beban aljabar dengan memilih urutan (1).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{t e^{at}\sin kt\} = \frac{2k(s-a)}{[(s-a)^2+k^2]^2}$ ($s > a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan diferensiasi domain $s$ pada bentuk paling sederhana sebelum menerapkan translasi $s \to s - a$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $t e^{-t}\cos(2t)$: dari $\frac{s^2-4}{(s^2+4)^2}$, ganti $s \to s+1$ menghasilkan $\frac{(s+1)^2-4}{[(s+1)^2+4]^2} = \frac{s^2+2s-3}{(s^2+2s+5)^2}$ ($s > -1$). Latihan: hitung $\mathcal{L}\{t e^{3t}\sin(4t)\}$ dengan kedua urutan dan cek kecocokannya [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus perkalian Heaviside $t u_c(t)$ (milik Buku 14).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5 dan Bab 8 dalam satu prosedur rapi.</p>
  <h4>Kesalahan umum</h4><p>Melakukan translasi $s-a$ hanya di penyebut tanpa mengganti $s$ di pembilang.</p>
  </details>

  <details>
  <summary><h3>D. Invers menggunakan bentuk $-F'(s)$ untuk logaritma dan $\arctan$</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan diferensiasi domain $s$ secara terbalik untuk menginvers fungsi non-rasional seperti $\ln\left(\frac{s+a}{s+b}\right)$ dan $\arctan(k/s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus $\mathcal{L}^{-1}\{F(s)\} = -\frac{1}{t} \mathcal{L}^{-1}\{F'(s)\}$ untuk mengubah logaritma menjadi pecahan rasional sederhana.</p>
  <h4>Poin bahasan</h4><p>Sifat $\frac{d}{ds}\ln\left(\frac{s+a}{s+b}\right) = \frac{1}{s+a} - \frac{1}{s+b}$; sifat $\frac{d}{ds}\arctan\left(\frac{k}{s}\right) = \frac{-k}{s^2+k^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f(t) = -\frac{1}{t} \mathcal{L}^{-1}\{F'(s)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $F(s)$ terhadap $s$ hingga menjadi fungsi rasional, invers hasilnya, lalu bagi dengan $-t$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \ln\left(\frac{s+3}{s-1}\right)$: $F'(s) = \frac{1}{s+3} - \frac{1}{s-1}$, sehingga $-F'(s) = \frac{1}{s-1} - \frac{1}{s+3}$. Inversnya $e^t - e^{-3t}$, maka $f(t) = \frac{e^t - e^{-3t}}{t}$. Latihan: invers $\arctan(2/s)$ dan $\ln\left(1 + \frac{4}{s^2}\right)$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Pastikan fungsi asal memenuhi $\lim_{s\to\infty} F(s) = 0$ agar hasil bebas dari impuls.</p>
  <h4>Keterkaitan</h4><p>Memperluas teknik invers fungsi transenden sebelum fokus pada rasional Bab 13 sampai 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil invers dengan $-t$ atau lupa mengalikan $F'(s)$ dengan $-1$.</p>
  </details>

  <details>
  <summary><h3>E. Contoh ODE berkoefisien linear $t$: pengantar singkat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana $\mathcal{L}\{t y'(t)\} = -\frac{d}{ds}[sY(s) - y(0)]$ mengubah ODE tertentu menjadi ODE orde satu dalam $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mentransformasikan persamaan sederhana $t y'' + (1-t)y' + y = 0$ atau $y'' + t y' - 2y = 0$ untuk melihat efeknya di domain $s$.</p>
  <h4>Poin bahasan</h4><p>Identitas $\mathcal{L}\{t y'\} = -sY'(s) - Y(s)$; penyederhanaan koefisien $t$ derajat satu; batas kepraktisan dibanding deret daya Buku 08.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{t y'\} = -\frac{d}{ds}[sY(s)-y(0)] = -s Y'(s) - Y(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasikan aturan perkalian saat menurunkan $s Y(s)$ terhadap $s$; perhatikan bahwa $y(0)$ konstan sehingga turunannya nol [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t y' + y = t$ ($y(0)=0$): $(-sY'-Y) + Y = 1/s^2 \implies -sY' = 1/s^2 \implies Y' = -1/s^3 \implies Y(s) = 1/(2s^2) + C$. Karena $\lim_{s\to\infty} Y(s)=0$, $C=0$, sehingga $y(t) = t/2$. Latihan: cek substitusi balik $y(t)=t/2$ ke ODE awal [S3].</p>
  <h4>Batas Cakupan</h4><p>Kajian penuh ODE berkoefisien variabel memakai deret berada pada Rumpun 03 (Buku 08 sampai 12).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterhubungan indah antara Rumpun 03 dan Rumpun 04.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku $-Y(s)$ saat menurunkan hasil kali $s Y(s)$ terhadap $s$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Integrasi dalam Domain $s$ (Pembagian oleh $t$)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teorema integrasi transformasi $\mathcal{L}\{f(t)/t\} = \int_s^\infty F(u)\,du$ beserta syarat keberadaan limit di $t = 0^+$, lalu melatih penggunaannya untuk menghitung transformasi fungsi $\sin(kt)/t$ dan invers terkait.</p>

  <details>
  <summary><h3>A. Pernyataan dan syarat teorema $\mathcal{L}\{f(t)/t\}$</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kondisi perlu di $t = 0^+$ agar pembagian oleh $t$ tidak memicu singularitas tak terintegralkan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa $\lim_{t\to 0^+} f(t)/t$ ada dan berhingga sebelum menghitung $\int_s^\infty F(u)\,du$.</p>
  <h4>Poin bahasan</h4><p>Konvergensi di $t=0^+$ (aturan L'Hopital); variabel dummy integrasi $u$; batas atas $\infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\left\{\frac{f(t)}{t}\right\} = \int_s^\infty F(u)\,du$ ($s > \alpha$), jika $\lim_{t\to 0^+} \frac{f(t)}{t}$ ada dan berhingga [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah wajib: (1) uji limit $f(t)/t$ saat $t\to 0^+$; (2) cari $F(u) = \mathcal{L}\{f(t)\}(u)$; (3) hitung integral tak wajar $\lim_{b\to\infty} \int_s^b F(u)\,du$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = \cos t$, $\lim_{t\to 0^+} (\cos t)/t = \infty$ sehingga teorema **gagal**. Sebaliknya untuk $f(t) = 1 - \cos t$, limitnya $0$ (ada!) sehingga teorema berlaku. Latihan: uji kelayakan teorema bagi $\frac{e^{-t}-1}{t}$, $\frac{\sin 3t}{t}$, dan $\frac{e^{2t}}{t}$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Integral khusus seperti integral eksponensial $E_1(s)$ hanya dikenalkan seperlunya.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebalikan simetris dari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengintegrasikan $F(u)$ untuk $\frac{e^t}{t}$ tanpa menyadari limit di $t=0^+$ bernilai tak hingga.</p>
  </details>

  <details>
  <summary><h3>B. Kasus klasik: $\mathcal{L}\left\{\frac{\sin kt}{t}\right\} = \arctan(k/s)$</h3></summary>

  <p><strong>Catatan:</strong> Menghitung transformasi fungsi sinc dan mengonfirmasi nilai integral Dirichlet $\int_0^\infty \frac{\sin t}{t}\,dt = \pi/2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi $\int_s^\infty \frac{k}{u^2+k^2}\,du$ dan mengambil limit $s \to 0^+$ secara hati-hati.</p>
  <h4>Poin bahasan</h4><p>Limit $\lim_{t\to 0^+} \frac{\sin kt}{t} = k$; antiturunan $\arctan(u/k)$; identitas $\frac{\pi}{2} - \arctan(s/k) = \arctan(k/s)$ untuk $s, k > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\left\{\frac{\sin kt}{t}\right\} = \frac{\pi}{2} - \arctan\left(\frac{s}{k}\right) = \arctan\left(\frac{k}{s}\right)$ ($s > 0, k > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat batas atas $\lim_{u\to\infty} \arctan(u/k) = \pi/2$ (untuk $k>0$) dan kurangkan nilai di batas bawah $u = s$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $k=1$, diperoleh $\int_0^\infty e^{-st}\frac{\sin t}{t}\,dt = \arctan(1/s)$. Menjelang $s \to 0^+$, diperoleh integral Dirichlet terkenal $\int_0^\infty \frac{\sin t}{t}\,dt = \pi/2$. Latihan: hitung $\int_0^\infty e^{-2t}\frac{\sin 3t}{t}\,dt$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Pembuktian rigor pertukaran limit $s \to 0^+$ tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jawaban eksak bagi invers $\arctan(k/s)$ yang cocok dengan Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\int_s^\infty \frac{k}{u^2+k^2}\,du = -\arctan(s/k)$ karena lupa batas atas $\pi/2$.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi $\frac{e^{-at} - e^{-bt}}{t}$ dan $\frac{1 - \cos kt}{t}$</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi dua pasangan penting yang menghasilkan bentuk logaritma domain $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan $\frac{1}{u+a} - \frac{1}{u+b}$ dari $s$ sampai $\infty$ menggunakan sifat $\ln(A) - \ln(B) = \ln(A/B)$.</p>
  <h4>Poin bahasan</h4><p>Penggabungan logaritma $\left[\ln\frac{u+a}{u+b}\right]_s^\infty$; limit $\ln(1) = 0$ di tak hingga; hasil positif $\ln\frac{s+b}{s+a}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\left\{\frac{e^{-at} - e^{-bt}}{t}\right\} = \ln\left(\frac{s+b}{s+a}\right)$; $\mathcal{L}\left\{\frac{1 - \cos kt}{t}\right\} = \frac{1}{2}\ln\left(\frac{s^2+k^2}{s^2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu satukan kedua suku logaritma sebelum mensubstitusikan batas $u \to \infty$, sebab $\ln(u+a)$ sendiri divergen [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\frac{e^{-2t}-e^{-5t}}{t}$, diperoleh $\left[\ln\frac{u+2}{u+5}\right]_s^\infty = 0 - \ln\frac{s+2}{s+5} = \ln\frac{s+5}{s+2}$ ($s > -2$). Latihan: hitung $\mathcal{L}\left\{\frac{1 - e^{-3t}}{t}\right\}$ dan $\int_0^\infty \frac{e^{-t}-e^{-3t}}{t}\,dt = \ln 3$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Hasil ini konsisten dengan invers logaritma di Bab 8 Subbab D.</p>
  <h4>Keterkaitan</h4><p>Membuka cara cepat mengevaluasi integral Frullani melalui limit $s \to 0^+$.</p>
  <h4>Kesalahan umum</h4><p>Mengambil limit $\ln(u+a) - \ln(u+b) = \infty - \infty$ secara terpisah alih-alih menggabungkannya terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Menilai integral tak wajar bernilai nyata memakai nilai $s$</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan transformasi Laplace sebagai alat hitung integral tentu $\int_0^\infty e^{-ct} f(t)\,dt$ tanpa mencari antiturunan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi nilai $s = c$ pada definisi $F(s)$ untuk langsung membaca nilai integral tak wajar.</p>
  <h4>Poin bahasan</h4><p>Substitusi langsung $s = c$ di dalam daerah konvergensi $c > \alpha$; verifikasi syarat konvergensi mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>$\int_0^\infty e^{-ct} g(t)\,dt = \mathcal{L}\{g(t)\}\Big|_{s=c}$ ($c > \alpha$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan faktor peluruh $e^{-ct}$ dalam integral soal terhadap $e^{-st}$, cari $G(s) = \mathcal{L}\{g(t)\}$, lalu substitusikan $s = c$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung $\int_0^\infty t e^{-3t}\sin(4t)\,dt$: pakai $\mathcal{L}\{t\sin 4t\} = \frac{8s}{(s^2+16)^2}$ lalu evaluasi di $s=3$: $\frac{24}{25^2} = \frac{24}{625}$. Latihan: hitung $\int_0^\infty t^2 e^{-2t}\cos t\,dt$ dan $\int_0^\infty e^{-t}\frac{1-\cos t}{t}\,dt$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh mensubstitusikan $s = c$ bila $c \le \alpha$.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional kuat sebelum beralih ke penskalaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan apakah $c > \alpha$ saat mengevaluasi integral seperti $\int_0^\infty e^{-t} e^{2t}\,dt$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan aturan operasi perkalian dan pembagian $t$</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan Bab 8 dan Bab 9 ke dalam satu tabel perbandingan yang tegas dan bebas tertukar tanda.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arah operasi domain $t$ dan domain $s$ antara $\times t$ dan $\div t$.</p>
  <h4>Poin bahasan</h4><p>Kontras $\times t \leftrightarrow -\frac{d}{ds}$ versus $\div t \leftrightarrow \int_s^\infty (\cdot)\,du$; syarat limit di $0^+$ hanya untuk pembagian $t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat aturan inti domain $s$: translasi $s-a$, diferensiasi $-F'(s)$, integrasi $\int_s^\infty F(u)\,du$, dan penskalaan (Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang tabel empat aturan ini sebagai pegangan cepat saat menyelesaikan soal campuran [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $g(t) = \frac{e^{-t}\sin t}{t}$: pakai Bab 9 dulu ($\arctan(1/s)$), lalu Bab 5 ($s \to s+1$), menghasilkan $\arctan\left(\frac{1}{s+1}\right)$ ($s > -1$). Latihan: cari $\mathcal{L}\left\{t e^{-t}\frac{1-\cos t}{t}\right\} = \mathcal{L}\{e^{-t}(1-\cos t)\}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Kasus $f(t)/t^2$ dibatasi sebagai pengayaan latihan lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi rapi ke Bab 10 (penskalaan dan teorema nilai).</p>
  <h4>Kesalahan umum</h4><p>Melakukan integral lalu turunan dengan urutan terbalik pada ekspresi yang sebenarnya langsung saling mencoret.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Sifat Penskalaan dan Perilaku Asimtotik $F(s)$</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan sifat perubahan skala waktu $f(at)$ serta teorema nilai awal dan nilai akhir yang menghubungkan perilaku $f(t)$ di $t \to 0^+$ dan $t \to \infty$ langsung dari limit $s F(s)$ tanpa melakukan transformasi invers.</p>

  <details>
  <summary><h3>A. Teorema perubahan skala waktu $\mathcal{L}\{f(at)\}$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa pemampatan waktu $at$ ($a>1$) memperlebar rentang frekuensi dengan faktor $1/a$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan substitusi $u = at$ pada integral definisi untuk menurunkan $\mathcal{L}\{f(at)\} = \frac{1}{a} F(s/a)$.</p>
  <h4>Poin bahasan</h4><p>Syarat $a > 0$; perubahan absisa konvergensi dari $\alpha$ menjadi $a\alpha$; aplikasi cepat pada $\cos(kt)$ dan $\sin(kt)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{f(at)\} = \frac{1}{a} F\left(\frac{s}{a}\right)$ untuk $a > 0$ dan $s > a\alpha$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari terlebih dahulu $F(s) = \mathcal{L}\{f(t)\}$, ganti tiap $s$ menjadi $s/a$, lalu kalikan seluruhnya dengan $1/a$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $\mathcal{L}\{\cos t\} = \frac{s}{s^2+1}$, diperoleh $\mathcal{L}\{\cos 5t\} = \frac{1}{5}\cdot\frac{s/5}{(s/5)^2+1} = \frac{s}{s^2+25}$. Latihan: terapkan penskalaan pada $e^{-t}$ untuk memperoleh $\mathcal{L}\{e^{-at}\}$ dan pada $\frac{\sin t}{t}$ untuk $\mathcal{L}\{\frac{\sin 4t}{t}\}$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Skala negatif $a < 0$ membalik domain waktu ke $t \le 0$ sehingga tidak berlaku pada transformasi satu sisi.</p>
  <h4>Keterkaitan</h4><p>Memudahkan perhitungan fungsi periodik berskala pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan $a$ alih-alih $1/a$ di depan $F(s/a)$.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk invers sifat penskalaan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $\mathcal{L}^{-1}\{F(bs)\}$ secara cepat tanpa menyusun ulang pecahan dengan koefisien besar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan $\mathcal{L}^{-1}\{F(bs)\} = \frac{1}{b} f(t/b)$ untuk $b > 0$.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran koefisien $b$ dari $(bs + c)$; verifikasi konsistensi terhadap aturan biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\{F(bs)\} = \frac{1}{b} f\left(\frac{t}{b}\right)$ ($b > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang ekspresi sebagai fungsi dari $u = bs$, invers terhadap $u$, lalu ganti $u$ menjadi $t/b$ dan bagi dengan $b$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\frac{1}{(2s+3)^2}$, anggap $F(u) = 1/(u+3)^2 \to t e^{-3t}$. Dengan $b=2$, diperoleh $\frac{1}{2}\left(\frac{t}{2}\right)e^{-3t/2} = \frac{t}{4}e^{-3t/2}$. Cek: faktorkan $4$ keluar memberi $\frac{1}{4(s+3/2)^2} \to \frac{t}{4}e^{-3t/2}$. Latihan: invers $\frac{3s}{9s^2 + 4}$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $b > 0$ real.</p>
  <h4>Keterkaitan</h4><p>Mempercepat invers pecahan berkoefisien utama bukan satu di Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi argumen waktu $t$ menjadi $t/b$ setelah mengalikan hasil dengan $1/b$.</p>
  </details>

  <details>
  <summary><h3>C. Teorema nilai awal: $\lim_{t\to 0^+} f(t) = \lim_{s\to\infty} s F(s)$</h3></summary>

  <p><strong>Catatan:</strong> Memperoleh nilai awal fungsi $f(0^+)$ langsung dari domain $s$ sebagai uji cepat kebenaran hasil transformasi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan limit $s \to \infty$ pada rumus turunan $\mathcal{L}\{f'\} = sF(s) - f(0^+)$ untuk membuktikan teorema nilai awal.</p>
  <h4>Poin bahasan</h4><p>Asumsi $f$ dan $f'$ berorde eksponensial dan $f$ kontinu di sekitar $0^+$; pemakaian untuk memeriksa syarat awal MNA.</p>
  <h4>Definisi &amp; notasi</h4><p>$f(0^+) = \lim_{t\to 0^+} f(t) = \lim_{s\to\infty} s F(s)$ (asalkan limit ada) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan $F(s)$ dengan $s$, lalu ambil limit saat $s \to \infty$ (cukup bandingkan rasio koefisien pangkat tertinggi bila rasional) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Y(s) = \frac{2s+7}{(s+2)^2+9}$ (Subbab 6E), $sY(s) = \frac{2s^2+7s}{s^2+4s+13} \to 2$ saat $s\to\infty$, cocok tepat dengan syarat awal $y(0) = 2$! Latihan: uji nilai awal $f(0^+)$ bagi $\frac{3s+1}{s^2+5s+6}$ dan $\frac{4}{s^2+16}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Gagal diterapkan bila $F(s)$ tak wajar (mengandung suku impuls $\delta(t)$).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi cepat pada Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil $\lim_{s\to\infty} F(s)$ (yang selalu $0$) alih-alih $\lim_{s\to\infty} s F(s)$.</p>
  </details>

  <details>
  <summary><h3>D. Teorema nilai akhir: $\lim_{t\to\infty} f(t) = \lim_{s\to 0^+} s F(s)$</h3></summary>

  <p><strong>Catatan:</strong> Menentukan nilai keadaan tunak (steady-state) bila seluruh kutub $s F(s)$ berada di setengah bidang kiri terbuka.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa syarat letak kutub terlebih dahulu sebelum mengevaluasi $\lim_{s\to 0^+} s F(s)$.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak: semua kutub $s F(s)$ memiliki $\operatorname{Re}(s) < 0$; contoh kegagalan klasik pada $\sin(t)$ dan $e^{t}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lim_{t\to\infty} f(t) = \lim_{s\to 0^+} s F(s)$, **hanya jika** seluruh kutub $s F(s)$ berbagian real negatif [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari terlebih dahulu semua akar penyebut dari $s F(s)$ (setelah mencoret faktor $s$!). Jika ada akar di $\operatorname{Re}(s) \ge 0$ (seperti $\pm i$ atau $+2$), **jangan** pakai teorema ini [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F(s) = \frac{6}{s(s+2)(s+3)}$, $sF(s) = \frac{6}{(s+2)(s+3)}$ memiliki kutub $-2, -3 < 0$, maka $\lim_{t\to\infty} f(t) = \frac{6}{2\cdot 3} = 1$. Sebaliknya pada $F(s) = \frac{1}{s^2+1}$ ($\sin t$), $sF(s)$ berkutub $\pm i$ sehingga limit $0$ palsu padahal $\sin t$ berosilasi! Latihan: periksa syarat dan hitung nilai akhir bagi $\frac{4}{s(s^2+2s+2)}$ dan $\frac{1}{s-1}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan sistem kendali umum dibahas lebih jauh di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Berperan sebagai cek kewajaran utama pada hasil invers Bab 13 sampai 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teorema nilai akhir pada fungsi osilasi $\cos kt$ atau tumbuh $e^{at}$ ($a>0$).</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa cepat perilaku asimtotik untuk audit hasil invers</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan pasangan teorema nilai awal dan nilai akhir untuk menangkap kesalahan aljabar pada $f(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan $f(0^+)$ dan $f(\infty)$ hasil invers dengan limit $sF(s)$ di $\infty$ dan $0^+$.</p>
  <h4>Poin bahasan</h4><p>Uji silang dua ujung domain waktu ($t=0^+$ dan $t\to\infty$); pengecekan turunan awal $f'(0^+) = \lim_{s\to\infty} s(sF(s) - f(0^+))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji 3 detik: (1) $f(0^+) = \lim_{s\to\infty} sF(s)$; (2) $f'(0^+) = \lim_{s\to\infty} s[sF(s) - f(0^+)]$; (3) $f(\infty) = \lim_{s\to 0^+} sF(s)$ (bila stabil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan minimal uji (1) dan (2) setiap kali selesai menginvers pecahan parsial [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Y(s) = \frac{2s+7}{(s+2)^2+9}$: $y(0^+) = 2$; lalu $s[sY(s)-2] = s\cdot\frac{-s-26}{s^2+4s+13} \to -1 = y'(0^+)$, tepat mengonfirmasi syarat awal Bab 6E! Latihan: uji silang $F(s) = \frac{5s-1}{s^2+3s+2}$ terhadap $f(t)$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Hanya uji perlu; tetap lakukan substitusi balik jika ragu pada seluruh rentang $t$.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 17 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Melewati uji $f(0^+)$ sehingga salah tanda konstanta pecahan parsial tidak terdeteksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Transformasi Fungsi Periodik Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus transformasi Laplace untuk fungsi periodik dengan periode $T > 0$ melalui deret geometri, lalu menerapkannya pada gelombang persegi, gelombang gigi gergaji, dan sinus terarah (half-wave rectified).</p>

  <details>
  <summary><h3>A. Penurunan rumus transformasi fungsi periodik berperiode $T$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah integral tak hingga $[0, \infty)$ menjadi integral satu periode $[0, T]$ dikali faktor $\frac{1}{1 - e^{-sT}}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah $\int_0^\infty = \sum_{n=0}^\infty \int_{nT}^{(n+1)T}$, menggeser $t = u + nT$, dan menjumlahkan deret geometri $\sum e^{-nsT}$.</p>
  <h4>Poin bahasan</h4><p>Syarat periodik $f(t+T) = f(t)$ ($t \ge 0$); deret geometri dengan rasio $r = e^{-sT} < 1$ untuk $s > 0$; domain $s > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{f(t)\} = \frac{1}{1 - e^{-sT}} \int_0^T e^{-st} f(t)\,dt$ ($s > 0$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup hitung integral satu periode pertama $I_T(s) = \int_0^T e^{-st} f(t)\,dt$, lalu bagi dengan $(1 - e^{-sT})$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $f(t)$ bernilai $1$ untuk $0\le t<1$ dan $0$ untuk $1\le t<2$ dengan $T=2$, maka $I_2(s) = \int_0^1 e^{-st}\,dt = \frac{1-e^{-s}}{s}$, sehingga $F(s) = \frac{1-e^{-s}}{s(1-e^{-2s})} = \frac{1}{s(1+e^{-s})}$. Latihan: buktikan kesamaan penyederhanaan $(1-e^{-2s}) = (1-e^{-s})(1+e^{-s})$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Invers fungsi periodik berbasis deret step Heaviside berada pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan integral definisi Bab 1 dalam meringkas pola berulang.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $(1 - e^{-sT})$ sehingga hanya menghasilkan transformasi satu pulsa tunggal.</p>
  </details>

  <details>
  <summary><h3>B. Gelombang persegi simetris (square wave)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung transformasi gelombang persegi bernilai $+k$ dan $-k$ dengan periode $T = 2a$ dan menyatakan dalam $\tanh$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi integral satu periode $[0, a]$ dan $[a, 2a]$ lalu menyederhanakan dengan identitas $\tanh(x) = \frac{1-e^{-2x}}{1+e^{-2x}}$.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi selisih kuadrat $1 - e^{-2as} = (1-e^{-as})(1+e^{-as})$; bentuk hiperbolik $\frac{k}{s}\tanh\left(\frac{as}{2}\right)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F(s) = \frac{k}{s} \cdot \frac{1 - e^{-as}}{1 + e^{-as}} = \frac{k}{s}\tanh\left(\frac{as}{2}\right)$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah menjadi dua integral dengan tanda $+k$ dan $-k$, faktorkan $(1 - e^{-as})$, lalu sederhanakan dengan penyebut $(1 - e^{-2as})$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $k=3, a=2$ ($T=4$), diperoleh $F(s) = \frac{3}{s}\cdot\frac{1-e^{-2s}}{1+e^{-2s}} = \frac{3}{s}\tanh(s)$. Cek nilai awal: $\lim_{s\to\infty} sF(s) = 3\tanh(\infty) = 3 = f(0^+)$. Latihan: hitung transformasi gelombang persegi asimetris $+2$ pada $[0,1]$ dan $-1$ pada $[1,3]$ ($T=3$) [S3].</p>
  <h4>Batas Cakupan</h4><p>Penguraian gelombang persegi menjadi deret Fourier merupakan topik analisis Fourier terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyediakan latihan penyederhanaan eksponensial yang kuat.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat menyederhanakan $\int_a^{2a} (-k)e^{-st}\,dt$ sehingga pembilang tidak bisa difaktorkan.</p>
  </details>

  <details>
  <summary><h3>C. Gelombang gigi gergaji (sawtooth wave)</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi transformasi fungsi linear berulang $f(t) = \frac{k}{T} t$ pada $0 \le t < T$ dengan integrasi parsial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\int_0^T t e^{-st}\,dt$ lalu membagi oleh $(1 - e^{-sT})$ dan menyatakan dalam $\coth$ bila simetris.</p>
  <h4>Poin bahasan</h4><p>Antiturunan $\int t e^{-st}dt = -\frac{e^{-st}(st+1)}{s^2}$; pemisahan suku $\frac{k}{Ts^2}$ dan $\frac{k e^{-sT}}{s(1-e^{-sT})}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F(s) = \frac{k}{Ts^2} - \frac{k e^{-sT}}{s(1 - e^{-sT})}$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan suku $\frac{1-e^{-sT}}{s^2}$ dari $\frac{T e^{-sT}}{s}$ setelah integrasi parsial agar langsung saling mencoret dengan penyebut $(1 - e^{-sT})$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(t) = t$ pada $[0, 1)$ ($k=1, T=1$): $I_1(s) = \frac{1 - e^{-s}(s+1)}{s^2}$, sehingga $F(s) = \frac{1}{s^2} - \frac{e^{-s}}{s(1 - e^{-s})}$. Cek nilai awal: $\lim_{s\to\infty} sF(s) = 0 = f(0^+)$. Latihan: hitung transformasi gigi gergaji menurun $f(t) = 1 - t$ pada $[0, 1)$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup respons sistem terhadap input gigi gergaji (ranah Buku 14 dan 15).</p>
  <h4>Keterkaitan</h4><p>Melatih penyederhanaan rasio eksponensial setelah integrasi parsial.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh suku tergabung dalam satu pecahan raksasa sehingga bentuk intuitif $1/s^2 - \ldots$ tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Gelombang segitiga dan penyearah setengah gelombang sinus</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rumus periodik pada fungsi kontinu berbentuk segitiga serta $\sin(\omega t)$ pada setengah periode pertama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung transformasi $f(t) = \sin t$ untuk $0 \le t < \pi$ dan $0$ untuk $\pi \le t < 2\pi$ ($T=2\pi$).</p>
  <h4>Poin bahasan</h4><p>Evaluasi $\int_0^\pi e^{-st}\sin t\,dt = \frac{1+e^{-\pi s}}{s^2+1}$; pencoretan $(1+e^{-\pi s})$ terhadap $(1-e^{-2\pi s})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F(s) = \frac{1}{(s^2+1)(1 - e^{-\pi s})}$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan nilai $\sin\pi = 0$ dan $\cos\pi = -1$ untuk menyederhanakan batas atas, lalu faktorkan $1 - e^{-2\pi s} = (1-e^{-\pi s})(1+e^{-\pi s})$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penyearah gelombang penuh $|\sin t|$ ($T = \pi$), diperoleh $\frac{1+e^{-\pi s}}{(s^2+1)(1-e^{-\pi s})} = \frac{1}{s^2+1}\coth\left(\frac{\pi s}{2}\right)$. Cek: nilai ini lebih besar dari setengah gelombang karena luasnya ganda! Latihan: hitung transformasi gelombang segitiga $f(t) = t$ ($0\le t\le 1$), $2-t$ ($1\le t\le 2$) dengan $T=2$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Pemakaian teknik ini pada rangkaian rectifier listrik merupakan domain teknik elektro.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penguasaan transformasi maju sebelum masuk invers pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira periode penyearah gelombang penuh $|\sin t|$ tetap $2\pi$ padahal sudah menyusut menjadi $\pi$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan empat gelombang periodik utama</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan matriks rujukan ringkas periode, bentuk integral, rumus tertutup, dan cek nilai awal dari keempat gelombang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keakuratan masing-masing rumus tertutup menggunakan teorema nilai awal Bab 10C.</p>
  <h4>Poin bahasan</h4><p>Tabel periode $T$, pembilang, penyebut, dan uji $sF(s) \to f(0^+)$ saat $s \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat identitas kunci: pulsa, persegi, gigi gergaji, dan sinus terarah setengah/penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan limit $e^{-sT} \to 0$ saat $s \to \infty$ untuk melakukan pemeriksaan instan terhadap setiap rumus periodik [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gelombang persegi $+k/-k$: $sF(s) \to k$. Pada $|\sin t|$: $sF(s) = \frac{s}{s^2+1}\coth(\pi s/2) \to 0 = |\sin 0|$. Latihan: buat verifikasi serupa bagi transformasi gelombang segitiga pada latihan Subbab 11D [S3].</p>
  <h4>Batas Cakupan</h4><p>Menerapkan deret step untuk menyelesaikan ODE dengan input periodik berada pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menutup separuh pertama Buku 13 (transformasi maju & sifat) menuju separuh kedua (invers).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa pada limit $s\to\infty$, faktor $e^{-sT} \to 0$ hanya berlaku bila $T > 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Konsep Invers Transformasi Laplace dan Ketunggalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan fondasi konseptual operator invers $\mathcal{L}^{-1}$, menjelaskan makna ketunggalan Lerch hampir di mana-mana, dan menyusun aturan penyaringan serta penguraian awal sebelum masuk pecahan parsial Bab 13 sampai 15.</p>

  <details>
  <summary><h3>A. Definisi formal operator invers dan linearitasnya</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan $f(t) = \mathcal{L}^{-1}\{F(s)\}$ dan memastikan sifat linearitasnya diwarisi dari $\mathcal{L}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan $\mathcal{L}^{-1}\{c_1 F(s) + c_2 G(s)\} = c_1 \mathcal{L}^{-1}\{F(s)\} + c_2 \mathcal{L}^{-1}\{G(s)\}$ pada ekspresi gabungan sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi operasional invers; linearitas $\mathcal{L}^{-1}$; penyesuaian konstanta pengali pembilang agar cocok tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{f(t)\} = F(s) \iff f(t) = \mathcal{L}^{-1}\{F(s)\}$ ($t \ge 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah $F(s)$ menjadi penjumlahan suku-suku baku tabel, keluarkan konstanta bebas, lalu invers masing-masing suku secara terpisah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{3}{s-2} - \frac{5}{s^2+4} + \frac{6}{s^4}$, diperoleh $f(t) = 3e^{2t} - \frac{5}{2}\sin 2t + t^3$. Latihan: hitung $\mathcal{L}^{-1}\left\{\frac{4s}{s^2+9} - \frac{2}{s^3} + \frac{7}{s+5}\right\}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Rumus integral invers kompleks Bromwich tidak digunakan dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan bagi seluruh teknik invers Bab 13 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menginvers perkalian $F(s)G(s)$ sebagai perkalian $f(t)g(t)$.</p>
  </details>

  <details>
  <summary><h3>B. Teorema ketunggalan Lerch dan fungsi nol</h3></summary>

  <p><strong>Catatan:</strong> Menjamin bahwa dua fungsi kontinu yang memiliki transformasi Laplace sama pasti identik pada seluruh $[0, \infty)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti 'unik kecuali pada himpunan titik diskontinuitas berhingga (fungsi nol)' dalam konteks invers.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi nol ($\int_0^t N(\tau)\,d\tau = 0$); pernyataan Teorema Lerch; jaminan ketunggalan bagi fungsi kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathcal{L}\{f(t)\} = \mathcal{L}\{g(t)\}$ untuk semua $s > \alpha$, dan keduanya kontinu pada $[0, \infty)$, maka $f(t) = g(t)$ untuk semua $t \ge 0$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selama solusi ODE dicari dalam ruang fungsi kontinu, hasil pembacaan tabel invers selalu dijamin tunggal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua fungsi $f(t) = e^{-t}$ dan $g(t)$ yang sama persis kecuali $g(2) = 99$ memiliki transformasi Laplace sama $1/(s+1)$, namun hanya $f(t)$ yang kontinu sehingga menjadi invers kanonik. Latihan: jelaskan mengapa teorema ini menjamin tidak ada dua jawaban berbeda saat menginvers pecahan parsial [S4].</p>
  <h4>Batas Cakupan</h4><p>Bukti analitik Teorema Lerch menggunakan aproksimasi Weierstrass tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Memberi legitimasi matematis pada metode pencocokan tabel di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan nilai di satu titik terisolasi menghasilkan transformasi Laplace berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Uji kepatutan pecahan rasional ($\deg P < \deg Q$)</h3></summary>

  <p><strong>Catatan:</strong> Memastikan setiap fungsi rasional memenuhi syarat $\lim_{s\to\infty} F(s) = 0$ sebelum diuraikan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan derajat pembilang $P(s)$ dan penyebut $Q(s)$ serta menandai pecahan tak wajar yang berada di luar domain fungsi biasa.</p>
  <h4>Poin bahasan</h4><p>Pecahan wajar (proper) $\deg P < \deg Q$; pecahan tak wajar (improper) $\deg P \ge \deg Q$; pembagian polinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>$F(s) = \frac{P(s)}{Q(s)} = p_{\text{poli}}(s) + \frac{R(s)}{Q(s)}$ dengan $\deg R < \deg Q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $\deg P < \deg Q$, lanjutkan ke faktorisasi penyebut. Bila $\deg P \ge \deg Q$, laporkan bahwa hasil mengandung suku impuls/turunan impuls (materi Buku 14) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan $\frac{s^3 + 2}{s^2 + 1}$ dibagi menjadi $s + \frac{-s+2}{s^2+1}$, tidak murni berupa fungsi kontinu biasa. Sebaliknya $\frac{s + 2}{s^2 + 1}$ wajar dan langsung dapat diinvers. Latihan: klasifikasikan lima pecahan rasional ke kelompok wajar vs tak wajar [S2].</p>
  <h4>Batas Cakupan</h4><p>Invers suku polinomial $1, s, s^2$ menggunakan impuls Dirac $\delta, \delta'$ dibahas pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan syarat peluruhan Bab 2 Subbab E ke alur kerja invers.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang konstanta $A/(s-1) + B/(s-2)$ pada pecahan berderajat pembilang sama dengan penyebut.</p>
  </details>

  <details>
  <summary><h3>D. Normalisasi koefisien utama penyebut $Q(s)$</h3></summary>

  <p><strong>Catatan:</strong> Memastikan koefisien $s^n$ tertinggi pada $Q(s)$ bernilai satu sebelum faktorisasi dan pemecahan pecahan parsial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi pembilang dan penyebut oleh koefisien utama $c_n$ dari $Q(s)$ agar langsung selaras dengan tabel baku.</p>
  <h4>Poin bahasan</h4><p>Penulisan monik $Q(s) = s^n + b_{n-1}s^{n-1} + \cdots + b_0$; contoh pada $(2s - 3)$ dan $(4s^2 + 9)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{as + b} = \frac{1/a}{s + b/a}$; $\frac{1}{as^2 + b} = \frac{1/a}{s^2 + b/a}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik keluar koefisien utama dari setiap faktor linear atau kuadrat penyebut terlebih dahulu sebelum mencocokkan tabel [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\frac{5}{4s^2 + 9}$, faktorkan $4$ keluar menjadi $\frac{5/4}{s^2 + (3/2)^2} = \frac{5}{6}\cdot\frac{3/2}{s^2+(3/2)^2} \implies f(t) = \frac{5}{6}\sin\left(\frac{3}{2}t\right)$. Latihan: normalisasi dan invers $\frac{7}{3s - 6}$ dan $\frac{2s}{5s^2 + 20}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya langkah persiapan aljabar untuk koefisien real.</p>
  <h4>Keterkaitan</h4><p>Dipakai berulang kali pada Bab 13 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menginvers $\frac{1}{2s+3}$ langsung menjadi $e^{-3t/2}$ dengan melupakan faktor pengali $1/2$ di depan.</p>
  </details>

  <details>
  <summary><h3>E. Peta strategi inversi berdasarkan struktur faktor $Q(s)$</h3></summary>

  <p><strong>Catatan:</strong> Memberikan pohon keputusan praktis untuk memilih bab metode invers yang tepat.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan penyebut $Q(s)$ ke empat kelas: akar real berbeda, akar real berulang, kuadrat tak tereduksi, atau campuran.</p>
  <h4>Poin bahasan</h4><p>Teorema faktorisasi polinomial real atas $\mathbb{R}$; pemilihan Bab 13 (linear beda), Bab 14 (linear ulang), Bab 15 (kuadrat), Bab 16 (lengkapkan kuadrat).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk umum faktorisasi real: $Q(s) = \prod (s - r_i)^{m_i} \prod [(s-a_j)^2 + k_j^2]^{n_j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan $Q(s)$ sehabis-habisnya atas bilangan real menggunakan uji diskriminan $b^2 - 4ac$ pada setiap faktor kuadrat [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $Q(s) = s(s^2+4s+13)(s-1)^2$, cek diskriminan $16-52 = -36 < 0$ (tak tereduksi), sehingga membutuhkan kombinasi Bab 13 ($s$), Bab 14 ($(s-1)^2$), dan Bab 15-16 ($(s+2)^2+9$). Latihan: petakan empat penyebut berbeda ke bab metode invers yang sesuai [S2].</p>
  <h4>Batas Cakupan</h4><p>Kasus akar kompleks berulang berorde tinggi di luar orde dua ditangani singkat di Bab 15E.</p>
  <h4>Keterkaitan</h4><p>Menjadi penunjuk arah langsung bagi Bab 13, 14, 15, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memfaktorkan $s^2 + 4s + 13$ atas $\mathbb{R}$ padahal diskriminannya negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pecahan Parsial untuk Akar Real Berbeda</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan dekomposisi pecahan parsial untuk penyebut yang terurai menjadi faktor-faktor linear real berbeda $(s - r_1)(s - r_2)\cdots(s - r_n)$, dilengkapi metode tutup-tutup Heaviside yang cepat serta uji verifikasi konstanta.</p>

  <details>
  <summary><h3>A. Bentuk dekomposisi dua faktor linear berbeda</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pecahan $\frac{As+B}{(s-r_1)(s-r_2)}$ menjadi jumlah dua suku eksponensial murni.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan sistem koefisien $C_1, C_2$ baik dengan penyamaan koefisien maupun substitusi nilai akar $s = r_1, r_2$.</p>
  <h4>Poin bahasan</h4><p>Ansatz $\frac{C_1}{s-r_1} + \frac{C_2}{s-r_2}$; hubungan $C_1 + C_2$ dengan koefisien $s$ di pembilang; pasangan invers $C_1 e^{r_1 t} + C_2 e^{r_2 t}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{P(s)}{(s-r_1)(s-r_2)} = \frac{C_1}{s-r_1} + \frac{C_2}{s-r_2} \implies f(t) = C_1 e^{r_1 t} + C_2 e^{r_2 t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan kedua ruas dengan $(s-r_1)(s-r_2)$, lalu substitusikan $s = r_1$ untuk mendapat $C_1$ seketika dan $s = r_2$ untuk $C_2$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{5s - 1}{(s-1)(s+2)}$: di $s=1$, $C_1 = 4/3$; di $s=-2$, $C_2 = -11/(-3) = 11/3$. Maka $f(t) = \frac{4}{3}e^t + \frac{11}{3}e^{-2t}$. Cek $f(0) = 15/3 = 5$ (cocok dengan $\lim sF(s) = 5$!). Latihan: invers $\frac{3s+7}{(s+1)(s-3)}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku saat $r_1 \neq r_2$ real.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan untuk metode tutup-tutup umum pada Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur tanda minus saat membagi oleh $(r_2 - r_1)$ ketika $r_2 < r_1$.</p>
  </details>

  <details>
  <summary><h3>B. Metode tutup-tutup (cover-up rule) untuk $n$ faktor berbeda</h3></summary>

  <p><strong>Catatan:</strong> Mempercepat penentuan seluruh konstanta $C_k$ tanpa menulis satu baris sistem persamaan pun.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus $C_k = \left. (s - r_k) F(s) \right|_{s = r_k}$ untuk tiga atau empat faktor linear berbeda.</p>
  <h4>Poin bahasan</h4><p>Asal matematis rumus limit residu sederhana; cara 'menutup' faktor $(s-r_k)$ di penyebut lalu mensubstitusikan $s = r_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_k = \frac{P(r_k)}{\prod_{j \neq k} (r_k - r_j)}$ untuk $k = 1, \ldots, n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup faktor $(s - r_k)$ pada penyebut $F(s)$ dan masukkan $s = r_k$ ke seluruh sisa ekspresi; ulangi untuk setiap akar [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{2s^2 - 3s + 5}{s(s-1)(s+2)}$: $C_0 = \frac{5}{(-1)(2)} = -5/2$; $C_1 = \frac{2-3+5}{(1)(3)} = 4/3$; $C_{-2} = \frac{8+6+5}{(-2)(-3)} = 19/6$. Cek jumlah: $-5/2 + 4/3 + 19/6 = (-15+8+19)/6 = 12/6 = 2$ (tepat sama dengan koefisien $s^2$!). Latihan: invers $\frac{s^2+1}{(s-1)(s-2)(s-3)}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Metode tutup-tutup langsung hanya berlaku penuh bagi faktor linear sederhana tak berulang.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara luas pada penyelesaian MNA Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengevaluasi faktor $s$ di penyebut ketika salah satu akarnya adalah $r_1 = 0$.</p>
  </details>

  <details>
  <summary><h3>C. Uji cepat jumlah konstanta dengan $s \to \infty$ dan $s = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menangkap kesalahan aritmetika tanda atau pecahan sebelum menulis jawaban akhir $f(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa identitas $\sum C_k = \lim_{s\to\infty} s F(s)$ dan evaluasi di satu titik uji $s = s_0$ bukan akar.</p>
  <h4>Poin bahasan</h4><p>Identitas nilai awal $f(0^+) = \sum C_k$; pemilihan titik uji netral seperti $s_0 = 0$ atau $s_0 = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{k=1}^n C_k = \lim_{s\to\infty} s F(s)$; uji tambahan $\sum \frac{C_k}{s_0 - r_k} = F(s_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penjumlahan cepat seluruh $C_k$ setelah selesai menghitung; bila tidak cocok dengan $\lim_{s\to\infty} sF(s)$, pasti ada salah hitung [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F(s) = \frac{4s+2}{(s+1)(s+3)}$, misal keliru mendapat $C_{-1} = -1, C_{-3} = 3$. Jumlahnya $2 \neq 4$, langsung tertangkap! Nilai benar ialah $C_{-1} = -1, C_{-3} = 5$ (jumlah $4$). Latihan: periksa kebenaran tiga konstanta yang diberikan pada sebuah soal buatan [S3].</p>
  <h4>Batas Cakupan</h4><p>Uji jumlah saja belum menjamin bebas kesalahan yang saling meniadakan; tambah satu titik uji $s_0$ bila ragu.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan uji asimtotik Bab 10 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji jumlah ketika mengerjakan tiga atau empat konstanta sekaligus.</p>
  </details>

  <details>
  <summary><h3>D. Mengenali bentuk hiperbolik dari pasangan akar simetris $\pm k$</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi pasangan $C_1 e^{kt} + C_2 e^{-kt}$ menjadi bentuk rapi $A\cosh(kt) + B\sinh(kt)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan pecahan berpenyebut $(s^2 - k^2)$ langsung tanpa perlu memecah menjadi $(s-k)(s+k)$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan $\frac{As+B}{s^2-k^2} = A\frac{s}{s^2-k^2} + \frac{B}{k}\frac{k}{s^2-k^2}$; ekuivalensi ke bentuk eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{As+B}{s^2-k^2}\right\} = A\cosh(kt) + \frac{B}{k}\sinh(kt)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila dua akar real tepat berlawanan tanda ($+k$ dan $-k$), langsung pasangkan ke $\cosh(kt)$ dan $\sinh(kt)$ agar lebih ringkas [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{3s - 8}{s^2 - 4}$, langsung didapat $3\cosh(2t) - 4\sinh(2t)$, ekuivalen dengan $-\frac{1}{2}e^{2t} + \frac{7}{2}e^{-2t}$. Latihan: invers $\frac{5s+6}{s^2-9}$ dalam bentuk hiperbolik dan eksponensial [S2].</p>
  <h4>Batas Cakupan</h4><p>Untuk faktor $s^2 - k^2$ yang muncul bersama faktor lain, pecahan parsial $\frac{As+B}{s^2-k^2}$ tetap boleh dipakai.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Bab 4 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi konstanta $B$ oleh $k$ saat mencocokkan $\sinh(kt)$.</p>
  </details>

  <details>
  <summary><h3>E. Kasus faktor real dengan pergeseran dari pusat bukan nol</h3></summary>

  <p><strong>Catatan:</strong> Mengolah pasangan $(s - a - k)(s - a + k) = (s - a)^2 - k^2$ menjadi $e^{at}\cosh(kt)$ dan $e^{at}\sinh(kt)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan metode tutup-tutup dengan penyederhanaan bentuk teredam hiperbolik.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi kuadrat diskriminan positif $\Delta > 0$ menjadi bentuk $(s-a)^2 - k^2$; kesetaraan dua representasi jawaban.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{s - a}{(s-a)^2 - k^2}\right\} = e^{at}\cosh(kt)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek terlebih dahulu apakah diskriminan $b^2 - 4c$ positif; pilih bentuk eksponensial bila akarnya bulat sederhana, atau hiperbolik tergeser bila akarnya irasional [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F(s) = \frac{s+2}{s^2+4s+1} = \frac{s+2}{(s+2)^2-3}$, langsung didapat $e^{-2t}\cosh(\sqrt{3}t)$ tanpa pecahan akar irasional yang rumit! Latihan: invers $\frac{2s-3}{s^2-2s-4}$ dalam bentuk $e^t(\cosh/\sinh)$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Akar kompleks ($\Delta < 0$) ditangani di Bab 15 dan 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik melengkapi kuadrat yang lebih umum pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyebut $s^2+4s+1$ tak tereduksi hanya karena tidak bisa difaktorkan dengan bilangan bulat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pecahan Parsial untuk Akar Real Berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan dekomposisi pecahan parsial untuk faktor linear berulang $(s - r)^m$ ($m \ge 2$), memadukan aturan tutup-tutup untuk koefisien pangkat tertinggi dengan substitusi dan penyamaan koefisien untuk koefisien lainnya.</p>

  <details>
  <summary><h3>A. Aturan wajib menyertakan seluruh pangkat $1$ hingga $m$</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa faktor $(s - r)^m$ membutuhkan $m$ buah suku terpisah dalam dekomposisi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ansatz pecahan parsial yang benar bagi $(s-r)^2$, $(s-r)^3$, dan kasus campuran bersama faktor linear berbeda.</p>
  <h4>Poin bahasan</h4><p>Ansatz $\frac{A_1}{s-r} + \frac{A_2}{(s-r)^2} + \cdots + \frac{A_m}{(s-r)^m}$; pemetaan langsung ke $t^{k-1}e^{rt}/(k-1)!$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{A_k}{(s-r)^k}\right\} = A_k \frac{t^{k-1}}{(k-1)!} e^{rt}$ ($k = 1, \ldots, m$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jumlah konstanta tak diketahui tepat sama dengan derajat total penyebut $Q(s)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{s+3}{(s-1)(s+2)^3}$, ansatz wajib memiliki empat suku: $\frac{A}{s-1} + \frac{B_1}{s+2} + \frac{B_2}{(s+2)^2} + \frac{B_3}{(s+2)^3}$. Latihan: tuliskan ansatz lengkap beserta rumus invers umumnya bagi $\frac{P(s)}{s^2(s-4)^3}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Faktor kuadrat tak tereduksi berulang dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 dengan kasus multiplisitas $m \ge 2$.</p>
  <h4>Kesalahan umum</h4><p>Hanya menuliskan satu suku $B/(s+2)^3$ sambil melupakan suku $(s+2)^1$ dan $(s+2)^2$.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan koefisien pangkat tertinggi dan metode turunan Heaviside</h3></summary>

  <p><strong>Catatan:</strong> Menemukan $A_m$ secara instan lalu menurunkan $A_{m-1}, A_{m-2}$ melalui diferensiasi terhadap $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus $A_{m-j} = \frac{1}{j!} \left. \frac{d^j}{ds^j} [(s-r)^m F(s)] \right|_{s=r}$ pada $m = 2$ dan $m = 3$.</p>
  <h4>Poin bahasan</h4><p>Koefisien puncak $A_m = [(s-r)^m F(s)]|_{s=r}$; faktor $1/j!$ pada koefisien di bawahnya; efisiensi untuk $m=2, 3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Misal $H(s) = (s-r)^m F(s)$; maka $A_m = H(r)$, $A_{m-1} = H'(r)$, $A_{m-2} = \frac{1}{2!} H''(r)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan $F(s)$ dengan $(s-r)^m$ sehingga faktor berulang habis, evaluasi langsung di $r$ untuk $A_m$, lalu turunkan $H(s)$ untuk suku berikutnya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{3s+1}{(s+1)(s-2)^2}$: $A = \frac{-2}{9}$; $H(s) = \frac{3s+1}{s+1} \implies A_2 = H(2) = \frac{7}{3}$; $H'(s) = \frac{2}{(s+1)^2} \implies A_1 = H'(2) = \frac{2}{9}$. Cek jumlah: $-2/9 + 2/9 = 0$ (cocok dengan $\lim sF(s) = 0$!). Latihan: cari $A_1, A_2, A_3$ bagi $\frac{1}{(s+1)(s-1)^3}$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Bila turunan $H'(s)$ terlalu rumit, beralih ke substitusi nilai bebas (Subbab 14C).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan tutup-tutup Bab 13B ke kasus berulang.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian $1/2!$ ketika mencari $A_{m-2}$ dari $H''(r)$.</p>
  </details>

  <details>
  <summary><h3>C. Strategi hibrida: tutup-tutup + substitusi titik bebas</h3></summary>

  <p><strong>Catatan:</strong> Menghindari perhitungan turunan hasil bagi panjang saat mencari konstanta tersisa pada akar berulang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan koefisien mudah ($A, A_m$) dengan evaluasi identitas pada $s=0$ atau $s \to \infty$.</p>
  <h4>Poin bahasan</h4><p>Pencocokan koefisien pangkat tertinggi ($\lim sF(s)$); substitusi titik sederhana $s=0, 1, -1$; pemeriksaan ulang satu titik uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $F(s) = \frac{3s+1}{(s+1)(s-2)^2}$, setelah $A=-2/9$ dan $A_2=7/3$, langsung pakai $A + A_1 = 0 \implies A_1 = 2/9$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung semua koefisien tutup-tutup dulu ($A$ dan $A_m$), lalu gunakan $\lim_{s\to\infty} sF(s)$ untuk mendapat satu koefisien tanpa sistem persamaan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{s^2+2s+3}{s^2(s-1)}$: di $s=1$, $C=6$; di $s=0$, $A_2 = 3/(-1) = -3$; dari $\lim sF(s) = 1$, $A_1 + C = 1 \implies A_1 = -5$. Maka $f(t) = -5 - 3t + 6e^t$. Latihan: invers $\frac{2s^2+5}{(s+2)^2(s-1)}$ memakai strategi hibrida [S2].</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk jumlah konstanta tak diketahui sampai lima buah.</p>
  <h4>Keterkaitan</h4><p>Lebih cepat dan tahan salah hitung bagi pengerjaan manual dibanding rumus turunan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $s$ yang sama dua kali atau memilih $s$ yang merupakan akar penyebut.</p>
  </details>

  <details>
  <summary><h3>D. Invers cepat dengan pergeseran pertama pada $(s - r)^m$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah langsung $\frac{P(s)}{(s-r)^m}$ (hanya satu akar berulang) menjadi $e^{rt}$ kali polinomial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ulang $P(s)$ dalam pangkat $(s - r)$ melalui ekspansi Taylor/Horner lalu membagi tiap suku oleh $(s-r)^m$.</p>
  <h4>Poin bahasan</h4><p>Tidak perlu pecahan parsial bila hanya ada satu faktor $(s-r)^m$; efisiensi tinggi untuk $m = 3, 4$; kaitan dengan Bab 5D.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(s) = \sum_{j=0}^{m-1} \frac{P^{(j)}(r)}{j!}(s-r)^j \implies \mathcal{L}^{-1}\left\{\frac{P(s)}{(s-r)^m}\right\} = e^{rt} \sum_{j=0}^{m-1} \frac{P^{(j)}(r)}{j!(m-1-j)!} t^{m-1-j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan pembilang $P(s)$ di sekitar $r$, bagi tiap suku dengan $(s-r)^m$, keluarkan $e^{rt}$, lalu invers pangkat $1/s^k$ satu per satu [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{s^2 + 2s + 5}{(s-1)^3}$: $P(1)=8, P'(1)=4, P''(1)/2=1$, sehingga $F(s) = \frac{1}{s-1} + \frac{4}{(s-1)^2} + \frac{8}{(s-1)^3}$, menghasilkan $f(t) = e^t(1 + 4t + 4t^2)$. Latihan: invers $\frac{2s^3 - s + 1}{(s+2)^4}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Berlaku langsung bila penyebut hanya berisi satu faktor $(s-r)^m$.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kembali Bab 5B dan 5D dengan konsep Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membagi $8/(s-1)^3$ menjadi $8t^2 e^t$ tanpa membagi $2! = 2$ (seharusnya $4t^2 e^t$).</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi hasil invers akar berulang terhadap $f(0^+)$ dan $f'(0^+)$</h3></summary>

  <p><strong>Catatan:</strong> Memastikan koefisien $A_1$ dan $A_2$ tidak tertukar dengan memeriksa nilai awal dan turunan awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi $f(0^+)$ dan $f'(0^+)$ secara analitik pada hasil invers lalu membandingkannya dengan limit domain $s$.</p>
  <h4>Poin bahasan</h4><p>Peran khusus: $f(0^+)$ hanya menguji $A_1$ (suku $t e^{rt}$ nol di $0$), sedangkan $f'(0^+)$ langsung menguji $A_2$!</p>
  <h4>Definisi &amp; notasi</h4><p>$f(t) = A_1 e^{rt} + A_2 t e^{rt} + \frac{A_3}{2} t^2 e^{rt} \implies f(0) = A_1, \; f'(0) = r A_1 + A_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan turunan pertama $f'(0)$ untuk memeriksa kebenaran $A_2$ karena pada $t=0$ seluruh suku berfaktor $t$ dan $t^2$ menghilang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(t) = e^t(1 + 4t + 4t^2)$: $f(0)=1$ dan $f'(0)=1+4=5$. Cek dari $F(s)$: $sF(s) \to 1$, lalu $s[sF(s)-1] = s\cdot\frac{5s^2+2s+1}{(s-1)^3} \to 5$. Cocok tepat! Latihan: uji $f(0), f'(0), f''(0)$ pada hasil Subbab 14C [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan menyeluruh jika terdapat banyak faktor berbeda sekaligus.</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur audit mutu Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa $f(0)$ sehingga kesalahan pada koefisien $A_2$ dan $A_3$ lolos begitu saja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pecahan Parsial untuk Faktor Kuadrat Tak Tereduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas dekomposisi pecahan parsial ketika penyebut memuat faktor kuadrat tak tereduksi $(s^2 + k^2)$ atau $(s^2 + bs + c)$ dengan diskriminan negatif, termasuk kasus kombinasi dengan faktor linear dan faktor kuadrat berulang.</p>

  <details>
  <summary><h3>A. Ansatz pembilang linear $As + B$ untuk faktor kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan bentuk dekomposisi baku untuk penyebut kuadrat tak tereduksi agar memiliki derajat tepat sesuai aturan aljabar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pecahan $\frac{As+B}{s^2+k^2}$ dan memisahkannya ke suku kosinus ($s$) dan sinus ($k$).</p>
  <h4>Poin bahasan</h4><p>Alasan perlunya dua konstanta $(A, B)$ di pembilang; pemisahan $\frac{A s}{s^2+k^2} + \frac{B}{k}\cdot\frac{k}{s^2+k^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{P(s)}{(s-r)(s^2+k^2)} = \frac{C}{s-r} + \frac{As+B}{s^2+k^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C$ dulu memakai tutup-tutup di $s = r$, lalu kalikan silang dan samakan koefisien $s^2$ serta konstanta (atau evaluasi di $s=0$) untuk menemukan $A$ dan $B$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{s^2+1}{(s-1)(s^2+4)}$: tutup-tutup memberi $C = 2/5$. Dari $s^2$: $C+A = 1 \implies A = 3/5$. Di $s=0$: $\frac{1}{(-1)(4)} = \frac{2/5}{-1} + \frac{B}{4} \implies -\frac{1}{4} + \frac{2}{5} = \frac{B}{4} \implies \frac{3}{20} = \frac{B}{4} \implies B = \frac{3}{5}$. Hasil: $f(t) = \frac{2}{5}e^t + \frac{3}{5}\cos 2t + \frac{3}{10}\sin 2t$. Latihan: invers $\frac{2s+1}{(s+1)(s^2+9)}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Jika faktor kuadrat berbentuk $s^2 + bs + c$ ($b \neq 0$), lanjutkan ke Bab 16 untuk melengkapi kuadrat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus Bab 13 dan Bab 14 untuk semua polinomial real sederhana.</p>
  <h4>Kesalahan umum</h4><p>Hanya menaruh satu konstanta $B/(s^2+k^2)$ di pembilang sehingga sistem persamaan tidak pernah konsisten.</p>
  </details>

  <details>
  <summary><h3>B. Trik substitusi akar imajiner $s = ik$ pada $(s^2+k^2)$</h3></summary>

  <p><strong>Catatan:</strong> Memperoleh nilai $A$ dan $B$ secara instan dalam satu baris tanpa sistem persamaan linear.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalikan $F(s)$ dengan $(s^2+k^2)$, memasukkan $s = ik$, lalu memisahkan bagian real ($B$) dan bagian imajiner ($kA$).</p>
  <h4>Poin bahasan</h4><p>Aljabar bilangan kompleks dasar ($i^2 = -1$); persamaan $A(ik) + B = H(ik)$; perbandingan bagian real dan imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $H(s) = (s^2 + k^2) F(s)$, maka $B = \operatorname{Re}(H(ik))$ dan $A = \frac{1}{k}\operatorname{Im}(H(ik))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup faktor $(s^2+k^2)$, evaluasi sisa ekspresi pada $s = ik$, rasionalkan penyebut kompleks, lalu baca langsung $A$ dan $B$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F(s) = \frac{s^2+1}{(s-1)(s^2+4)}$ ($k=2$): di $s=2i$, $H(2i) = \frac{-4+1}{2i-1} = \frac{-3(-1-2i)}{5} = \frac{3}{5} + \frac{6}{5}i$. Maka $B = 3/5$ dan $A = (6/5)/2 = 3/5$ - cocok instan dengan Subbab 15A! Latihan: invers $\frac{s+5}{(s+2)(s^2+1)}$ dengan trik $s=i$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Tidak wajib bila siswa lebih nyaman dengan penyamaan koefisien real; berfungsi sebagai metode cepat dan pengecek silang.</p>
  <h4>Keterkaitan</h4><p>Memangkas waktu secara signifikan saat penyebut punya tiga faktor sekaligus.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi bagian imajiner $\operatorname{Im}(H(ik))$ dengan $k$ saat membaca nilai $A$.</p>
  </details>

  <details>
  <summary><h3>C. Perkalian dua faktor kuadrat tak tereduksi $(s^2+a^2)(s^2+b^2)$</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan kasus klasik osilasi ganda dan pelayangan (beating) dengan substitusi sementara $u = s^2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan $\frac{1}{(s^2+a^2)(s^2+b^2)}$ dan $\frac{s}{(s^2+a^2)(s^2+b^2)}$ memakai dekomposisi pada $u = s^2$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $u = s^2$ mengubah derajat empat menjadi derajat dua; syarat $a^2 \neq b^2$; pemisahan suku genap vs ganjil di pembilang.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{(s^2+a^2)(s^2+b^2)} = \frac{1}{b^2 - a^2}\left(\frac{1}{s^2+a^2} - \frac{1}{s^2+b^2}\right)$ ($a^2 \neq b^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah pembilang menjadi bagian hanya mengandung $s^2$ (genap) dan bagian berfaktor $s$ (ganjil), lalu lakukan pecahan parsial dalam variabel $u = s^2$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{s}{(s^2+1)(s^2+9)}$: faktorkan $s$ keluar, pecah $\frac{1}{(u+1)(u+9)} = \frac{1}{8}\left(\frac{1}{u+1} - \frac{1}{u+9}\right)$, kalikan $s$ kembali menghasilkan $\frac{1}{8}(\cos t - \cos 3t)$. Latihan: invers $\frac{1}{(s^2+4)(s^2+16)}$ dan $\frac{s^2+3}{(s^2+1)(s^2+4)}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Bila $a^2 = b^2$, masuk ke kasus kuadrat berulang Subbab 15D.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan efisiensi substitusi aljabar sebelum melakukan ekspansi panjang.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan variabel $s$ ke dalam substitusi $u = s^2$ secara tidak sah pada pembilang berderajat ganjil.</p>
  </details>

  <details>
  <summary><h3>D. Invers faktor kuadrat berulang $(s^2 + k^2)^2$</h3></summary>

  <p><strong>Catatan:</strong> Menguasai pasangan baku yang muncul dari fenomena resonansi murni pada MNA orde dua.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pasangan Bab 8B dan identitas selisih $\sin kt - kt\cos kt$ untuk menginvers $\frac{As+B}{(s^2+k^2)^2}$.</p>
  <h4>Poin bahasan</h4><p>Pasangan $\frac{2ks}{(s^2+k^2)^2} \leftrightarrow t\sin kt$ dan $\frac{2k^3}{(s^2+k^2)^2} \leftrightarrow \sin kt - kt\cos kt$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{s}{(s^2+k^2)^2}\right\} = \frac{t}{2k}\sin kt$; $\mathcal{L}^{-1}\left\{\frac{1}{(s^2+k^2)^2}\right\} = \frac{1}{2k^3}(\sin kt - kt\cos kt)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan pembilang menjadi suku $s$ dan suku konstanta, lalu cocokkan masing-masing dengan dua identitas baku di atas [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan identitas kedua dari Bab 8B: $\frac{1}{s^2+k^2} - \frac{s^2-k^2}{(s^2+k^2)^2} = \frac{2k^2}{(s^2+k^2)^2} \implies \mathcal{L}\{\frac{1}{k}\sin kt - t\cos kt\} = \frac{2k^2}{(s^2+k^2)^2}$. Maka $\mathcal{L}^{-1}\left\{\frac{4}{(s^2+4)^2}\right\} = \frac{1}{4}(\sin 2t - 2t\cos 2t)$. Latihan: invers $\frac{3s - 5}{(s^2+9)^2}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fisika resonansi hanya disinggung singkat sebagai konteks rumus.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil Bab 8 Subbab B pada arah invers.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathcal{L}^{-1}\{1/(s^2+k^2)^2\} = t\cos kt$ dengan melupakan faktor pembagi $2k^3$ dan suku $\sin kt$.</p>
  </details>

  <details>
  <summary><h3>E. Ansatz gabungan untuk $(s^2+k^2)^2$ bersama faktor linear</h3></summary>

  <p><strong>Catatan:</strong> Menyusun dan menyelesaikan sistem pecahan parsial bagi fungsi berderajat lima atau empat yang memuat kuadrat berulang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ansatz $\frac{C}{s-r} + \frac{As+B}{s^2+k^2} + \frac{Ds+E}{(s^2+k^2)^2}$ dan menyelesaikan lima konstanta secara terstruktur.</p>
  <h4>Poin bahasan</h4><p>Penentuan $C$ lewat tutup-tutup; pemanfaatan titik $s = ik$ untuk $(D, E)$ langsung; penyamaan koefisien sisa untuk $(A, B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Total konstanta = $1 + 2 + 2 = 5$, sama dengan derajat penyebut $(s-r)(s^2+k^2)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari $C$ dahulu, substitusi $s = ik$ pada $[(s^2+k^2)^2 F(s)]$ untuk memperoleh $D$ dan $E$, lalu samakan koefisien $s^4$ dan $s^3$ untuk $A$ dan $B$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{1}{s(s^2+1)^2}$: jauh lebih cepat bila memakai sifat integral Bab 7C pada $\frac{1}{(s^2+1)^2}$! Hasilnya $\int_0^t \frac{1}{2}(\sin\tau - \tau\cos\tau)\,d\tau = 1 - \cos t - \frac{t}{2}\sin t$. Latihan: verifikasi hasil yang sama memakai ansatz pecahan parsial penuh [S2].</p>
  <h4>Batas Cakupan</h4><p>Faktor $(s^2+k^2)^m$ ($m\ge 3$) berada di luar kebutuhan standar buku ini.</p>
  <h4>Keterkaitan</h4><p>Memadukan kekuatan Bab 7C dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cara pintas integrasi Bab 7C saat ada faktor $1/s$ di luar $(s^2+k^2)^2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Teknik Melengkapi Kuadrat dan Penyederhanaan Pembilang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani faktor kuadrat umum $s^2 + bs + c$ yang memiliki suku linier ($b \neq 0$) dan diskriminan negatif ($b^2 - 4c < 0$), mengubahnya ke bentuk $(s - a)^2 + k^2$ lalu menyesuaikan pembilang ke kombinasi $(s - a)$ dan $k$.</p>

  <details>
  <summary><h3>A. Algoritma melengkapi kuadrat pada $s^2 + bs + c$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah penyebut kuadrat tak tereduksi menjadi bentuk jumlah dua kuadrat $(s - a)^2 + k^2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $a = -b/2$ dan $k = \sqrt{c - b^2/4}$ serta memverifikasi bahwa hasilnya selalu positif ketika $\Delta < 0$.</p>
  <h4>Poin bahasan</h4><p>Konversi $s^2 + bs + c = (s + b/2)^2 + (c - b^2/4)$; identifikasi pusat geser $a = -b/2$ dan frekuensi sudut $k$.</p>
  <h4>Definisi &amp; notasi</h4><p>$s^2 + bs + c = (s - a)^2 + k^2$, dengan $a = -\frac{b}{2}$ dan $k^2 = c - \frac{b^2}{4} > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis setengah dari koefisien $s$ di dalam kurung $(s + b/2)^2$, lalu kurangkan kuadratnya $(b/2)^2$ dari konstanta $c$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $s^2 + 6s + 25$: setengah dari $6$ adalah $3$, maka $(s+3)^2 + (25 - 9) = (s+3)^2 + 16$ ($a=-3, k=4$). Cek ekspansi: $s^2+6s+9+16 = s^2+6s+25$. Latihan: lengkapi kuadrat untuk $s^2 - 4s + 13$, $s^2 + 2s + 10$, dan $2s^2 + 8s + 26$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Jika koefisien $s^2$ bukan $1$, wajib dinormalisasi lebih dahulu (Subbab 12D).</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat aljabar wajib bagi Subbab 16B sampai 16E.</p>
  <h4>Kesalahan umum</h4><p>Menambah $(b/2)^2$ ke konstanta $c$ bukannya mengurangkannya.</p>
  </details>

  <details>
  <summary><h3>B. Penyelarasan pembilang linear $ps + q$ ke bentuk $p(s - a) + r$</h3></summary>

  <p><strong>Catatan:</strong> Memecah pembilang linear agar langsung cocok dengan $\mathcal{L}\{e^{at}\cos kt\}$ dan $\mathcal{L}\{e^{at}\sin kt\}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ulang $ps + q$ menjadi $p(s - a) + (q + pa)$ lalu membagi suku sisa oleh $k$.</p>
  <h4>Poin bahasan</h4><p>Teknik tambah-dan-kurang $pa$; pemisahan dua suku teredam eksponensial; pencegahan selisih tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{ps + q}{(s-a)^2 + k^2}\right\} = e^{at}\left[p\cos(kt) + \frac{q + pa}{k}\sin(kt)\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan biarkan $s$ berdiri sendiri di pembilang; gantikan langsung $s = (s - a) + a$, sebarkan pengali $p$, lalu gabungkan konstanta bebasnya [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{3s - 2}{s^2 + 6s + 25} = \frac{3s - 2}{(s+3)^2 + 16}$: ganti $s = (s+3) - 3$, maka $3s-2 = 3(s+3) - 11$. Hasil: $e^{-3t}\left(3\cos 4t - \frac{11}{4}\sin 4t\right)$. Latihan: invers $\frac{2s + 5}{s^2 - 4s + 13}$ dan $\frac{-s + 7}{s^2 + 2s + 10}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Pastikan tidak menggeser pembilang tanpa mengekstrak $e^{at}$.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan secara penuh Bab 5C dan 5D.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan $3s/((s+3)^2+16)$ langsung menjadi $3e^{-3t}\cos 4t$ dan melupakan konstanta $-9$ dari $3(s+3)-9$.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan gelombang teredam ke bentuk amplitudo-fasa $A e^{at}\cos(kt - \phi)$</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan kombinasi $c_1\cos kt + c_2\sin kt$ menjadi satu kosinus tunggal beramplitudo dan fasa jelas.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo $A = \sqrt{c_1^2 + c_2^2}$ dan sudut fasa $\phi$ sesuai kuadran $(c_1, c_2)$.</p>
  <h4>Poin bahasan</h4><p>Rumus amplitudo $A$; penentuan kuadran $\tan\phi = c_2/c_1$ (memakai $\operatorname{atan2}(c_2, c_1)$); interpretasi selubung peluruh $A e^{at}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$c_1\cos kt + c_2\sin kt = A\cos(kt - \phi)$, dengan $A = \sqrt{c_1^2 + c_2^2}$ dan $\cos\phi = c_1/A, \sin\phi = c_2/A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda $c_1$ dan $c_2$ untuk menentukan kuadran $\phi$ sebelum memakai fungsi $\arctan$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $e^{-t}(3\cos 2t - 4\sin 2t)$: $A = \sqrt{9+16} = 5$, $\cos\phi = 3/5, \sin\phi = -4/5$ (kuadran IV, $\phi \approx -0{,}9273$ rad), sehingga $y(t) = 5e^{-t}\cos(2t + 0{,}9273)$. Latihan: satukan hasil Subbab 16B ke bentuk amplitudo-fasa [S3].</p>
  <h4>Batas Cakupan</h4><p>Kedua bentuk (jumlah sin/cos maupun amplitudo-fasa) sah; nyatakan jelas satuan radian.</p>
  <h4>Keterkaitan</h4><p>Berhubungan kembali dengan identitas fasa Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menentukan $\phi = \arctan(c_2/c_1)$ tanpa mengoreksi $+\pi$ saat $c_1 < 0$ (kuadran II dan III).</p>
  </details>

  <details>
  <summary><h3>D. Kombinasi pecahan parsial faktor linear dan kuadrat umum</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan invers fungsi rasional orde tiga dengan satu akar real dan satu faktor kuadrat $s^2+bs+c$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan $\frac{P(s)}{(s-r)(s^2+bs+c)}$ lalu melengkapi kuadrat pada suku keduanya.</p>
  <h4>Poin bahasan</h4><p>Penentuan $C$ lewat tutup-tutup; penyusunan $(As+B)$ via penyamaan koefisien; konversi $As+B$ ke bentuk $A(s-a)+r$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F(s) = \frac{C}{s-r} + \frac{As+B}{(s-a)^2+k^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan dekomposisi pecahan parsial terlebih dahulu dalam bentuk asli $s^2+bs+c$, baru lengkapi kuadrat pada langkah terakhir sebelum menginvers [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{s^2+5s+6}{(s+1)(s^2+2s+5)}$: di $s=-1$, $C = \frac{2}{4} = 1/2$. Dari $s^2$: $C+A = 1 \implies A = 1/2$. Di $s=0$: $6/5 = 1/2 + B/5 \implies B = 7/2$. Lalu $\frac{s/2 + 7/2}{(s+1)^2+4} = \frac{(s+1)/2 + 3}{(s+1)^2+4} \to e^{-t}(\frac{1}{2}\cos 2t + \frac{3}{2}\sin 2t)$. Total: $f(t) = e^{-t}\left(\frac{1}{2} + \frac{1}{2}\cos 2t + \frac{3}{2}\sin 2t\right)$. Latihan: invers $\frac{3s}{(s-2)(s^2+4s+13)}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Menjamin konsistensi derajat total penyebut dan pembilang sebelum mencari konstanta.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung dari seluruh rangkaian Bab 13, 15, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba melengkapi kuadrat terlalu awal di dalam penyebut multi-faktor sehingga mempersulit penyamaan koefisien.</p>
  </details>

  <details>
  <summary><h3>E. Kasus faktor kuadrat berulang umum $[(s-a)^2 + k^2]^2$</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan pergeseran pertama Bab 5D dengan identitas resonansi Bab 15D.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ulang pembilang dalam pangkat $(s-a)$, keluarkan $e^{at}$, lalu invers $\frac{p u + r}{(u^2+k^2)^2}$.</p>
  <h4>Poin bahasan</h4><p>Translasi $u = s - a$; pemakaian $\mathcal{L}^{-1}\{u/(u^2+k^2)^2\} = \frac{t}{2k}\sin kt$ dan $\mathcal{L}^{-1}\{1/(u^2+k^2)^2\} = \frac{1}{2k^3}(\sin kt - kt\cos kt)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}^{-1}\left\{\frac{p(s-a) + r}{[(s-a)^2+k^2]^2}\right\} = e^{at}\left[\frac{pt}{2k}\sin kt + \frac{r}{2k^3}(\sin kt - kt\cos kt)\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti $s$ dengan $(s-a)+a$, keluarkan $e^{at}$ agar bentuknya murni menjadi $(s^2+k^2)^2$, lalu terapkan rumus Bab 15D [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{s+2}{(s^2+4s+5)^2} = \frac{s+2}{[(s+2)^2+1]^2}$ ($a=-2, k=1$), langsung didapat $\frac{t}{2} e^{-2t}\sin t$. Latihan: invers $\frac{2s+1}{(s^2+2s+5)^2}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Kasus orde tiga $[(s-a)^2+k^2]^3$ jarang dibutuhkan dan tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan cakupan lengkap semua kemungkinan faktor kuadrat Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira suku $p(s-a)$ di pembilang menghasilkan kosinus alih-alih $t\sin kt$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi Pemakaian Tabel dan Verifikasi Silang Invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh pasangan transformasi dan aturan operasional Buku 13 menjadi panduan pemakaian tabel yang sistematis, dilengkapi prosedur audit silang agar hasil invers bebas dari kesalahan konstanta maupun tanda.</p>

  <details>
  <summary><h3>A. Arsitektur tabel transformasi Laplace baku</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan pasangan inti menjadi empat keluarga agar pencarian cepat dan bebas salah pilih.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan soal baru ke keluarga: (1) polinomial/eksponensial, (2) trigonometri/hiperbolik, (3) pergeseran $s$ & berulang, (4) sifat operasi integral/turunan.</p>
  <h4>Poin bahasan</h4><p>Kamus cepat 12 pasangan paling sering muncul beserta syarat domain $s$; indeks operasi pengubah tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kecocokan mutlak: bentuk eksak pembilang, koefisien utama $1$ pada $s^n$, dan pasangan tanda $\pm k^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi struktur penyebut dahulu (bukan pembilang) untuk menemukan baris tabel yang paling dekat, lalu sesuaikan konstanta pembilang [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(s) = \frac{5}{2s^2 + 18}$: normalisasi menjadi $\frac{5/2}{s^2+9}$ (keluarga 2, sinus), lalu sesuaikan $k=3$ menjadi $\frac{5}{6}\cdot\frac{3}{s^2+9} \to \frac{5}{6}\sin 3t$. Latihan: susun ulang tabel 12 pasangan inti dari ingatan lengkap dengan batas konvergensi $s$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Baris tabel fungsi langkah Heaviside dan impuls Dirac sengaja belum dimasukkan (materi Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman operasional dari Bab 3 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan baris tabel hanya berdasarkan bentuk penyebut sambil mengabaikan pangkat $s$ di pembilang.</p>
  </details>

  <details>
  <summary><h3>B. Memilih metode paling hemat di antara beberapa alternatif</h3></summary>

  <p><strong>Catatan:</strong> Menghindari perhitungan panjang ketika tersedia jalan pintas sifat operasi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi antara pecahan parsial penuh, sifat integral Bab 7C, diferensiasi domain $s$ Bab 8D, dan metode tutup-tutup.</p>
  <h4>Poin bahasan</h4><p>Kriteria pemilihan cepat: faktor $1/s$ (Bab 7C), fungsi $\ln/\arctan$ (Bab 8D), akar linear beda (Bab 13B), faktor tunggal $(s-a)^m$ (Bab 14D).</p>
  <h4>Definisi &amp; notasi</h4><p>Heuristik 10 detik: kenali pola khusus sebelum menjalankan eliminasi linear penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Scan ekspresi selama 10 detik untuk mencari keberadaan $1/s$, $\ln$, $\arctan$, $(s-a)^m$ tunggal, atau substitusi $u = s^2$ sebelum menulis ansatz umum [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F(s) = \frac{1}{s(s^2+4)^2}$, integrasi langsung $\int_0^t \frac{1}{16}(\sin 2\tau - 2\tau\cos 2\tau)\,d\tau$ jauh lebih singkat dibanding sistem linear lima konstanta. Latihan: pilih metode tercepat bagi empat ekspresi $F(s)$ berbeda dan jelaskan alasannya [S2].</p>
  <h4>Batas Cakupan</h4><p>Pada soal yang mewajibkan satu metode tertentu, ikuti instruksi soal dan pakai cara kedua hanya sebagai cek silang.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh keahlian Bab 7, 8, 13, 14, 15, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Selalu menulis ansatz pecahan parsial umum untuk setiap soal tanpa melirik jalan pintas sifat.</p>
  </details>

  <details>
  <summary><h3>C. Uji balik transformasi maju $\mathcal{L}\{f_{\text{hasil}}(t)\} \stackrel{?}{=} F(s)$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara definitif bahwa kandidat invers $f(t)$ benar-benar mengembalikan fungsi $F(s)$ semula.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan transformasi maju terhadap $f(t)$ hasil kerja lalu menyamakan penyebut untuk memastikan identik dengan $F(s)$.</p>
  <h4>Poin bahasan</h4><p>Ketunggalan Lerch (Subbab 12B) menjamin uji balik yang cocok berarti jawaban pasti benar; penggabungan pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{L}\{f_{\text{hasil}}(t)\} = F(s)$ adalah syarat perlu dan cukup untuk kebenaran invers kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil hasil $f(t)$, transformasikan kembali menggunakan tabel, lalu satukan penyebutnya (atau bandingkan pada dua nilai uji $s_1, s_2$ seperti $s=1$ dan $s=2$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil $f(t) = \frac{1}{2}e^{-t} + \frac{1}{2}e^{-t}\cos 2t + \frac{3}{2}e^{-t}\sin 2t$ (Subbab 16D), transformasi ulang memberi $\frac{1}{2(s+1)} + \frac{(s+1)/2 + 3}{(s+1)^2+4} = \frac{s^2+5s+6}{(s+1)(s^2+2s+5)}$, terbukti 100% tepat! Latihan: lakukan uji balik penuh pada hasil Subbab 15A [S1].</p>
  <h4>Batas Cakupan</h4><p>Bila menyamakan penyebut aljabar terlalu panjang, uji numerik pada dua titik $s$ di luar kutub sudah sangat efektif.</p>
  <h4>Keterkaitan</h4><p>Berperan sebagai gerbang kendali mutu tertinggi sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa ulang satu langkah pecahan parsial tanpa melakukan uji balik menyeluruh.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi titik uji $t=0^+$, turunan awal, dan nilai akhir</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan daftar periksa tiga titik untuk mendeteksi anomali pada fungsi invers dalam hitungan detik.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $f(0^+)$, $f'(0^+)$, dan (bila stabil) $f(\infty)$ lalu membandingkannya terhadap limit $sF(s)$.</p>
  <h4>Poin bahasan</h4><p>Tiga rumus cepat Bab 10E; pengecekan tanda negatif dan faktor skala $k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga angka audit: $f(0^+)$, $f'(0^+)$, dan $\lim_{t\to\infty} f(t)$ (hanya bila semua kutub $\operatorname{Re}(s) < 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga angka dari dua sisi (domain $t$ dan domain $s$); jika salah satu berbeda, segera telusuri langkah penyesuaian konstanta pembilang [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(t) = 1 - \cos t - \frac{t}{2}\sin t$ (dari $F(s) = \frac{1}{s(s^2+1)^2}$): $f(0)=0$, $f'(0)=0$. Cek dari $F(s)$: $sF(s) = 1/(s^2+1)^2 \to 0$ dan $s^2F(s) = s/(s^2+1)^2 \to 0$. Latihan: lakukan tiga uji titik bagi $F(s) = \frac{4s+2}{s(s+1)(s+2)}$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Teorema nilai akhir wajib dilewati pada fungsi tak stabil atau osilasi murni.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 17C sebagai pasangan audit cepat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai akhir untuk mengecek fungsi $f(t)$ yang mengandung suku $e^{+t}$ atau $\sin t$.</p>
  </details>

  <details>
  <summary><h3>E. Katalog kesalahan umum paling sering dalam inversi</h3></summary>

  <p><strong>Catatan:</strong> Mencegah lima kekeliruan teknis berulang menjelang evaluasi akhir.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan: lupa faktorial $n!$, salah tanda pergeseran $e^{at}$, lupa suku $(s-r)$ berulang, salah pembilang $\sin/\cos$, dan menginvers pecahan tak wajar.</p>
  <h4>Poin bahasan</h4><p>Tabel diagnostik gejala kesalahan, contoh salah, dan koreksi cepatnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar lima titik rawan utama seluruh proses Bab 12 sampai 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lima butir ini sebagai daftar periksa terakhir setiap kali menuntaskan satu soal transformasi invers [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kesalahan klasik: menulis $\mathcal{L}^{-1}\{s/((s+3)^2+4)\} = e^{-3t}\cos 2t$ (lupa suku $-\frac{3}{2}e^{-3t}\sin 2t$), atau $\mathcal{L}^{-1}\{2/(s-1)^3\} = 2t^2 e^t$ (lupa membagi $2!$). Latihan: perbaiki empat solusi invers yang sengaja diberi cacat tersembunyi [S2].</p>
  <h4>Batas Cakupan</h4><p>Menjaga ketelitian manual maupun dokumentasi langkah kerja.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi studi kasus terpadu di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melewati pemeriksaan akhir karena merasa penjabaran aljabarnya sudah rapi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Terpadu Transformasi Laplace pada MNA Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh materi Buku 13 dalam penyelesaian masalah nilai awal (MNA) linier berkoefisien konstan berinput kontinu (polinomial, eksponensial, trigonometri) tanpa menyentuh fungsi step/impuls Buku 14, konvolusi Buku 15, atau sistem matriks Buku 16.</p>

  <details>
  <summary><h3>A. MNA orde dua berakar real berbeda dengan input eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan siklus penuh dari ODE kontinu sampai verifikasi balik solusi dan syarat awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y'' - 3y' + 2y = 4e^{3t}$ dengan $y(0)=1, y'(0)=0$ menggunakan Bab 6, 13B, dan 17.</p>
  <h4>Poin bahasan</h4><p>Penggabungan polinomial karakteristik dengan faktor input $(s-3)$; penerapan metode tutup-tutup tiga akar ($1, 2, 3$).</p>
  <h4>Definisi &amp; notasi</h4><p>$(s-1)(s-2)Y(s) = s - 3 + \frac{4}{s-3} \implies Y(s) = \frac{s^2 - 6s + 13}{(s-1)(s-2)(s-3)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis langsung $(s^2-3s+2)Y(s) - s y(0) - y'(0) + 3y(0) = G(s)$, samakan penyebut ruas kanan, faktorkan, lalu tutup-tutup [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tutup-tutup: di $s=1$, $C_1 = \frac{1-6+13}{(-1)(-2)} = 4$; di $s=2$, $C_2 = \frac{4-12+13}{(1)(-1)} = -5$; di $s=3$, $C_3 = \frac{9-18+13}{(2)(1)} = 2$. Jadi $y(t) = 4e^t - 5e^{2t} + 2e^{3t}$. Cek: $y(0) = 4-5+2 = 1$, $y'(0) = 4-10+6 = 0$! Latihan: selesaikan $y'' + 5y' + 6y = 2e^{-t}$, $y(0)=0, y'(0)=1$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Input berupa fungsi tangga atau impuls Dirac diserahkan ke Buku 14.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan secara terpadu Bab 6 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan suku $+3y(0)$ yang berasal dari transformasi $-3y'$.</p>
  </details>

  <details>
  <summary><h3>B. MNA orde dua berakar real berulang dengan input polinomial</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan kasus akar kembar dengan strategi hibrida Bab 14C dan memverifikasi hasil terhadap metode koefisien tak tentu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y'' + 4y' + 4y = 4t$ dengan $y(0)=0, y'(0)=0$ hingga bentuk tertutup final.</p>
  <h4>Poin bahasan</h4><p>Faktor penyebut $s^2(s+2)^2$; pemakaian ansatz empat konstanta; identifikasi bagian homogen vs partikular.</p>
  <h4>Definisi &amp; notasi</h4><p>$Y(s) = \frac{4}{s^2(s+2)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode tutup-tutup untuk $A_2$ (di $s=0$) dan $B_2$ (di $s=-2$), lalu pakai simetri atau $\lim sY(s) = 0$ untuk $A_1, B_1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: $A_2 = 1, B_2 = 1$; dari $s^3$: $A_1+B_1=0$; dari $s=1$: $4/9 = A_1 + 1 + B_1/3 + 1/9 \implies 2A_1/3 = -2/3 \implies A_1 = -1, B_1 = 1$. Maka $y(t) = -1 + t + e^{-2t} + t e^{-2t}$. Cek: $y(0) = 0$, $y'(0) = 1 - 2 + 1 = 0$, $y''+4y'+4y = 4t$! Latihan: selesaikan $y'' - 2y' + y = e^t$, $y(0)=1, y'(0)=0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan teorema konvolusi Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara utuh Bab 6 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan suku $B_1/(s+2)$ atau $A_1/s$ saat memfaktorkan $s^2(s+2)^2$.</p>
  </details>

  <details>
  <summary><h3>C. Osilasi teredam dengan gaya pemaksa sinus kontinu</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan respons transien teredam dan respons keadaan tunak (steady-state) langsung dari dekomposisi pecahan parsial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y'' + 2y' + 5y = 10\cos t$ dengan $y(0)=0, y'(0)=0$.</p>
  <h4>Poin bahasan</h4><p>Faktor penyebut $(s^2+1)(s^2+2s+5)$; dekomposisi menjadi suku $\frac{As+B}{s^2+1}$ (steady-state) dan $\frac{Cs+D}{(s+1)^2+4}$ (transien).</p>
  <h4>Definisi &amp; notasi</h4><p>$Y(s) = \frac{10s}{(s^2+1)(s^2+2s+5)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan trik substitusi $s = i$ (Bab 15B) untuk langsung menemukan $A, B$ bagian steady-state, lalu gunakan koefisien $s^3$ dan $s=0$ untuk $C, D$ bagian transien [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Di $s=i$: $H(i) = \frac{10i}{4+2i} = \frac{5i(2-i)}{5} = 1 + 2i$, sehingga $B=1, A=2$. Dari $s^3$: $A+C=0 \implies C=-2$. Di $s=0$: $0 = B + D/5 \implies D = -5$. Bagian transien: $\frac{-2(s+1)-3}{(s+1)^2+4} \to e^{-t}(-2\cos 2t - \frac{3}{2}\sin 2t)$. Total: $y(t) = (2\cos t + \sin t) - e^{-t}(2\cos 2t + \frac{3}{2}\sin 2t)$. Cek: $y(0)=2-2=0$, $y'(0)=1 - (-2+3)=0$. Latihan: selesaikan $y'' + 4y' + 13y = 13\sin 2t$, $y(0)=1, y'(0)=0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Fungsi transfer dan diagram Bode dikhususkan untuk Buku 15.</p>
  <h4>Keterkaitan</h4><p>Memadukan trik kompleks Bab 15B dan melengkapi kuadrat Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan pembilang $(s+1)$ pada bagian transien dengan $s$ murni pada bagian steady-state.</p>
  </details>

  <details>
  <summary><h3>D. Fenomena resonansi murni $y'' + k^2 y = F_0 \sin(kt)$</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana faktor $(s^2+k^2)^2$ memunculkan suku bertumbuh $t\cos(kt)$ secara otomatis tanpa tebakan koefisien tak tentu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y'' + 4y = 8\sin 2t$ dengan $y(0)=0, y'(0)=0$ dan menafsirkan pertumbuhan amplitudonya.</p>
  <h4>Poin bahasan</h4><p>Kemunculan langsung $\frac{16}{(s^2+4)^2}$; pemakaian rumus Bab 15D; ketiadaan kebutuhan menebak bentuk $t(A\cos 2t + B\sin 2t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Y(s) = \frac{16}{(s^2+4)^2} \implies y(t) = \sin 2t - 2t\cos 2t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan langsung ke persamaan domain $s$, lalu cocokkan faktor konstanta terhadap $\mathcal{L}\{\sin kt - kt\cos kt\} = \frac{2k^3}{(s^2+k^2)^2}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $k=2$, $2k^3 = 16$, sehingga langsung didapat $y(t) = \sin 2t - 2t\cos 2t$! Cek: $y(0)=0$, $y'(t) = 2\cos 2t - 2\cos 2t + 4t\sin 2t = 4t\sin 2t \implies y'(0)=0$, dan $y''(t) + 4y(t) = (4\sin 2t + 8t\cos 2t) + (4\sin 2t - 8t\cos 2t) = 8\sin 2t$. Latihan: selesaikan $y'' + 9y = 6\cos 3t$, $y(0)=1, y'(0)=0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Model resonansi terputus akibat beban impulsif/step dibahas pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan praktis metode Laplace pada resonansi dibanding Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathcal{L}^{-1}\{16/(s^2+4)^2\}$ hanya $-2t\cos 2t$ sehingga melanggar syarat $y'(0) = 0$.</p>
  </details>

  <details>
  <summary><h3>E. MNA orde tiga berkoefisien konstan sederhana</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa metode Laplace skala mulus ke persamaan orde tiga tanpa perlu menghafal banyak rumus khusus.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y''' - y'' + y' - y = 0$ dengan $y(0)=1, y'(0)=0, y''(0)=0$.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi $s^3 - s^2 + s - 1 = (s-1)(s^2+1)$; penerapan Bab 15A atau 15B; uji tiga syarat awal $y(0), y'(0), y''(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$(s-1)(s^2+1)Y(s) = s^2 - s + 1 \implies Y(s) = \frac{s^2 - s + 1}{(s-1)(s^2+1)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun transformasi turunan ke-3 sampai ke-1 secara hati-hati dengan seluruh tanda minus, faktorkan penyebut kubik, lalu dekomposisi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tutup-tutup di $s=1$: $C = 1/2$. Dari $s^2$: $C+A = 1 \implies A = 1/2$. Di $s=0$: $-1 = -C + B \implies B = -1/2$. Hasil: $y(t) = \frac{1}{2}(e^t + \cos t - \sin t)$. Cek: $y(0)=1$, $y'(0)=\frac{1}{2}(1-1)=0$, $y''(0)=\frac{1}{2}(1-1)=0$! Latihan: selesaikan $y''' + y' = 2$, $y(0)=0, y'(0)=0, y''(0)=0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian sistem ODE orde tinggi berbentuk matriks dikhususkan bagi Buku 16.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 6B ke aplikasi nyata orde tiga.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mentransformasikan $-y''$ sehingga memicu suku $+sy(0)+y'(0)$ menjadi minus.</p>
  </details>

  <details>
  <summary><h3>F. Batas akhir Buku 13 dan jembatan menuju Buku 14, 15, dan 16</h3></summary>

  <p><strong>Catatan:</strong> Menutup Buku 13 dengan peta jalan tegas bagi pembaca yang siap melanjutkan ke sisa Rumpun 04.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan jenis persoalan Laplace yang tidak lagi bisa diselesaikan dengan alat Buku 13 ke buku lanjutan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Tiga tanda peralihan buku: (1) gaya pemaksa diskontinu/impulsif $\to$ Buku 14; (2) respons sistem/konvolusi $\to$ Buku 15; (3) sistem persamaan berpasangan $\to$ Buku 16.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kelengkapan Rumpun 04: Buku 13 (dasar & invers) $\to$ Buku 14 (step & impuls) $\to$ Buku 15 (konvolusi & transfer) $\to$ Buku 16 (sistem linier).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum melanjutkan ke Buku 14, pastikan pembaca menguasai tiga pilar Buku 13: (1) sifat pergeseran pertama & turunan, (2) seluruh kasus pecahan parsial Bab 13 sampai 16, dan (3) uji balik serta nilai awal/akhir Bab 17 [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menemui $y'' + 4y = u_3(t)$ atau $y'' + 9y = \delta(t-2)$, pembaca langsung diarahkan ke Buku 14. Saat menemui $x' = 2x + y, y' = x + 2y$, pembaca langsung diarahkan ke Buku 16. Latihan: klasifikasikan lima soal ODE Laplace ke Buku 13, 14, 15, atau 16 beserta alasannya [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak memulai definisi fungsi Heaviside maupun konvolusi pada bab penutup ini.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 13 dan mengantar mulus ke Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memodelkan saklar nyala-mati atau tumbukan sesaat memakai fungsi kontinu murni tanpa mempelajari Buku 14.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). John Wiley &amp; Sons. Chapter 6 (The Laplace Transform). ePub ISBN 978-1-119-37792-4; BRV ISBN 978-1-119-25600-7.</li>
  <li><strong>[S2]</strong> Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning. Chapter 7 (The Laplace Transform, Sections 7.1-7.2). ISBN 978-1-305-96572-0.</li>
  <li><strong>[S3]</strong> Kreyszig, E., Kreyszig, H., &amp; Norminton, E. J. (2011). <em>Advanced Engineering Mathematics</em> (10th ed.). John Wiley &amp; Sons. Chapter 6 (Laplace Transforms). ISBN 978-0-470-45836-5.</li>
  <li><strong>[S4]</strong> Spiegel, M. R. (1965). <em>Schaum's Outline of Laplace Transforms</em>. McGraw-Hill. ISBN 0-070-60231-X.</li>
</ul>
