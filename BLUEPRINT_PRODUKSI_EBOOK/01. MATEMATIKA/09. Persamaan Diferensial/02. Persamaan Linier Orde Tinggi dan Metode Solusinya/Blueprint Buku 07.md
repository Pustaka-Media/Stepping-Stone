<h1>Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> respon khusus persamaan linier koefisien konstan tak homogen — metode koefisien tak tentu, pemaksa polinom, eksponensial, trigonometri, gabungan, pemaksa periodik umum (deret Fourier), resonansi murni maupun orde tinggi, frekuensi kritis, faktor magnifikasi, dan batas aman getaran terpaksa; metode variasi parameter menjadi milik Buku 05, pemaksaan sistem matriks menjadi milik Buku 19, dan penerapan sirkuit serta getaran teknik mendalam menjadi milik rumpun 09.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan tak homogen</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan anatomi persamaan diferensial linier orde dua koefisien konstan tak homogen $a y'' + b y' + c y = g(x)$, prinsip superposisi solusi umum $y = y_h + y_p$, dan pemicu awal resonansi.</p>

  <details>
  <summary><h3>A. Anatomi operator linier dan suku pemaksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan operator diferensial linier $L[y] = a y'' + b y' + c y$ dari suku pemaksa $g(x)$ serta mengklasifikasikan persamaan sebagai homogen ($g(x) \equiv 0$) atau tak homogen ($g(x) \not\equiv 0$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku $a y'' + b y' + c y = g(x)$ dengan $a \neq 0$ dan koefisien konstan $a, b, c \in \mathbb{R}$.</li>
    <li>Makna fisis suku pemaksa $g(x)$ sebagai masukan eksternal atau gaya dorong luar.</li>
    <li>Syarat kelinieran operator $L[c_1 y_1 + c_2 y_2] = c_1 L[y_1] + c_2 L[y_2]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator linier orde dua didefinisikan oleh $L[y] = a y'' + b y' + c y$. Suku bebas $g(x)$ di ruas kanan disebut suku pemaksa (forcing function). Bila $g(x) = 0$ untuk seluruh selang $I$, persamaan disebut homogen; selain itu disebut tak homogen. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengenali apakah sebuah persamaan termasuk lingkup buku ini, ikuti pemeriksaan struktural berikut:</p>
  <ul>
    <li>Pindahkan seluruh suku yang memuat $y, y', y''$ ke ruas kiri dan suku murni fungsi $x$ ke ruas kanan.</li>
    <li>Pastikan pangkat $y, y', y''$ adalah 1 dan tidak ada perkalian antar-turunan seperti $y y'$.</li>
    <li>Periksa bahwa koefisien $a, b, c$ berupa bilangan konstan, bukan fungsi $x$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada persamaan $y'' - 3y' + 2y = 6x$, operator homogennya adalah $L[y] = y'' - 3y' + 2y$ ($a=1, b=-3, c=2$) dan suku pemaksanya adalah $g(x) = 6x$. Persamaan karakteristik $r^2 - 3r + 2 = 0$ berakar $r_1 = 1, r_2 = 2$.</p>
  <ul>
    <li>Identifikasi $a, b, c, g(x)$ pada $2y'' + 5y' - 3y = 4e^{-x} + 1$.</li>
    <li>Tentukan apakah $y'' + y y' = \sin x$ linier tak homogen; jelaskan alasan penolakannya.</li>
    <li>Tulis ulang $y'' = 9x - 4y$ ke bentuk baku $L[y] = g(x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas identifikasi bentuk baku dan suku pemaksa; penentuan solusi khusus $y_p$ dikerjakan pada Bab 2 dan seterusnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi subbab B (Prinsip superposisi dan struktur solusi umum) serta prasyarat seluruh bab buku ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan tersering adalah menganggap suku konstan seperti $+7$ pada $y'' + 4y + 7 = 0$ sebagai bagian homogen; konstanta harus dipindah menjadi $g(x) = -7$.</p>

  </details>

  <details>
  <summary><h3>B. Prinsip superposisi untuk solusi umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan struktur solusi umum $y(x) = y_h(x) + y_p(x)$ dengan tepat dua konstanta sembarang pada persamaan orde dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian $L[y_h + y_p] = L[y_h] + L[y_p] = 0 + g(x) = g(x)$.</li>
    <li>Peran $y_h$ (solusi komplementer) membawa seluruh konstanta integrasi $C_1, C_2$.</li>
    <li>Keunikan $y_p$ tidak mutlak, tetapi selisih dua solusi khusus $y_{p1} - y_{p2}$ selalu merupakan solusi homogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum persamaan tak homogen $L[y] = g(x)$ dinyatakan sebagai $y(x) = y_h(x) + y_p(x)$, di mana $y_h = C_1 y_1 + C_2 y_2$ memenuhi $L[y_h] = 0$ dan $y_p$ adalah satu solusi khusus tanpa konstanta bebas yang memenuhi $L[y_p] = g(x)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menggabungkan solusi komplementer dan solusi khusus:</p>
  <ul>
    <li>Selesaikan persamaan homogen $L[y] = 0$ lebih dulu untuk memperoleh $y_h(x)$.</li>
    <li>Cari satu fungsi $y_p(x)$ yang memenuhi $L[y_p] = g(x)$.</li>
    <li>Jumlahkan keduanya: $y(x) = y_h(x) + y_p(x)$, lalu baru terapkan syarat awal bila ada.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y'' - 3y' + 2y = 6x$, $y_h = C_1 e^x + C_2 e^{2x}$ dan $y_p = 3x + \frac{9}{2}$. Uji substitusi: $y_p' = 3$, $y_p'' = 0$, sehingga $0 - 3(3) + 2(3x + \frac{9}{2}) = -9 + 6x + 9 = 6x$. Solusi umum: $y(x) = C_1 e^x + C_2 e^{2x} + 3x + \frac{9}{2}$.</p>
  <ul>
    <li>Tunjukkan bahwa jika $y_{p1} = 3x + \frac{9}{2}$ dan $y_{p2} = 3x + \frac{9}{2} + 5e^x$ keduanya solusi $y'' - 3y' + 2y = 6x$, selisihnya memenuhi $L[y] = 0$.</li>
    <li>Diberikan $y_h = C_1 \cos 2x + C_2 \sin 2x$ dan $y_p = 2e^x$ untuk $y'' + 4y = 10e^x$, tuliskan solusi umum dan terapkan $y(0) = 3, y'(0) = 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik mencari $y_p$ secara sistematis (dibahas di Bab 2) atau variasi parameter (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan pemisahan $L[y] = g(x)$ dari subbab A dan menjadi fondasi penerapan syarat awal pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menerapkan syarat awal $y(0), y'(0)$ kepada $y_h$ saja sebelum menambahkan $y_p$; konstanta $C_1, C_2$ akan keliru.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi substitusi solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji keabsahan setiap kandidat $y_p$ melalui substitusi langsung dan identitas koefisien pada kedua ruas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung turunan $y_p'$ dan $y_p''$ secara cermat.</li>
    <li>Menyamakan koefisien suku sejenis di ruas kiri dan kanan.</li>
    <li>Memeriksa apakah residu $L[y_p] - g(x)$ identik nol untuk semua $x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Residu substitusi didefinisikan sebagai $R(x) = L[y_p(x)] - g(x)$. Fungsi $y_p$ adalah solusi khusus yang sah jika dan hanya jika $R(x) \equiv 0$ pada seluruh selang definisi $g(x)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi empat langkah:</p>
  <ul>
    <li>Hitung $y_p'(x)$ dan $y_p''(x)$ secara berurutan.</li>
    <li>Substitusikan $y_p, y_p', y_p''$ ke ruas kiri $L[y]$.</li>
    <li>Kelompokkan suku sejenis (konstan, polinom, eksponensial, trigonometri).</li>
    <li>Pastikan selisih $L[y_p] - g(x)$ tepat nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kandidat $y_p = 2e^x$ pada $y'' + 4y = 10e^x$: $y_p' = 2e^x$, $y_p'' = 2e^x$. Maka $L[y_p] = 2e^x + 4(2e^x) = 10e^x = g(x)$, sehingga $R(x) \equiv 0$. Sebaliknya, kandidat $y_p = e^x$ memberi residu $R(x) = -5e^x \neq 0$.</p>
  <ul>
    <li>Verifikasi apakah $y_p = \frac{1}{2}x\sin x$ memenuhi $y'' + y = \cos x$.</li>
    <li>Temukan konstanta $A$ agar $y_p = Ae^{3x}$ memberi residu nol pada $y'' - 4y = 15e^{3x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada uji substitusi solusi khusus; kesalahan pemilihan tebakan awal dibahas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Memeriksa hasil superposisi dari subbab B sebelum menarik makna fisis pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lalai mengecek suku konstan saat $g(x) = 6x$: banyak pembaca menulis $y_p = 3x$ padahal residunya $-9 \neq 0$.</p>

  </details>

  <details>
  <summary><h3>D. Respon transien dan respon tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku jangka pendek ($y_h$) dari perilaku jangka panjang ($y_p$) berdasarkan tanda bagian real akar karakteristik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar karakteristik dengan $\text{Re}(r_i) < 0$ menyebabkan $y_h(t) \to 0$ saat $t \to \infty$.</li>
    <li>Makna $y_p(t)$ sebagai respon keadaan tunak (steady-state response).</li>
    <li>Kapan solusi homogen tidak meluruh (sistem tak teredam).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila semua akar persamaan karakteristik memiliki bagian real negatif, $y_h(t)$ disebut solusi transien karena $\lim_{t \to \infty} y_h(t) = 0$. Bagian $y_p(t)$ yang bertahan saat $t$ besar disebut respon tunak. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi perilaku asimtotik:</p>
  <ul>
    <li>Tentukan semua akar karakteristik $r_1, r_2$ dari $ar^2 + br + c = 0$.</li>
    <li>Periksa tanda $\text{Re}(r_1)$ dan $\text{Re}(r_2)$.</li>
    <li>Jika keduanya negatif, simpulkan bahwa $y(t) \approx y_p(t)$ untuk $t$ besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 2y' + 10y = 26\cos 3t$, akar karakteristiknya adalah $r = -1 \pm 3i$. Karena $\text{Re}(r) = -1 < 0$, bagian transien $y_h = e^{-t}(C_1 \cos 3t + C_2 \sin 3t) \to 0$ saat $t \to \infty$. Solusi tunak $y_p(t)$ mendominasi untuk $t \gg 1$.</p>
  <ul>
    <li>Tentukan apakah $y'' + 4y = 8\sin t$ memiliki respon transien yang meluruh.</li>
    <li>Pada $y'' + 0{,}5y' + 4y = 10\cos 2t$, taksir waktu saat amplitudo transien turun di bawah $1\%$ nilai awal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis stabilitas umum sistem otonom tidak dibahas; fokus hanya pada perbandingan transien-tunak persamaan linier tak homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi umum subbab B–C dengan aplikasi getaran terpaksa pada Bab 15–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y_p(t)$ selalu mendominasi pada sistem tanpa redaman ($b = 0$); tanpa redaman, $y_h(t)$ tetap berosilasi selamanya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan awal memilih bentuk tebakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keluarga fungsi pemaksa (polinom, eksponensial, sinus/kosinus) dan menyusun hipotesis awal $y_p$ secara intuitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat ketertutupan turunan: turunan polinom tetap polinom, turunan $e^{\alpha x}$ tetap kelipatan $e^{\alpha x}$, turunan sinus/kosinus menghasilkan kombinasi keduanya.</li>
    <li>Mengapa fungsi seperti $\ln x$ atau $\tan x$ tidak cocok untuk koefisien tak tentu.</li>
    <li>Menyusun daftar suku lengkap hingga orde nol untuk pemaksa polinom.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga UC (undetermined coefficients) adalah himpunan fungsi yang seluruh turunan berurutan ke-$k$-nya ($k \geq 0$) merentang ruang vektor berdimensi hingga: polinom, $e^{\alpha x}$, $\sin\beta x$, $\cos\beta x$, serta jumlah dan hasil kalinya. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan seleksi awal bentuk tebakan:</p>
  <ul>
    <li>Daftar semua turunan berulang dari $g(x)$.</li>
    <li>Abaikan koefisien numerik dan kumpulkan seluruh fungsi basis yang berbeda.</li>
    <li>Periksa apakah himpunan basis tersebut berhingga; jika ya, koefisien tak tentu berlaku.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $g(x) = 3x^2$, turunan berulangnya adalah $6x$ dan $6$, sehingga basis lengkapnya adalah $\{x^2, x, 1\}$ dan tebakan awal adalah $y_p = Ax^2 + Bx + C$. Untuk $g(x) = \sec x$, turunan berulangnya terus menghasilkan bentuk baru tak berhingga sehingga tidak cocok dengan metode ini.</p>
  <ul>
    <li>Tentukan basis turunan lengkap untuk $g(x) = 4\sin 3x$.</li>
    <li>Putuskan apakah $g(x) = 1/x$ termasuk keluarga UC dan beri alasannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan modifikasi resonansi $x^s$ (dibahas pada Bab 2 dan Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi ruang turunan sebelum masuk ke algoritma formal Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tebakan $y_p = Ax^2$ saja untuk $g(x) = 3x^2$, padahal turunan $x^2$ membutuhkan suku $Bx$ dan $C$.</p>

  </details>

  <details>
  <summary><h3>F. Mengenali pemicu awal resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi sejak awal apakah suku pemaksa $g(x)$ bertumpuk dengan basis solusi homogen $y_h(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian tumpang tindih (duplikasi) antara $y_p$ percobaan dan basis $y_h$.</li>
    <li>Dampak substitusi langsung saat terjadi tumpang tindih: ruas kiri menjadi nol.</li>
    <li>Notasi kelipatan akar $s$ sebagai indikator awal resonansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resonansi aljabar terjadi ketika satu atau lebih suku dalam tebakan awal $y_p^{(0)}$ merupakan kelipatan dari salah satu fungsi basis solusi homogen $y_h$. Akibatnya $L[y_p^{(0)}] = 0$, sehingga tidak mungkin sama dengan $g(x) \neq 0$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tes cepat deteksi resonansi:</p>
  <ul>
    <li>Tulis akar karakteristik $r_1, r_2$ dan basis $y_h = \{y_1, y_2\}$.</li>
    <li>Bentuk tebakan naif $y_p^{(0)}$ sesuai bentuk $g(x)$.</li>
    <li>Jika ada suku $y_p^{(0)}$ yang muncul pula di $\{y_1, y_2\}$, tandai sebagai kasus resonansi ($s \geq 1$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y = 4\sin 2x$, akar karakteristik adalah $r = \pm 2i$ sehingga $y_h = C_1\cos 2x + C_2\sin 2x$. Tebakan naif $y_p^{(0)} = A\cos 2x + B\sin 2x$ seluruhnya ada di $y_h$, maka $L[y_p^{(0)}] = 0 \neq 4\sin 2x$. Dibutuhkan pengali $x$: $y_p = x(A\cos 2x + B\sin 2x)$, dan substitusi memberi $y_p = -x\cos 2x$.</p>
  <ul>
    <li>Tentukan ada tidaknya resonansi pada $y'' - 4y = 3e^{2x}$ dan $y'' - 4y = 3e^{3x}$.</li>
    <li>Periksa apakah $y'' + 9y = 5\cos 3x$ mengalami resonansi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengali $x^s$ orde tinggi ($s \geq 2$) dibahas tuntas pada Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan memberi peringatan dini yang akan dipecahkan oleh aturan modifikasi Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa mencari $A, B$ pada tebakan $A\cos 2x + B\sin 2x$ ketika $r = \pm 2i$, yang berujung pada persamaan mustahil $0 = 4$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Metode koefisien tak tentu</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan algoritma sistematis metode koefisien tak tentu (aturan dasar, aturan modifikasi $x^s$, penyelesaian sistem linier koefisien, serta syarat keberlakuan metode).</p>

  <details>
  <summary><h3>A. Aturan dasar penyusunan bentuk tebakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan dasar koefisien tak tentu untuk menyusun tebakan $y_p(x)$ yang bebas dari redundansi maupun suku yang hilang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan standar polinom, eksponensial, trigonometri, dan perkaliannya.</li>
    <li>Syarat tidak ada suku tebakan yang sama dengan solusi homogen.</li>
    <li>Konvensi penulisan koefisien tak tentu $A, B, C, \dots$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan dasar menyatakan: jika $g(x)$ berasal dari keluarga UC dan tidak ada suku tebakan awal yang juga merupakan solusi $L[y] = 0$, maka $y_p(x)$ adalah kombinasi linier seluruh fungsi bebas linier yang muncul dalam $g(x)$ dan turunan-turunannya. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menerapkan aturan dasar:</p>
  <ul>
    <li>Tulis $g(x)$ sebagai penjumlahan blok-blok dasar $g_1(x) + g_2(x) + \dots + g_k(x)$.</li>
    <li>Bangun himpunan UC untuk tiap blok secara terpisah.</li>
    <li>Hapus duplikasi antarblok dan beri satu koefisien konstanta untuk tiap fungsi basis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 2y' + 5y = 10\sin x$, akar karakteristik $r = -1 \pm 2i$ (tidak beririsan dengan $\pm i$). Tebakan dasar: $y_p = A\cos x + B\sin x$. Substitusi memberi $(4A + 2B)\cos x + (-2A + 4B)\sin x = 10\sin x$, menghasilkan $A = -1, B = 2$, jadi $y_p = -\cos x + 2\sin x$.</p>
  <ul>
    <li>Susun tebakan $y_p$ untuk $y'' + 5y' + 6y = 4e^x + 3x^2$.</li>
    <li>Tentukan apakah $y'' - y = 2xe^{3x}$ memerlukan suku $Ae^{3x}$ di samping $Bxe^{3x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk koefisien konstan dan pemaksa keluarga UC; untuk $g(x)$ umum gunakan variasi parameter (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip ketertutupan turunan dari Bab 1.E menjadi aturan kerja baku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku $\cos x$ saat $g(x) = 10\sin x$ pada persamaan yang memuat $y'$.</p>

  </details>

  <details>
  <summary><h3>B. Aturan modifikasi pengali peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bilangan bulat terkecil $s \in \{0, 1, 2, \dots\}$ agar $x^s y_p^{(0)}$ tidak lagi memuat suku solusi homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna $s$ sebagai multiplisitas akar karakteristik yang bersesuaian dengan blok pemaksa.</li>
    <li>Mengapa harus mengalikan seluruh blok polinom, bukan hanya suku yang beririsan.</li>
    <li>Aturan $s = 0, 1, 2$ untuk persamaan orde dua.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan modifikasi: bila salah satu suku dalam blok tebakan awal $y_p^{(0)}$ merupakan solusi dari $L[y] = 0$, kalikan seluruh blok tersebut dengan $x^s$ di mana $s$ adalah bilangan bulat positif terkecil sehingga tidak ada lagi suku yang memenuhi $L[y] = 0$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menentukan $s$:</p>
  <ul>
    <li>Bandingkan eksponen/frekuensi blok pemaksa dengan akar karakteristik $r_1, r_2$.</li>
    <li>Jika tidak sama, gunakan $s = 0$.</li>
    <li>Jika sama dengan akar sederhana, gunakan $s = 1$; jika sama dengan akar kembar, gunakan $s = 2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 2y' + y = 3e^x$, akar karakteristiknya adalah $r_1 = r_2 = 1$ (kembar, multiplisitas 2). Karena $g(x) = 3e^x$ memiliki eksponen $\alpha = 1$, maka $s = 2$ dan tebakan menjadi $y_p = Ax^2 e^x$. Substitusi memberi $2Ae^x = 3e^x \implies A = \frac{3}{2}$, jadi $y_p = \frac{3}{2}x^2 e^x$.</p>
  <ul>
    <li>Tentukan $s$ dan bentuk tebakan $y_p$ untuk $y'' - 4y' + 4y = (x + 1)e^{2x}$.</li>
    <li>Tentukan $s$ untuk $y'' + 3y' = 4x^2 + 1$ (akar $r = 0, -3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penerapan mekanis mendalam pada resonansi orde tinggi dibahas terpisah di Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab masalah tumpang tindih yang diidentifikasi pada Bab 1.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $s = 1$ ($Axe^x$) pada akar kembar $r = 1, 1$; suku $xe^x$ masih merupakan solusi homogen!</p>

  </details>

  <details>
  <summary><h3>C. Menyusun sistem persamaan linier koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sistem persamaan aljabar linier dari pencocokan koefisien dan menyelesaikannya tanpa salah tanda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y_p, y_p', y_p''$ dengan pengelompokan rapi menurut fungsi basis.</li>
    <li>Penyusunan matriks koefisien untuk memastikan jumlah persamaan sama dengan jumlah konstanta tak tentu.</li>
    <li>Taktik eliminasi mundur (back-substitution) untuk pemaksa polinom.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tebakan $y_p$ terdiri atas $m$ fungsi basis bebas linier $\phi_1, \dots, \phi_m$ dengan koefisien $A_1, \dots, A_m$, penyamaan koefisien pada $L[y_p] = g(x)$ menghasilkan tepat $m$ persamaan linier untuk $m$ peubah yang selalu memiliki solusi tunggal. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pengerjaan bebas-galat:</p>
  <ul>
    <li>Buat tabel kecil berisi baris $y_p$, $y_p'$, $y_p''$ dan kolom tiap fungsi basis.</li>
    <li>Kalikan tiap baris dengan $c, b, a$ lalu jumlahkan tiap kolom.</li>
    <li>Samakan jumlah kolom dengan koefisien padanannya di $g(x)$ dan selesaikan sistemnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y' + 13y = 26\cos 2x$, tebakan $y_p = A\cos 2x + B\sin 2x$. Kolom $\cos 2x$ memberi $(-4A + 8B + 13A) = 9A + 8B = 26$. Kolom $\sin 2x$ memberi $(-4B - 8A + 13B) = -8A + 9B = 0$. Diperoleh $A = \frac{234}{145}$ dan $B = \frac{208}{145}$.</p>
  <ul>
    <li>Susun tabel koefisien untuk $y'' - 2y' + 2y = 5e^x \sin x$ (perhatikan ada resonansi atau tidak).</li>
    <li>Selesaikan sistem linier koefisien pada $y'' + 2y' + y = x^2 + 3x + 5$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan aljabar matriks tingkat lanjut atau solver komputer bukan fokus subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani bentuk tebakan (subbab A–B) menuju jawaban numerik terverifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan tanda minus saat menurunkan $\cos\beta x$ menjadi $-\beta\sin\beta x$.</p>

  </details>

  <details>
  <summary><h3>D. Operator anihilator sebagai pembenar metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami alasan matematis di balik tebakan $x^s$ melalui konsep operator diferensial $D = d/dx$ dan operator anihilator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $P(D)y = (aD^2 + bD + c)y$.</li>
    <li>Anihilator dasar: $(D - \alpha)^{n+1}$ mengenolkan $x^n e^{\alpha x}$; $(D^2 + \beta^2)$ mengenolkan $\sin\beta x$ dan $\cos\beta x$.</li>
    <li>Mengapa $A(D)P(D)y = 0$ langsung memunculkan faktor $x^s$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator linier koefisien konstan $A(D)$ disebut anihilator bagi $g(x)$ jika $A(D)[g(x)] \equiv 0$. Dengan menerapkan $A(D)$ pada $P(D)y = g(x)$, diperoleh persamaan homogen berorde lebih tinggi $A(D)P(D)y = 0$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ringkas metode anihilator:</p>
  <ul>
    <li>Tulis persamaan sebagai $P(D)y = g(x)$.</li>
    <li>Tentukan anihilator berorde terkecil $A(D)$ untuk $g(x)$.</li>
    <li>Akar gabungan dari $A(D)P(D) = 0$ dikurangi akar $P(D) = 0$ langsung menentukan basis $y_p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y'' + y = \cos x$, $P(D) = D^2 + 1$ dan anihilator $g(x) = \cos x$ adalah $A(D) = D^2 + 1$. Persamaan baru menjadi $(D^2 + 1)^2 y = 0$, akar $\pm i$ kembar dua. Maka solusi umumnya memuat $\{\cos x, \sin x, x\cos x, x\sin x\}$; dua suku terakhir membentuk $y_p = Ax\cos x + Bx\sin x$.</p>
  <ul>
    <li>Tentukan anihilator terkecil bagi $g(x) = 3x^2 e^{-2x}$.</li>
    <li>Gunakan operator anihilator untuk memprediksi bentuk $y_p$ pada $y'' - 6y' + 9y = e^{3x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya dibahas sebagai landasan intuitif; prosedur utama buku tetap menggunakan tabel dan aturan modifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan bukti konseptual mengapa aturan modifikasi subbab B selalu tepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa anihilator $D^k$ memiliki akar $r = 0$ bermultiplisitas $k$, bukan hanya $1$.</p>

  </details>

  <details>
  <summary><h3>E. Batas keberlakuan dan uji syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan metode koefisien tak tentu tidak dapat dipakai serta memastikan syarat awal diterapkan pada $y_h + y_p$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ganda: koefisien konstan AND pemaksa keluarga UC.</li>
    <li>Contoh kasus gagal: $g(x) = \sec x$, $g(x) = \ln x$, $g(x) = e^{-x}/x$.</li>
    <li>Urutan wajib masalah nilai awal (MNA): $y = y_h + y_p$ dulu, baru substitusi $x_0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal orde dua $L[y] = g(x)$ dengan $y(x_0) = y_0, y'(x_0) = y_1$ memiliki solusi tunggal pada seluruh selang tempat $g(x)$ kontinu. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa pra-pengerjaan MNA:</p>
  <ul>
    <li>Pastikan $a, b, c$ konstan dan $g(x)$ dalam keluarga UC.</li>
    <li>Selesaikan $y_h$ dan $y_p$, lalu bentuk $y = y_h + y_p$.</li>
    <li>Hitung $y(x_0)$ dan $y'(x_0)$ dari solusi total untuk mencari $C_1, C_2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + y = \cos x$ dengan $y(0) = 1, y'(0) = 0$: diperoleh $y_h = C_1\cos x + C_2\sin x$ dan $y_p = \frac{1}{2}x\sin x$. Solusi total $y = C_1\cos x + C_2\sin x + \frac{1}{2}x\sin x$. Dari $y(0) = 1 \implies C_1 = 1$. Turunan $y' = -C_1\sin x + C_2\cos x + \frac{1}{2}\sin x + \frac{1}{2}x\cos x$, sehingga $y'(0) = C_2 = 0$. Solusi MNA: $y = \cos x + \frac{1}{2}x\sin x$.</p>
  <ul>
    <li>Tentukan apakah $y'' + 4y = \tan 2x$ dapat diselesaikan dengan koefisien tak tentu.</li>
    <li>Selesaikan MNA $y'' - 4y = 12e^{3x}$ dengan $y(0) = 0, y'(0) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode alternatif variasi parameter dijelaskan di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum masuk ke masing-masing jenis pemaksa spesifik di Bab 3–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari $C_1, C_2$ dengan $y_h(0) = y_0$ dan $y_h'(0) = y_1$ lalu baru menambahkan $y_p$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pemaksa polinom</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas secara khusus suku pemaksa berbentuk polinom $g(x) = a_n x^n + \dots + a_0$, termasuk kasus khusus ketika koefisien $c = 0$ (atau $c = b = 0$) yang menaikkan derajat tebakan.</p>

  <details>
  <summary><h3>A. Pemaksa polinom derajat n saat c tak nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari solusi khusus $y_p = A_n x^n + \dots + A_0$ ketika akar $r = 0$ bukan akar karakteristik ($c \neq 0$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum polinom derajat $n$ lengkap dari $x^n$ hingga konstanta.</li>
    <li>Hubungan langsung koefisien tertinggi $c A_n = a_n$.</li>
    <li>Pengerjaan bertingkat dari pangkat tertinggi ke terendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $c \neq 0$ dan $g(x)$ adalah polinom berderajat $n$, maka $s = 0$ dan terdapat tepat satu solusi khusus $y_p$ berupa polinom berderajat tepat $n$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah efisiensi tinggi:</p>
  <ul>
    <li>Tulis $y_p = A_n x^n + \dots + A_0$ lengkap meski beberapa suku $g(x)$ bernilai nol.</li>
    <li>Cocokkan koefisien $x^n$ terlebih dahulu untuk langsung memperoleh $A_n = a_n / c$.</li>
    <li>Turun satu derajat demi satu derajat untuk memperoleh $A_{n-1}, \dots, A_0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 2y' + y = x^2 + 3x + 5$, $c = 1 \neq 0$. Tebakan $y_p = Ax^2 + Bx + C$. Didapat $A = 1$, $4A + B = 3 \implies B = -1$, dan $2A + 2B + C = 5 \implies C = 5$. Jadi $y_p = x^2 - x + 5$.</p>
  <ul>
    <li>Cari solusi khusus $y'' - 4y = x^2$.</li>
    <li>Selesaikan $y'' + 3y' + 2y = 4x - 6$ secara penuh.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus $c = 0$ dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 2.A pada keluarga polinom murni.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku $Bx$ dan $C$ pada $y'' - 4y = x^2$; hasilnya $y_p = -\frac{1}{4}x^2 - \frac{1}{8}$ memerlukan suku konstanta.</p>

  </details>

  <details>
  <summary><h3>B. Kenaikan derajat saat koefisien c bernilai nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan tebakan menjadi $y_p = x(A_n x^n + \dots + A_0)$ saat $c = 0, b \neq 0$, dan $x^2(\dots)$ saat $c = b = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar $r = 0$ bermultiplisitas $1$ bila $c = 0, b \neq 0$.</li>
    <li>Akar $r = 0$ bermultiplisitas $2$ bila $c = b = 0$.</li>
    <li>Catatan bahwa suku konstan $A_0$ pada $y_p$ hilang masuk ke $y_h$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan $ay'' + by' = g(x)$ ($c = 0, b \neq 0$), konstanta $1$ adalah solusi homogen ($r = 0$). Maka tebakan polinom berderajat $n$ wajib dikali $x$: $y_p = x(A_n x^n + \dots + A_0)$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengerjaan:</p>
  <ul>
    <li>Periksa apakah $c = 0$ dan apakah $b = 0$.</li>
    <li>Kalikan polinom lengkap dengan $x$ (jika hanya $c = 0$) atau $x^2$ (jika $c = b = 0$).</li>
    <li>Cocokkan koefisien dan verifikasi dengan substitusi balik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 2y' = x^2$, akar karakteristik $r = 0, -2$ ($s = 1$). Tebakan $y_p = x(Ax^2 + Bx + C) = Ax^3 + Bx^2 + Cx$. Maka $y_p' = 3Ax^2 + 2Bx + C$, $y_p'' = 6Ax + 2B$. Penyamaan koefisien: $6A = 1 \implies A = \frac{1}{6}$; $6A + 4B = 0 \implies B = -\frac{1}{4}$; $2B + 2C = 0 \implies C = \frac{1}{4}$. Jadi $y_p = \frac{1}{6}x^3 - \frac{1}{4}x^2 + \frac{1}{4}x$.</p>
  <ul>
    <li>Selesaikan $y'' - 3y' = 6x + 2$.</li>
    <li>Tentukan $y_p$ dari $y'' = 12x^2 - 4$ baik dengan integrasi langsung maupun koefisien tak tentu.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Persamaan orde tiga dengan akar nol bermultiplisitas tiga dicontohkan di Bab 13.B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan aturan modifikasi Bab 2.B pada kasus khusus akar nol.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai tebakan $Ax^2 + Bx + C$ ketika $c = 0$; ini membuat sistem persamaan tak memiliki solusi.</p>

  </details>

  <details>
  <summary><h3>C. Uji balik cepat dengan nilai numerik acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi khusus polinom menggunakan substitusi titik uji $x = 0, 1, -1$ di luar pemeriksaan koefisien simbolik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi cepat di $x = 0$ memeriksa suku konstanta $A_0$ dan $A_1$.</li>
    <li>Evaluasi di $x = 1$ dan $x = -1$ mendeteksi kesalahan tanda.</li>
    <li>Memastikan semua turunan konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua polinom $P(x)$ dan $Q(x)$ berderajat maksimal $n$, keduanya identik jika dan hanya jika $P(x_i) = Q(x_i)$ pada sekurang-kurangnya $n + 1$ titik berbeda. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji balik cepat:</p>
  <ul>
    <li>Substitusikan $x = 0$ ke $L[y_p]$ dan $g(x)$.</li>
    <li>Substitusikan $x = 1$ dan $x = -1$ untuk memastikan tidak ada salah tanda yang saling meniadakan.</li>
    <li>Jika ketiga titik cocok, konfirmasi derajat maksimum koefisien.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada hasil $y_p = x^2 - x + 5$ untuk $y'' + 2y' + y = x^2 + 3x + 5$: di $x = 0$, $y_p(0) = 5, y_p'(0) = -1, y_p''(0) = 2 \implies 2 + 2(-1) + 5 = 5 = g(0)$. Di $x = 1$, $y_p(1) = 5, y_p'(1) = 1, y_p''(1) = 2 \implies 2 + 2 + 5 = 9 = g(1)$.</p>
  <ul>
    <li>Lakukan uji titik $x = 0, 1, -1$ untuk memverifikasi $y_p = -\frac{1}{4}x^2 - \frac{1}{8}$ pada $y'' - 4y = x^2$.</li>
    <li>Temukan baris salah pada klaim $y_p = x^2 + 2x$ untuk $y'' + y = x^2 + 2x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode uji titik melengkapi, bukan menggantikan, pencocokan koefisien simbolik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi hitungan polinom sebelum melangkah ke kasus gabungan di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji $x = 0$, yang tidak mampu menangkap salah hitung pada koefisien $x$ atau $x^2$.</p>

  </details>

  <details>
  <summary><h3>D. Interpretasi keseimbangan statis untuk pemaksa konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan solusi khusus polinom berderajat nol ($g(x) = F_0$) sebagai pergeseran titik kesetimbangan baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat $g(x) = F_0$ dan $c \neq 0$, diperoleh $y_p = F_0 / c$.</li>
    <li>Pergeseran vertikal kurva solusi tanpa mengubah frekuensi osilasi.</li>
    <li>Kasus beban konstan pada pegas vertikal (gaya berat $mg$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $my'' + cy' + ky = F_0$ ($k > 0$), solusi khusus konstannya adalah $y_p = F_0 / k$, yang secara fisis merupakan simpangan statis akibat gaya tetap $F_0$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis pergeseran setimbang:</p>
  <ul>
    <li>Hitung $y_p = F_0 / k$ sebagai posisi setimbang baru.</li>
    <li>Tulis ulang $z = y - y_p$ sehingga persamaan kembali homogen $mz'' + cz' + kz = 0$.</li>
    <li>Simpulkan gerak terjadi di sekitar $y = y_p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pegas dengan $k = 20\,\text{N/m}$ ditarik beban tetap $F_0 = 40\,\text{N}$ sehingga $y'' + 20y = 40$. Solusi khususnya $y_p = 40/20 = 2\,\text{m}$. Seluruh osilasi berpusat pada $y = 2$, bukan $y = 0$.</p>
  <ul>
    <li>Tentukan titik setimbang baru pada $2y'' + 3y' + 8y = 24$.</li>
    <li>Jelaskan apa yang terjadi bila beban tetap $F_0$ diberikan pada sistem tanpa kekakuan ($k = 0$, gerak dipercepat konstan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dinamika pegas berbeban dinamis dibahas di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi polinom sederhana dengan intuisi fisis beban konstan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap beban tetap $F_0$ mengubah frekuensi alami $\omega_0 = \sqrt{k/m}$; beban tetap hanya menggeser titik setimbang.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan pola tebakan dan jebakan polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum tabel keputusan cepat untuk pemaksa polinom berdasarkan nilai $(b, c)$ dan derajat $n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi 3 kasus: $c \neq 0$, $c = 0 \land b \neq 0$, $c = b = 0$.</li>
    <li>Kebutuhan melengkapi semua suku derajat rendah.</li>
    <li>Contoh perbandingan satu halaman untuk latihan mandiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat efektif solusi khusus polinom selalu sama dengan $n + s$, di mana $n = \deg(g)$ dan $s \in \{0, 1, 2\}$ adalah multiplisitas akar karakteristik $r = 0$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur keputusan ringkas:</p>
  <ul>
    <li>Tentukan $n = \deg(g)$.</li>
    <li>Hitung $s$: jumlah nol di bagian belakang deret koefisien $(a, b, c)$.</li>
    <li>Bangun polinom lengkap derajat $n$ lalu kalikan dengan $x^s$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $g(x) = 5x^3$: jika $y'' + y' + y = g$, $s = 0 \implies y_p = Ax^3 + Bx^2 + Cx + D$. Jika $y'' + y' = g$, $s = 1 \implies y_p = x(Ax^3 + Bx^2 + Cx + D)$. Jika $y'' = g$, $s = 2 \implies y_p = x^2(Ax^3 + Bx^2 + Cx + D)$.</p>
  <ul>
    <li>Tentukan derajat efektif $n + s$ untuk 4 persamaan berbeda yang diberikan dosen/penguji.</li>
    <li>Susun contoh soal polinom orde dua dengan $s = 1$ dan selesaikan tuntas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Polinom yang dikalikan eksponensial atau sinus dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebagai referensi cepat sebelum beralih ke pemaksa eksponensial Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa $g(x) = 5x^3$ yang hanya memiliki satu suku tetap memerlukan $Bx^2, Cx, D$ pada tebakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pemaksa eksponensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada pemaksa $g(x) = K e^{\alpha x}$ serta perkalian polinom-eksponensial $P_n(x) e^{\alpha x}$, baik saat $\alpha$ bukan akar karakteristik maupun saat beresonansi dengan akar sederhana atau kembar.</p>

  <details>
  <summary><h3>A. Pemaksa eksponensial tanpa resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $y_p = \frac{K}{P(\alpha)} e^{\alpha x}$ secara cepat ketika $P(\alpha) \neq 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus langsung $L[A e^{\alpha x}] = A P(\alpha) e^{\alpha x}$.</li>
    <li>Kaitan $P(\alpha) = a\alpha^2 + b\alpha + c$ dengan polinomial karakteristik.</li>
    <li>Syarat $P(\alpha) \neq 0$ agar pembagian sah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $P(D)y = K e^{\alpha x}$ dengan polinomial karakteristik $P(r) = ar^2 + br + c$, jika $P(\alpha) \neq 0$, solusi khususnya diberikan langsung oleh $y_p = \frac{K}{P(\alpha)} e^{\alpha x}$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi cepat:</p>
  <ul>
    <li>Hitung nilai $P(\alpha) = a\alpha^2 + b\alpha + c$.</li>
    <li>Pastikan $P(\alpha) \neq 0$.</li>
    <li>Tuliskan langsung $y_p = (K / P(\alpha)) e^{\alpha x}$ dan uji balik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 4y' + 3y = 12e^{5x}$, $P(r) = r^2 - 4r + 3$. Hitung $P(5) = 25 - 20 + 3 = 8 \neq 0$. Maka $y_p = \frac{12}{8} e^{5x} = \frac{3}{2} e^{5x}$.</p>
  <ul>
    <li>Selesaikan $2y'' + y' - y = 10e^{2x}$.</li>
    <li>Cari $y_p$ untuk $y'' + 4y = 8e^{-3x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika $P(\alpha) = 0$; kasus tersebut dibahas pada subbab B dan C.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan metode Bab 2 dengan memanfaatkan sifat eigenfungsi $e^{\alpha x}$.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan $P(\alpha)$ dan menulis $y_p = K e^{\alpha x}$ begitu saja.</p>

  </details>

  <details>
  <summary><h3>B. Resonansi eksponensial pada akar sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus $y_p = \frac{K}{P'(\alpha)} x e^{\alpha x}$ ketika $P(\alpha) = 0$ namun $P'(\alpha) \neq 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti $L[x e^{\alpha x}] = P'(\alpha) e^{\alpha x}$ ketika $P(\alpha) = 0$.</li>
    <li>Tebakan $y_p = A x e^{\alpha x}$ untuk $s = 1$.</li>
    <li>Interpretasi pertumbuhan $x e^{\alpha x}$ terhadap $e^{\alpha x}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\alpha$ adalah akar sederhana dari $P(r) = 0$ (yakni $P(\alpha) = 0, P'(\alpha) \neq 0$), maka solusi khusus $P(D)y = K e^{\alpha x}$ adalah $y_p = \frac{K}{P'(\alpha)} x e^{\alpha x}$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyelesaian:</p>
  <ul>
    <li>Konfirmasi $P(\alpha) = 0$ dan hitung $P'(\alpha) = 2a\alpha + b \neq 0$.</li>
    <li>Substitusikan $y_p = A x e^{\alpha x}$ atau gunakan rumus pintas $A = K / P'(\alpha)$.</li>
    <li>Tulis solusi umum $y = y_h + y_p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 4y' + 3y = 5e^x$, akar karakteristik adalah $r = 1, 3$ sehingga $P(1) = 0$. Karena $P'(r) = 2r - 4$, maka $P'(1) = -2 \neq 0$. Jadi $y_p = \frac{5}{-2} x e^x = -\frac{5}{2} x e^x$.</p>
  <ul>
    <li>Tentukan solusi khusus $y'' - y' - 2y = e^{-x}$.</li>
    <li>Verifikasi dengan turunan penuh bahwa $y_p = -\frac{1}{3}xe^{-x}$ memenuhi $y'' - y' - 2y = e^{-x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Akar kembar ($P(\alpha) = P'(\alpha) = 0$) dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kasus $\alpha$ tidak beresonansi (subbab A) menuju aturan resonansi eksponensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $P(\alpha) = 0$ alih-alih menggunakan $P'(\alpha)$ dan faktor $x$.</p>

  </details>

  <details>
  <summary><h3>C. Resonansi eksponensial pada akar kembar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $y_p = \frac{K}{P''(\alpha)} x^2 e^{\alpha x}$ ketika $P(\alpha) = P'(\alpha) = 0$ dan $P''(\alpha) \neq 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk persamaan orde dua $ay'' + by' + cy$, $P''(\alpha) = 2a$.</li>
    <li>Bukti substitusi $y_p = A x^2 e^{\alpha x}$.</li>
    <li>Pengaruh faktor $x^2$ terhadap laju pertumbuhan solusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\alpha$ merupakan akar kembar dua dari $P(r) = 0$, maka $s = 2$ dan solusi khusus $P(D)y = K e^{\alpha x}$ adalah $y_p = \frac{K}{P''(\alpha)} x^2 e^{\alpha x} = \frac{K}{2a} x^2 e^{\alpha x}$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian:</p>
  <ul>
    <li>Pastikan diskriminan $b^2 - 4ac = 0$ dan $\alpha = -b / (2a)$.</li>
    <li>Ambil tebakan $y_p = A x^2 e^{\alpha x}$.</li>
    <li>Hitung $A = K / (2a)$ dan verifikasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 2y' + y = 3e^x$, $P(r) = (r - 1)^2$ dengan $a = 1, \alpha = 1$. Maka $P''(1) = 2$ dan $y_p = \frac{3}{2} x^2 e^x$. Uji: $y_p'' - 2y_p' + y_p = (3 + 6x + \frac{3}{2}x^2 - 6x - 3x^2 + \frac{3}{2}x^2)e^x = 3e^x$.</p>
  <ul>
    <li>Selesaikan $y'' + 6y' + 9y = 8e^{-3x}$.</li>
    <li>Bandingkan pertumbuhan $|y_p(x)|$ untuk $s = 0, 1, 2$ pada $x = 5$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Akar kembar tiga hanya terjadi pada orde $\geq 3$ (dibahas di Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup tripartisi kasus eksponensial murni ($s = 0, 1, 2$).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y_p = A x e^{\alpha x}$ cukup pada akar kembar; substitusi akan memberi $0 = K$.</p>

  </details>

  <details>
  <summary><h3>D. Pergeseran eksponensial untuk polinom-eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan $e^{\alpha x}$ keluar melalui rumus pergeseran $P(D)[e^{\alpha x} v] = e^{\alpha x} P(D + \alpha)[v]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y_p = e^{\alpha x} v(x)$ menyederhanakan soal menjadi pemaksa polinom.</li>
    <li>Menghindari turunan hasil kali yang panjang dan rawan galat.</li>
    <li>Menemukan nilai $s$ langsung dari orde terendah $v$ dalam $P(D + \alpha)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema pergeseran eksponensial: untuk sembarang polinomial $P(D)$ dan fungsi cukup mulus $v(x)$, berlaku $P(D)[e^{\alpha x} v(x)] = e^{\alpha x} P(D + \alpha)[v(x)]$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat langkah cepat:</p>
  <ul>
    <li>Tulis $y_p = e^{\alpha x} v(x)$.</li>
    <li>Ganti operator $D$ dengan $D + \alpha$ dan coret faktor $e^{\alpha x}$ di kedua ruas.</li>
    <li>Selesaikan persamaan polinom baru $P(D + \alpha)v = Q_n(x)$ seperti di Bab 3.</li>
    <li>Kalikan kembali $v(x)$ dengan $e^{\alpha x}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 2y' + y = (4x + 2)e^x$, $P(D) = (D - 1)^2$. Ganti $D \to D + 1$: $P(D + 1) = D^2$, sehingga $v'' = 4x + 2$. Integrasi dua kali memberi $v = \frac{2}{3}x^3 + x^2$, jadi $y_p = (\frac{2}{3}x^3 + x^2)e^x$.</p>
  <ul>
    <li>Gunakan pergeseran eksponensial untuk menyelesaikan $y'' - 3y' + 2y = 6xe^{2x}$.</li>
    <li>Selesaikan $y'' + 4y' + 4y = x^2 e^{-2x}$ dengan cara yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk perkalian eksponensial dengan sinus/kosinus dibahas di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 (polinom) dan Bab 4 (eksponensial) secara aljabar rapi.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan $(D + \alpha)^2$ menjadi $D^2 + \alpha^2$ dan melupakan suku silang $2\alpha D$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan campuran pemaksa eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara cepat kasus $s = 0, 1, 2$ dari deretan soal acak dan menuliskan bentuk tebakan tanpa membuka tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan identifikasi cepat $\alpha$ terhadap akar karakteristik.</li>
    <li>Latihan menghitung $P(\alpha)$, $P'(\alpha)$, dan $P''(\alpha)$.</li>
    <li>Perbandingan tiga bentuk solusi khusus pada satu persamaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kefasihan memilih $s$ diukur dari kemampuan mencocokkan $\alpha$ dengan akar $P(r) = 0$ secara langsung dalam satu baris hitungan. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi latihan berjenjang:</p>
  <ul>
    <li>Faktorkan $P(r)$ menjadi $(r - r_1)(r - r_2)$ terlebih dahulu.</li>
    <li>Bandingkan eksponen setiap suku $g(x)$ dengan $r_1, r_2$.</li>
    <li>Tulis bentuk $y_p$, hitung koefisiennya, lalu uji balik dengan substitusi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y'' - 5y' + 6y = e^x + e^{2x} + e^{4x}$, akar karakteristik $r = 2, 3$. Suku $e^x$ ($s=0$) memberi $\frac{1}{2}e^x$; suku $e^{2x}$ ($s=1$, $P'(2)=-1$) memberi $-xe^{2x}$; suku $e^{4x}$ ($s=0$, $P(4)=2$) memberi $\frac{1}{2}e^{4x}$.</p>
  <ul>
    <li>Tentukan $y_p$ lengkap untuk $y'' - 4y' + 4y = e^x + 4e^{2x}$.</li>
    <li>Susun satu soal buatan sendiri dengan $s = 1$ dan satu lagi dengan $s = 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus trigonometri digabung pada Bab 5 dan Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci keterampilan Bab 4.A–D melalui latihan pembedaan kasus.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa dalam $g(x) = e^x + e^{2x}$ faktor $x$ hanya dikalikan pada blok $e^{2x}$, bukan pada blok $e^x$.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluruhan vs pertumbuhan eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis apakah solusi khusus $y_p$ dan solusi homogen $y_h$ menuju nol atau tak hingga saat $x \to \infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan tanda $\alpha$ terhadap $\text{Re}(r_1), \text{Re}(r_2)$.</li>
    <li>Kasus $\alpha < 0$ memberi solusi tunak yang meluruh ke nol.</li>
    <li>Dominasi suku $x^s e^{\alpha x}$ saat $\alpha = \text{Re}(r_i)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada limit $x \to \infty$, laju pertumbuhan suku eksponensial ditentukan terutama oleh eksponen $\alpha$ (bukan konstanta pengali). Bila dua suku memiliki $\alpha$ yang sama, faktor $x^s$ dengan $s$ terbesar mendominasi. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis asimtotik:</p>
  <ul>
    <li>Daftar semua eksponen $\{r_1, r_2, \alpha\}$ beserta pangkat polinomnya.</li>
    <li>Tentukan eksponen terbesar $\mu = \max(\text{Re}(r_1), \text{Re}(r_2), \alpha)$.</li>
    <li>Jika $\mu < 0$, seluruh solusi meluruh ke $0$; jika $\mu > 0$, suku dengan $\mu$ dan pangkat $x$ tertinggi mendominasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 2y' + y = 3e^x$, solusi umum $y = (C_1 + C_2 x + \frac{3}{2}x^2)e^x$. Suku resonansi $\frac{3}{2}x^2 e^x$ mendominasi baik $C_1 e^x$ maupun $C_2 x e^x$ saat $x \to \infty$ karena faktor $x^2$.</p>
  <ul>
    <li>Tentukan suku dominan saat $x \to \infty$ pada $y'' + 3y' + 2y = 5e^{-x} + e^x$.</li>
    <li>Analisis kasus di mana semua suku memiliki eksponen negatif tetapi pemaksa bernilai positif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Stabilitas nonlinier tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda akar pada Bab 1.D dengan fenomena pertumbuhan eksponensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka suku $e^{-2x}$ dapat mendominasi $e^{-x}$ karena koefisiennya lebih besar saat $x \to \infty$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pemaksa sinus dan kosinus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemaksa harmonik $A_0\cos\beta x + B_0\sin\beta x$, pergeseran fase menggunakan bentuk amplitudo-fase $R\cos(\beta x - \delta)$, dan kondisi awal resonansi harmonik.</p>

  <details>
  <summary><h3>A. Mengapa sinus dan kosinus selalu berpasangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tebakan untuk $g(x) = \cos\beta x$ saja wajib memuat $A\cos\beta x + B\sin\beta x$ ketika $b \neq 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan ganjil mengubah $\cos$ menjadi $\sin$ dan sebaliknya.</li>
    <li>Pada persamaan tanpa redaman ($b = 0$), suku silang hilang.</li>
    <li>Alasan mengapa pada $b \neq 0$ selalu muncul pergeseran fase $\delta$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $g(x) = K_1\cos\beta x + K_2\sin\beta x$, turunan pertama $y_p'$ menukar fungsi sinus dan kosinus. Karena itu, bila koefisien $b \neq 0$ (ada redaman), tebakan wajib memuat kedua fungsi $A\cos\beta x + B\sin\beta x$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis pemasangan:</p>
  <ul>
    <li>Tulis tebakan lengkap $y_p = A\cos\beta x + B\sin\beta x$ setiap kali ada $\cos\beta x$ atau $\sin\beta x$.</li>
    <li>Periksa apakah $i\beta$ adalah akar karakteristik (yaitu $b = 0$ dan $\beta = \sqrt{c/a}$).</li>
    <li>Kelompokkan koefisien $\cos\beta x$ dan $\sin\beta x$ secara terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y' + 13y = 26\cos 2x$, meski ruas kanan tidak memuat $\sin 2x$, suku $4y'$ menghasilkan turunan $-8A\sin 2x$. Karena itu tebakan wajib lengkap $y_p = A\cos 2x + B\sin 2x$, yang menghasilkan $A = \frac{234}{145}$ dan $B = \frac{208}{145}$.</p>
  <ul>
    <li>Tunjukkan bahwa tebakan $y_p = A\cos 2x$ gagal pada $y'' + 4y' + 13y = 26\cos 2x$.</li>
    <li>Selesaikan $y'' + 9y = 12\cos x$ dan perhatikan mengapa koefisien $\sin x$ menjadi nol.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus resonansi harmonik ($i\beta$ akar karakteristik) dibahas mendalam di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan metode Bab 2.A khusus untuk fungsi harmonik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak $y_p = A\sin 3x$ untuk $y'' + y' + 4y = \sin 3x$; sistem persamaan menjadi inkonsisten.</p>

  </details>

  <details>
  <summary><h3>B. Representasi kompleks untuk hitungan cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus Euler $e^{i\beta x} = \cos\beta x + i\sin\beta x$ untuk mencari $A$ dan $B$ tanpa menyelesaikan sistem $2\times 2$ manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecahkan $L[z] = K e^{i\beta x}$ dengan $z_p = \frac{K}{P(i\beta)} e^{i\beta x}$.</li>
    <li>Mengambil bagian real ($\text{Re}$) untuk $\cos\beta x$ dan bagian imajiner ($\text{Im}$) untuk $\sin\beta x$.</li>
    <li>Mengurangi risiko salah tanda trigonometri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $a, b, c \in \mathbb{R}$, jika $z_p$ memenuhi $L[z_p] = K e^{i\beta x}$, maka $\text{Re}(z_p)$ memenuhi $L[y] = K\cos\beta x$ dan $\text{Im}(z_p)$ memenuhi $L[y] = K\sin\beta x$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah metode kompleks:</p>
  <ul>
    <li>Ganti $\cos\beta x$ dengan $\text{Re}(e^{i\beta x})$ (atau $\sin\beta x$ dengan $\text{Im}(e^{i\beta x})$).</li>
    <li>Hitung $P(i\beta) = (c - a\beta^2) + i(b\beta)$.</li>
    <li>Rasionalisasi pecahan $\frac{K}{P(i\beta)} e^{i\beta x}$ dan ambil bagian real atau imajinernya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y'' + 2y' + 5y = 10\sin x$, $P(i) = (-1 + 5) + 2i = 4 + 2i$. Maka $\frac{10}{4 + 2i} = \frac{10(4 - 2i)}{20} = 2 - i$. Kalikan $e^{ix} = \cos x + i\sin x$: bagian imajinernya adalah $y_p = \text{Im}((2 - i)(\cos x + i\sin x)) = 2\sin x - \cos x$.</p>
  <ul>
    <li>Ulangi perhitungan $y'' + 4y' + 13y = 26\cos 2x$ memakai metode Euler.</li>
    <li>Hitung $y_p$ untuk $y'' + 3y' + 2y = 5\cos 2x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode ini hanya berlaku jika koefisien $a, b, c$ bernilai real.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemaksa eksponensial Bab 4 langsung ke pemaksa harmonik.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengambil bagian real untuk $\sin\beta x$ atau salah tanda saat mengalikan $i \cdot i = -1$.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah solusi ke bentuk amplitudo dan fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan $A\cos\beta x + B\sin\beta x$ ke bentuk tunggal $R\cos(\beta x - \delta)$ dengan penentuan kuadran $\delta$ yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus amplitudo $R = \sqrt{A^2 + B^2}$.</li>
    <li>Hubungan $\cos\delta = A/R$ dan $\sin\delta = B/R$.</li>
    <li>Menentukan sudut fase $\delta$ berdasarkan kuadran $(A, B)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk amplitudo-fase dari respon harmonik adalah $y_p(x) = R\cos(\beta x - \delta)$, dengan $R = \sqrt{A^2 + B^2} > 0$ dan sudut fase $\delta \in (-\pi, \pi]$ memenuhi $\tan\delta = B/A$ pada kuadran titik $(A, B)$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga langkah konversi:</p>
  <ul>
    <li>Hitung $R = \sqrt{A^2 + B^2}$.</li>
    <li>Tentukan kuadran dari tanda $(A, B)$: bila $A < 0$, tambahkan $\pi$ pada $\arctan(B/A)$.</li>
    <li>Tulis $y_p(x) = R\cos(\beta x - \delta)$ dan maknai $\delta / \beta$ sebagai keterlambatan waktu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y_p = -\cos x + 2\sin x$ (dari Bab 5.B), $A = -1, B = 2$ berada di kuadran II. Maka $R = \sqrt{(-1)^2 + 2^2} = \sqrt{5} \approx 2{,}236$ dan $\delta = \pi + \arctan(-2) \approx 2{,}034\,\text{rad}$. Jadi $y_p = \sqrt{5}\cos(x - 2{,}034)$.</p>
  <ul>
    <li>Ubah $y_p = 3\cos 4x - 4\sin 4x$ ke bentuk $R\cos(4x - \delta)$.</li>
    <li>Tentukan amplitudo tunak dari $y'' + 2y' + 10y = 26\cos 3t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan nilai maksimum $R(\beta)$ sebagai fungsi frekuensi dibahas di Bab 9 dan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan format standar untuk analisis getaran terpaksa Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menggunakan $\delta = \arctan(B/A)$ tanpa mengecek tanda $A$, sehingga salah kuadran sebesar $\pi$.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan amplitudo respon terhadap frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fungsi magnifikasi $M(\beta) = \frac{1}{\sqrt{(c - a\beta^2)^2 + (b\beta)^2}}$ sebagai fungsi frekuensi pemaksa $\beta$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk eksak $R = K / \sqrt{(c - a\beta^2)^2 + (b\beta)^2}$.</li>
    <li>Perilaku limit: $\beta \to 0$ memberi $R \to K/c$; $\beta \to \infty$ memberi $R \to 0$.</li>
    <li>Pengaruh redaman $b$ terhadap ketinggian puncak amplitudo.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem $ay'' + by' + cy = K\cos\beta x$ ($a, c > 0, b \geq 0$), amplitudo respon tunak adalah $R(\beta) = \frac{K}{\sqrt{(c - a\beta^2)^2 + b^2 \beta^2}}$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menganalisis kurva respon:</p>
  <ul>
    <li>Hitung nilai statis $R(0) = K / c$.</li>
    <li>Evaluasi $R(\beta)$ pada beberapa frekuensi di sekitar $\omega_0 = \sqrt{c/a}$.</li>
    <li>Amati apakah puncak melebihi $R(0)$ (indikasi resonansi) atau tidak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y'' + 0{,}4y' + 4y = 4\cos\beta t$ ($\omega_0 = 2$), nilai statis $R(0) = 1$. Di $\beta = 2$, $R(2) = 4 / \sqrt{0 + 0{,}8^2} = 5$ (lima kali lipat simpangan statis!). Di $\beta = 10$, $R(10) = 4 / \sqrt{96^2 + 4^2} \approx 0{,}042$.</p>
  <ul>
    <li>Hitung $R(0), R(1), R(2), R(5)$ untuk $y'' + 2y' + 4y = 8\cos\beta t$.</li>
    <li>Bandingkan ketinggian $R(2)$ saat $b = 0{,}4$ vs $b = 4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Turunan eksak untuk mencari frekuensi puncak $\omega_r$ disajikan pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep frekuensi kritis dan taksiran amplitudo di Bab 9 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira amplitudo terbesar selalu terjadi tepat di $\beta = \omega_0$ pada sistem teredam; sebenarnya bergeser sedikit ke kiri.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membedakan sinus-kosinus beresonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pemaksa harmonik yang memerlukan pengali $x$ dari yang tidak, serta memeriksa apakah $b = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resonansi murni hanya terjadi bila $b = 0$ DAN $\beta = \sqrt{c/a}$.</li>
    <li>Sistem teredam ($b > 0$) tidak pernah beresonansi aljabar ($s = 0$).</li>
    <li>Verifikasi substitusi untuk bentuk $x(A\cos\beta x + B\sin\beta x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan orde dua real $ay'' + by' + cy = K\cos\beta x$ ($a, c > 0, b \geq 0$), akar imajiner murni $r = \pm i\beta$ muncul jika dan hanya jika $b = 0$ dan $c/a = \beta^2$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat resonansi harmonik:</p>
  <ul>
    <li>Periksa apakah koefisien $y'$ adalah nol ($b = 0$).</li>
    <li>Jika $b = 0$, bandingkan $\beta^2$ dengan $c / a$.</li>
    <li>Jika keduanya sama, gunakan $s = 1$; selain itu gunakan $s = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 16y = 8\cos 4x$, $b = 0$ dan $c/a = 16 = 4^2$, jadi terjadi resonansi ($s = 1$). Tebakan $y_p = x(A\cos 4x + B\sin 4x)$ memberi $-8A\sin 4x + 8B\cos 4x = 8\cos 4x$, sehingga $A = 0, B = 1$ dan $y_p = x\sin 4x$.</p>
  <ul>
    <li>Tentukan nilai $s$ untuk $y'' + 16y = 8\cos 3x$, $y'' + 16y = 8\cos 4x$, dan $y'' + 0{,}01y' + 16y = 8\cos 4x$.</li>
    <li>Cari solusi khusus $y'' + 9y = 6\sin 3x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan lengkap resonansi murni dibahas di Bab 7 dan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan pembedaan tajam menuju Bab 6 (pemaksa gabungan) dan Bab 7 (resonansi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktor pengali $x$ pada $y'' + 0{,}01y' + 16y = 8\cos 4x$ padahal redaman $0{,}01 > 0$ membuat $s = 0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pemaksa gabungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan dua atau lebih pemaksa berbeda (penjumlahan blok maupun hasil kali polinom, eksponensial, dan trigonometri) menggunakan prinsip superposisi untuk $y_p$.</p>

  <details>
  <summary><h3>A. Superposisi parsial untuk pemaksa berbentuk jumlah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah $g(x) = g_1(x) + g_2(x) + \dots + g_k(x)$ menjadi submasalah independen $L[y_{pi}] = g_i(x)$ lalu menjumlahkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan blok menghindari sistem persamaan berukuran besar.</li>
    <li>Tiap blok diuji resonansi ($s_i$) secara terpisah.</li>
    <li>Penjumlahan akhir $y_p = y_{p1} + y_{p2} + \dots + y_{pk}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $L[y_{pi}] = g_i(x)$ untuk $i = 1, \dots, k$, maka $y_p = \sum_{i=1}^k y_{pi}$ memenuhi $L[y_p] = \sum_{i=1}^k g_i(x)$ akibat kelinieran operator $L$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dekomposisi blok:</p>
  <ul>
    <li>Pisahkan $g(x)$ menjadi suku-suku keluarga UC yang saling bebas linier.</li>
    <li>Tentukan $s_i$ dan selesaikan $L[y_{pi}] = g_i$ satu per satu.</li>
    <li>Jumlahkan seluruh $y_{pi}$ dan gabungkan dengan $y_h$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 9y = 9x + 10e^x$, pecah menjadi $g_1(x) = 9x$ dan $g_2(x) = 10e^x$. Submasalah 1 memberi $y_{p1} = x$ (karena $0 + 9x = 9x$). Submasalah 2 memberi $y_{p2} = \frac{10}{1 + 9} e^x = e^x$. Maka $y_p = x + e^x$.</p>
  <ul>
    <li>Pecah dan selesaikan $y'' - 4y = 8x + 6e^{2x} + 5\cos x$.</li>
    <li>Bandingkan lama pengerjaan bila langsung menyusun satu sistem besar vs tiga blok terpisah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila operator tidak linier.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan Bab 3, Bab 4, dan Bab 5 menjadi satu alur kerja modular.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh penjumlahan $y_{p1} + y_{p2}$ dengan $x$ ketika hanya satu blok ($g_2$) yang beresonansi.</p>

  </details>

  <details>
  <summary><h3>B. Pemaksa perkalian polinom dan trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tebakan lengkap $P_n(x)\cos\beta x + Q_n(x)\sin\beta x$ ketika $g(x)$ memuat $x^n \cos\beta x$ atau $x^n \sin\beta x$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua polinom lengkap $P_n, Q_n$ berderajat sama $n$.</li>
    <li>Jumlah konstanta tak tentu adalah $2(n + 1)$.</li>
    <li>Modifikasi $x^s$ bila $i\beta$ akar karakteristik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $g(x) = x^n\cos\beta x$ (atau $x^n\sin\beta x$), tebakan awalnya adalah $y_p^{(0)} = (A_n x^n + \dots + A_0)\cos\beta x + (B_n x^n + \dots + B_0)\sin\beta x$, lalu dikalikan $x^s$ bila $\pm i\beta$ akar karakteristik. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengerjaan terstruktur:</p>
  <ul>
    <li>Tentukan derajat maksimum $n$ di antara suku $\cos\beta x$ dan $\sin\beta x$.</li>
    <li>Tulis dua polinom lengkap $P_n$ dan $Q_n$ berderajat $n$.</li>
    <li>Lakukan diferensiasi menggunakan aturan hasil kali dengan rapi, lalu cocokkan koefisien $x^k\cos\beta x$ dan $x^k\sin\beta x$ mulai dari $k = n$ turun ke $0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y = x\sin x$, $r = \pm 2i$ tidak beririsan dengan $\pm i$ ($s = 0$). Tebakan $y_p = (Ax + B)\cos x + (Cx + D)\sin x$. Penyamaan $x\sin x$: $3C = 1 \implies C = \frac{1}{3}$; $x\cos x$: $3A = 0 \implies A = 0$; $\cos x$: $2C + 3B = 0 \implies B = -\frac{2}{9}$; $\sin x$: $-2A + 3D = 0 \implies D = 0$. Jadi $y_p = \frac{1}{3}x\sin x - \frac{2}{9}\cos x$.</p>
  <ul>
    <li>Tentukan bentuk tebakan (tanpa menghitung koefisien) untuk $y'' + y = x^2\cos x$.</li>
    <li>Selesaikan penuh $y'' + 9y = 8x\cos x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk perkalian tiga faktor sekaligus ($x^n e^{\alpha x} \sin\beta x$), lanjutkan ke subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan pola Bab 5 dengan menambahkan pangkat polinom dari Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $y_p = (Ax + B)\sin x$ tanpa suku $(Cx + D)\cos x$; bahkan saat $b = 0$, turunan kedua $x\sin x$ tetap menghasilkan suku $\cos x$!</p>

  </details>

  <details>
  <summary><h3>C. Pemaksa perkalian eksponensial dan trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari $y_p$ untuk $g(x) = e^{\alpha x}(K_1\cos\beta x + K_2\sin\beta x)$ dengan memeriksa apakah $\alpha \pm i\beta$ akar karakteristik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan resonansi terhadap akar kompleks konjugat $\alpha \pm i\beta$.</li>
    <li>Penggunaan pergeseran eksponensial $D \to D + \alpha$ agar berubah menjadi Bab 5.</li>
    <li>Bentuk akhir $e^{\alpha x}(A\cos\beta x + B\sin\beta x)$ (atau kali $x$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $g(x) = e^{\alpha x}(K_1\cos\beta x + K_2\sin\beta x)$, pergeseran eksponensial mereduksi $P(D)[e^{\alpha x} v] = e^{\alpha x} P(D + \alpha)v = e^{\alpha x}(K_1\cos\beta x + K_2\sin\beta x)$, sehingga cukup menyelesaikan masalah harmonik murni pada $v(x)$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat anti-galat:</p>
  <ul>
    <li>Keluarkan faktor $e^{\alpha x}$ dan bentuk $P(D + \alpha)$.</li>
    <li>Selesaikan $v_p(x) = A\cos\beta x + B\sin\beta x$ (kali $x$ bila $\alpha + i\beta$ akar $P$).</li>
    <li>Kalikan kembali hasilnya dengan $e^{\alpha x}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 2y' + 2y = 2e^x\cos x$, akar karakteristik $r = 1 \pm i$ bertepatan dengan $\alpha \pm i\beta = 1 \pm i$ (resonansi!). Substitusi $y_p = e^x v(x)$ memberi $P(D + 1) = (D + 1)^2 - 2(D + 1) + 2 = D^2 + 1$. Persamaan $v'' + v = 2\cos x$ memberi $v_p = x\sin x$, sehingga $y_p = xe^x\sin x$.</p>
  <ul>
    <li>Gunakan pergeseran eksponensial untuk menyelesaikan $y'' + 2y' + 5y = 10e^{-x}\cos 2x$.</li>
    <li>Selesaikan $y'' + 4y' + 13y = 10e^{-2x}\sin x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pada kasus orde dua; persamaan orde tinggi dengan akar kompleks kembar dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4 (pergeseran eksponensial) dan Bab 5 (harmonik).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa resonansi terjadi hanya bila <em>kedua</em> komponen $\alpha$ dan $\beta$ cocok dengan akar karakteristik $\alpha \pm i\beta$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung jumlah konstanta tak tentu untuk blok kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi ukuran sistem linier koefisien sebelum mulai menghitung, khususnya pada kombinasi $x^n e^{\alpha x} \cos\beta x$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinom $P_n(x)e^{\alpha x}$: $n + 1$ konstanta.</li>
    <li>Polinom-trigonometri $P_n(x)e^{\alpha x}\cos\beta x$: $2(n + 1)$ konstanta.</li>
    <li>Deteksi duplikasi antarblok bila dua suku dalam $g(x)$ berbagi keluarga UC yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $g(x)$ merupakan hasil kali $x^n e^{\alpha x}\cos\beta x$ atau $x^n e^{\alpha x}\sin\beta x$, banyaknya koefisien tak tentu tepat $2(n + 1)$, tanpa bergantung pada nilai $s$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit jumlah konstanta:</p>
  <ul>
    <li>Klasifikasikan setiap blok $g_i$ ke salah satu bentuk dasar UC.</li>
    <li>Hitung banyak konstanta tiap blok: $(n_i + 1)$ atau $2(n_i + 1)$.</li>
    <li>Gabungkan blok yang berbagi eksponen $\alpha$ dan frekuensi $\beta$ yang sama agar tidak menghitung ganda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $g(x) = (x^2 + 1)e^{3x}\cos 2x + 5xe^{3x}\sin 2x$, kedua suku berbagi $\alpha = 3, \beta = 2$ dengan derajat maksimum $n = 2$. Mereka digabung menjadi <em>satu</em> blok tebakan $x^s e^{3x}[(Ax^2+Bx+C)\cos 2x + (Dx^2+Ex+F)\sin 2x]$ berjumlah $2(2+1) = 6$ konstanta.</p>
  <ul>
    <li>Hitung total konstanta tak tentu untuk $g(x) = 3x^2 + 4xe^x + 2x\cos 3x$.</li>
    <li>Identifikasi dua suku yang dapat digabung dalam $g(x) = 2e^{-x}\cos x - 5e^{-x}\sin x + e^x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukan membahas optimasi komputasional numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kelebihan atau kekurangan konstanta sebelum menyusun tabel koefisien.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis dua blok terpisah untuk $x^2 e^{3x}\cos 2x$ dan $x e^{3x}\sin 2x$, sehingga memunculkan konstanta ganda.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemaksa gabungan multi-blok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit solusi umum utuh $y = y_h + y_{p1} + y_{p2} + \dots$ dari pemaksa majemuk dengan satu blok beresonansi dan blok lain tidak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengisolasi blok resonansi dari blok normal.</li>
    <li>Menjaga konsistensi tanda saat menjumlahkan kembali.</li>
    <li>Verifikasi terpisah untuk tiap sub-solusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebenaran $y_p = \sum y_{pi}$ dijamin bila setiap pasangan $(y_{pi}, g_i)$ lulus uji substitusi $L[y_{pi}] - g_i(x) \equiv 0$ secara sendiri-sendiri. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelesaikan soal multi-blok:</p>
  <ul>
    <li>Cari $y_h$ dulu dan daftar akar karakteristiknya.</li>
    <li>Tandai $s_i$ pada masing-masing blok $g_i(x)$.</li>
    <li>Selesaikan tiap $y_{pi}$, uji balik satu per satu, lalu rakit $y(x)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 4y = 4x + 8e^{2x}$, akar $r = \pm 2$. Blok 1 ($4x, s=0$): $y_{p1} = -x$. Blok 2 ($8e^{2x}, s=1$): $P'(2) = 4 \implies y_{p2} = 2xe^{2x}$. Solusi umum: $y = C_1 e^{2x} + C_2 e^{-2x} - x + 2xe^{2x}$.</p>
  <ul>
    <li>Selesaikan penuh $y'' + y = 2x + 4\cos x + 5e^{2x}$.</li>
    <li>Buat daftar $s_i$ untuk tiap blok pada $y'' - 2y' + y = 3 + 2e^x + e^{-x}\sin x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada persamaan orde dua; latihan orde tiga ditempatkan di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok metode dasar (Bab 1–6) sebelum mendalami resonansi pada Bab 7–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada satu blok $y_{pi}$ saja alih-alih pada jumlah total $y_h + \sum y_{pi}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Resonansi saat pemaksa sejenis homogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara mendalam fenomena resonansi murni ketika frekuensi atau eksponen pemaksa tepat sama dengan akar karakteristik persamaan homogen.</p>

  <details>
  <summary><h3>A. Mekanisme pertumbuhan amplitudo linier t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi khusus $y_p = \frac{F_0}{2m\omega_0} t\sin(\omega_0 t)$ untuk $y'' + \omega_0^2 y = \frac{F_0}{m}\cos(\omega_0 t)$ dan menjelaskan pertumbuhan amplitudonya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi disuplai sefase terus-menerus pada sistem tanpa redaman.</li>
    <li>Amplitudo tumbuh sebanding lurus dengan $t$: selubung $\pm \frac{F_0}{2m\omega_0} t$.</li>
    <li>Pembuktian diferensiasi langsung dari tebakan $t(A\cos\omega_0 t + B\sin\omega_0 t)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resonansi murni terjadi pada osilator tak teredam $y'' + \omega_0^2 y = f_0\cos(\omega_0 t)$ saat frekuensi pemaksa $\omega$ tepat sama dengan frekuensi alami $\omega_0 = \sqrt{k/m}$. Solusi khususnya adalah $y_p(t) = \frac{f_0}{2\omega_0} t\sin(\omega_0 t)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan langsung:</p>
  <ul>
    <li>Tetapkan tebakan resonansi $y_p = t(A\cos\omega_0 t + B\sin\omega_0 t)$.</li>
    <li>Hitung $y_p'' + \omega_0^2 y_p = -2A\omega_0\sin\omega_0 t + 2B\omega_0\cos\omega_0 t$.</li>
    <li>Samakan dengan $f_0\cos\omega_0 t$ sehingga $A = 0$ dan $B = f_0 / (2\omega_0)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y = 8\cos 2t$ ($\omega_0 = 2, f_0 = 8$), $y_p(t) = \frac{8}{2(2)} t\sin 2t = 2t\sin 2t$. Pada $t = 10$, selubung amplitudo telah mencapai $\pm 20$, padahal saat $t = 0$ bernilai $0$.</p>
  <ul>
    <li>Turunkan solusi khusus $y'' + 9y = 12\sin 3t$.</li>
    <li>Tentukan waktu pertama $t > 0$ ketika selubung $|y_p(t)|$ mencapai nilai $10$ pada $y'' + 4y = 8\cos 2t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan efek redaman linier (dibahas pada Bab 9 dan Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Pendalaman formal dari intuisi resonansi Bab 1.F dan Bab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis $y_p = \frac{f_0}{2\omega_0} t\cos(\omega_0 t)$ untuk pemaksa $\cos(\omega_0 t)$; terjadi pergeseran fase $90^\circ$ ($\pi/2$) sehingga menghasilkan $\sin(\omega_0 t)$.</p>

  </details>

  <details>
  <summary><h3>B. Resonansi sebagai limit fenomena layangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi resonansi $t\sin(\omega_0 t)$ sebagai limit $\omega \to \omega_0$ dari selisih kosinus $\frac{\cos\omega t - \cos\omega_0 t}{\omega_0^2 - \omega^2}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas trigonometri $\cos\omega t - \cos\omega_0 t = 2\sin\frac{\omega_0+\omega}{2}t\sin\frac{\omega_0-\omega}{2}t$.</li>
    <li>Gelombang layangan (beats) saat $\omega \approx \omega_0$.</li>
    <li>Penerapan aturan L'Hôpital saat $\omega \to \omega_0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $\omega \neq \omega_0$ pada $y'' + \omega_0^2 y = f_0\cos\omega t$ dengan syarat awal nol, solusinya adalah $y(t) = \frac{f_0}{\omega_0^2 - \omega^2}(\cos\omega t - \cos\omega_0 t) = \frac{2f_0}{\omega_0^2 - \omega^2}\sin\left(\frac{\omega_0 - \omega}{2}t\right)\sin\left(\frac{\omega_0 + \omega}{2}t\right)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proses pengambilan limit:</p>
  <ul>
    <li>Tulis solusi MNA nol untuk $\omega \neq \omega_0$.</li>
    <li>Terapkan aturan L'Hôpital terhadap peubah $\omega$ saat $\omega \to \omega_0$.</li>
    <li>Peroleh $\lim_{\omega \to \omega_0} \frac{-t\sin\omega t}{-2\omega} = \frac{t\sin\omega_0 t}{2\omega_0}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil $y'' + 9y = 6\cos\omega t$ ($y(0) = y'(0) = 0$). Untuk $\omega = 2{,}9$, selubung berosilasi lambat dengan frekuensi setengah selisih $0{,}05\,\text{rad/s}$ dan amplitudo puncak $\frac{2(6)}{9 - 8{,}41} = \frac{12}{0{,}59} \approx 20{,}34$. Saat $\omega \to 3$, selubung meregang tak terbatas menjadi $t\sin 3t$.</p>
  <ul>
    <li>Hitung amplitudo puncak layangan pada $y'' + 4y = 4\cos 1{,}9t$ ($y(0)=y'(0)=0$).</li>
    <li>Verifikasi limit $\omega \to 2$ dengan L'Hôpital.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis akustik musik tidak dibahas mendalam di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan fisis yang halus antara frekuensi dekat (layangan) dan resonansi eksak.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa syarat awal nol ($y(0) = y'(0) = 0$) penting agar muncul suku $-\cos\omega_0 t$ yang membentuk layangan.</p>

  </details>

  <details>
  <summary><h3>C. Mengalikan peubah bebas untuk kasus eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor pengali $x$ pada pemaksa eksponensial $K e^{\alpha x}$ dan memeriksa keabsahan melalui aturan hasil kali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan $x e^{\alpha x}$ dan $x^2 e^{\alpha x}$.</li>
    <li>Sebab matematis mengapa konstanta di depan $e^{\alpha x}$ saling meniadakan.</li>
    <li>Penerapan syarat awal setelah menambahkan $y_p$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan $L[y] = K e^{\alpha x}$ dengan $P(\alpha) = 0$, suku pengali $x$ menghasilkan komponen baru $x P'(\alpha) e^{\alpha x}$ yang tidak mungkin dihasilkan oleh $y_h$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengecekan resonansi eksponensial:</p>
  <ul>
    <li>Hitung $P(\alpha)$ dan $P'(\alpha)$.</li>
    <li>Jika $P(\alpha) = 0$ dan $P'(\alpha) \neq 0$, substitusi $y_p = Ax e^{\alpha x}$.</li>
    <li>Uji kembali residu $L[y_p] - K e^{\alpha x} = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 3y' + 2y = 4e^{2x}$, $r = 1, 2$ sehingga $P(2) = 0, P'(2) = 2(2) - 3 = 1$. Maka $y_p = 4xe^{2x}$. Dengan $y(0) = 1, y'(0) = 0$: $y = C_1 e^x + C_2 e^{2x} + 4xe^{2x}$ memberi $C_1 = 6, C_2 = -5$ sehingga solusi MNA adalah $y(x) = 6e^x - 5e^{2x} + 4xe^{2x}$ (uji: $y(0) = 6 - 5 = 1$ dan $y'(0) = 6 - 10 + 4 = 0$).</p>
  <ul>
    <li>Selesaikan MNA $y'' - y = 6e^x$ dengan $y(0) = 0, y'(0) = 0$.</li>
    <li>Buktikan bahwa $y_p = Ae^x$ gagal pada soal di atas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus eksponensial orde tinggi ($s \geq 3$) dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi resonansi harmonik (subbab A) dengan resonansi eksponensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan turunan produk dari $4xe^{2x}$ (yakni $+4e^{2x}$) ketika menerapkan syarat awal $y'(0)$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung energi sesaat pada resonansi murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa energi mekanik total $E(t) = \frac{1}{2}m(y')^2 + \frac{1}{2}ky^2$ tumbuh kuadratik terhadap $t$ saat resonansi murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi mekanik pada osilator harmonik tertekan.</li>
    <li>Hubungan daya sesaat $P(t) = F(t) v(t) \geq 0$ rata-rata positif.</li>
    <li>Implikasi fisis mengapa resonansi murni tidak dapat bertahan selamanya tanpa kerusakan atau redaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi murni $y_p(t) = \frac{F_0}{2m\omega_0} t\sin(\omega_0 t)$, kecepatan kira-kira sefase dengan gaya pemaksa $F_0\cos(\omega_0 t)$, sehingga rata-rata daya masuk selalu positif dan energi mekanik tumbuh proporsional terhadap $t^2$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian energi:</p>
  <ul>
    <li>Hitung $y_p'(t) = \frac{F_0}{2m\omega_0}(\sin\omega_0 t + \omega_0 t\cos\omega_0 t)$.</li>
    <li>Substitusikan $y_p, y_p'$ ke $E(t) = \frac{1}{2}m(y_p')^2 + \frac{1}{2}m\omega_0^2 y_p^2$.</li>
    <li>Pertahankan suku dominan $t^2$: $E(t) \approx \frac{F_0^2}{8m} t^2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $m = 1\,\text{kg}, k = 4\,\text{N/m}, F_0 = 8\,\text{N}$ ($\omega_0 = 2$), $y_p(t) = 2t\sin 2t$. Pada $t = \pi$, $E(\pi) \approx \frac{64}{8} \pi^2 = 8\pi^2 \approx 78{,}96\,\text{J}$.</p>
  <ul>
    <li>Hitung taksiran energi pada $t = 2\pi$ dan bandingkan dengan $E(\pi)$.</li>
    <li>Jelaskan mengapa rasio $E(2\pi)/E(\pi) \approx 4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori kelelahan material struktur dibahas secara pengantar di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alasan fisis mengapa model linier tak teredam memiliki batas keabsahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi hanya tumbuh linier terhadap $t$ mengikuti amplitudo; energi sebanding dengan <em>kuadrat</em> amplitudo.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpandu mengenali resonansi tersembunyi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan resonansi yang tersamar di dalam identitas trigonometri seperti $\cos^2\beta x$ atau $\sin\beta x \cos\beta x$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan identitas sudut rangkap sebelum mencari $y_p$.</li>
    <li>$\cos^2\beta x = \frac{1}{2} + \frac{1}{2}\cos 2\beta x$.</li>
    <li>$\sin\beta x \cos\beta x = \frac{1}{2}\sin 2\beta x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemaksa berbentuk pangkat atau perkalian sinus/kosinus wajib dilinierkan dulu dengan identitas trigonometri agar frekuensi efektifnya tampak jelas terhadap akar karakteristik. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembongkaran identitas:</p>
  <ul>
    <li>Ubah $\cos^2\beta x$, $\sin^2\beta x$, atau $\sin\alpha x\cos\beta x$ ke jumlah suku frekuensi tunggal.</li>
    <li>Bandingkan tiap frekuensi baru dengan $\omega_0$.</li>
    <li>Terapkan superposisi Bab 6 dengan nilai $s_i$ masing-masing.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 16y = 12\cos^2 2t$, ubah ruas kanan menjadi $6 + 6\cos 4t$. Akar karakteristik $r = \pm 4i$ tidak beririsan dengan $0$, namun tepat beririsan dengan $\cos 4t$! Maka $y_{p1} = \frac{6}{16} = \frac{3}{8}$ dan $y_{p2} = \frac{6}{2(4)} t\sin 4t = \frac{3}{4} t\sin 4t$.</p>
  <ul>
    <li>Deteksi resonansi tersembunyi pada $y'' + 4y = 8\sin t \cos t$.</li>
    <li>Selesaikan penuh $y'' + 36y = 10\sin^2 3t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Deret Fourier untuk pemaksa periodik umum dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman resonansi murni sebelum masuk ke resonansi orde tinggi Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan $y'' + 16y = 12\cos^2 2t$ bebas resonansi karena melihat angka $2$ bukan $4$.</p>

  </details>

  <details>
  <summary><h3>F. Uji perbedaan kurva solusi s = 0 vs s = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sketsa grafik solusi periodik terbatas ($s = 0$) dari osilasi dengan selubung mengembang linier ($s = 1$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan sifat keterbatasan $|y_p(t)| \leq M$ vs tak terbatas.</li>
    <li>Menggambar garis selubung $\pm B t$ sebagai pemandu kurva.</li>
    <li>Titik nol solusi resonansi tetap periodik dengan jarak $\pi / \omega_0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y_p(t) = Bt\sin(\omega_0 t)$, periode antar-nol tetap konstan $T/2 = \pi/\omega_0$, tetapi tinggi puncak berturut-turut meningkat dalam deret aritmetika. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuat sketsa cepat:</p>
  <ul>
    <li>Gambar garis putus-putus $y = +Bt$ dan $y = -Bt$ dari titik asal.</li>
    <li>Tandai titik nol di $t = k\pi / \omega_0$ ($k = 0, 1, 2, \dots$).</li>
    <li>Gambar kurva sinus yang menyentuh selubung di antara tiap dua titik nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y_p(t) = 2t\sin 2t$, titik nol terjadi di $t = 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}, \dots$. Puncak positif pertama berada sekitar $t = \frac{\pi}{4} \approx 0{,}785$ dengan nilai $\approx 1{,}57$; puncak positif berikutnya sekitar $t = \frac{5\pi}{4}$ dengan nilai $\approx 7{,}85$.</p>
  <ul>
    <li>Taksir tiga puncak pertama dari $y_p(t) = \frac{1}{2}t\sin t$.</li>
    <li>Jelaskan apakah kurva resonansi selalu memiliki amplitudo lebih besar dari kurva $s = 0$ pada $t$ sangat kecil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuatan grafik digital menggunakan perangkat lunak di luar cakupan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi intuisi visual atas rumus analitik subbab A–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar puncak resonansi tepat di tengah tanpa memperhitungkan kemiringan selubung (sebenarnya bergeser sedikit ke kanan).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Resonansi orde tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas aturan resonansi ke persamaan linier koefisien konstan orde tiga dan empat ($a_n y^{(n)} + \dots + a_0 y = g(x)$), di mana multiplisitas akar $s$ dapat bernilai $2, 3,$ bahkan $4$.</p>

  <details>
  <summary><h3>A. Aturan modifikasi umum untuk akar bermultiplisitas s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor pengali $x^s$ untuk sembarang orde persamaan ketika $P(\alpha) = P'(\alpha) = \dots = P^{(s-1)}(\alpha) = 0$ dan $P^{(s)}(\alpha) \neq 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum $y_p = \frac{K}{P^{(s)}(\alpha)} x^s e^{\alpha x}$ untuk eksponensial.</li>
    <li>Bentuk umum $P^{(s)}(\alpha)$ melalui faktorial $s!$ pada faktor $(r - \alpha)^s$.</li>
    <li>Syarat tidak boleh berhenti di $s - 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila persamaan karakteristik $P(r) = 0$ memiliki akar $\alpha$ dengan multiplisitas tepat $s$, maka solusi khusus untuk $P(D)y = K e^{\alpha x}$ adalah $y_p(x) = \frac{K}{P^{(s)}(\alpha)} x^s e^{\alpha x}$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tiga langkah:</p>
  <ul>
    <li>Faktorkan $P(r)$ secara penuh menjadi $(r - \alpha)^s Q(r)$ dengan $Q(\alpha) \neq 0$.</li>
    <li>Hitung $P^{(s)}(\alpha) = s! \cdot Q(\alpha)$.</li>
    <li>Tuliskan langsung $y_p = \frac{K}{s! Q(\alpha)} x^s e^{\alpha x}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y''' - 3y'' + 3y' - y = 6e^x$, $P(r) = (r - 1)^3$, jadi $\alpha = 1, s = 3, Q(1) = 1$. Maka $P'''(1) = 3! \cdot 1 = 6$, sehingga $y_p = \frac{6}{6} x^3 e^x = x^3 e^x$.</p>
  <ul>
    <li>Selesaikan $y''' - 6y'' + 12y' - 8y = 12e^{2x}$.</li>
    <li>Cari $y_p$ untuk $y^{(4)} - y = 4e^x$ (periksa nilai $s$!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan dengan koefisien tak konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan langsung dari Bab 4.B–C ke orde sembarang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $P^{(s)}(\alpha) = Q(\alpha)$ tanpa mengali $s!$, sehingga jawaban meleset sebesar faktor $s!$.</p>

  </details>

  <details>
  <summary><h3>B. Resonansi harmonik ganda pada persamaan orde empat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi khusus $y_p = A x^2\cos\omega x$ (atau $\sin\omega x$) ketika akar kompleks $\pm i\omega$ bermultiplisitas dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik $(D^2 + \omega^2)^2 y = g(x)$.</li>
    <li>Pertumbuhan amplitudo kuadratik $t^2$ vs linier $t$.</li>
    <li>Penggunaan notasi kompleks Euler untuk menyederhanakan aljabar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $(D^2 + \omega^2)^2 y = K\cos\omega x$, akar $\pm i\omega$ memiliki multiplisitas $s = 2$, sehingga tebakan menjadi $y_p = x^2(A\cos\omega x + B\sin\omega x)$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian dengan rumus kompleks:</p>
  <ul>
    <li>Tulis $P(D) = (D^2 + \omega^2)^2$ dan $P(r) = (r - i\omega)^2 (r + i\omega)^2$.</li>
    <li>Tentukan $Q(i\omega) = (2i\omega)^2 = -4\omega^2$ dan $s! = 2! = 2$.</li>
    <li>Ambil bagian real dari $\frac{K}{2(-4\omega^2)} x^2 e^{i\omega x}$, yakni $y_p = -\frac{K}{8\omega^2} x^2\cos\omega x$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y^{(4)} + 8y'' + 16y = \cos 2x$, $P(r) = (r^2 + 4)^2$ sehingga $\omega = 2, s = 2$. Dengan rumus di atas: $y_p = -\frac{1}{8(4)} x^2\cos 2x = -\frac{1}{32} x^2\cos 2x$. Uji substitusi langsung mengonfirmasi residu identik nol.</p>
  <ul>
    <li>Hitung $y_p$ untuk $y^{(4)} + 2y'' + y = 8\sin t$.</li>
    <li>Bandingkan pertumbuhan amplitudo $s = 1$ dan $s = 2$ pada $t = 10$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model balok terkopel ganda dibahas singkat di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi resonansi harmonik Bab 7 ke sistem orde empat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktor $x^2$ mengubah $\cos$ menjadi $\sin$; pada $s = 2$, pemaksa $\cos$ kembali menghasilkan $\cos$ (dengan tanda minus).</p>

  </details>

  <details>
  <summary><h3>C. Resonansi akar nol berorde tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari $y_p$ ketika suku konstan atau polinom dipaksakan pada persamaan dengan $a_0 = a_1 = \dots = a_{s-1} = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar $r = 0$ bermultiplisitas $s$ sama dengan orde turunan terendah yang muncul.</li>
    <li>Kaitan dengan integrasi berulang $s$ kali.</li>
    <li>Contoh klasik teori lenturan balok $EI y^{(4)} = q(x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika persamaan berbentuk $y^{(s)} + \dots = P_n(x)$ (tidak memuat $y, y', \dots, y^{(s-1)}$), maka tebakan polinom berderajat $n$ wajib dikalikan $x^s$ sehingga berderajat efektif $n + s$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah efisiensi:</p>
  <ul>
    <li>Identifikasi turunan terendah $y^{(s)}$ yang memiliki koefisien tak nol.</li>
    <li>Susun tebakan $x^s(A_n x^n + \dots + A_0)$.</li>
    <li>Bila seluruh suku lain nol (mis. $y^{(4)} = q_0$), integrasikan langsung $s$ kali.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y''' + y' = 3x^2 + 6$, turunan terendah adalah $y'$ ($s = 1$). Tebakan $y_p = x(Ax^2 + Bx + C) = Ax^3 + Bx^2 + Cx$. Diperoleh $3A = 3 \implies A = 1$; $2B = 0 \implies B = 0$; $6A + C = 6 \implies C = 0$. Jadi $y_p = x^3$.</p>
  <ul>
    <li>Selesaikan $y^{(4)} + 4y'' = 24x$.</li>
    <li>Cari solusi khusus persamaan lenturan balok $y^{(4)} = q_0$ dengan $q_0$ konstan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Syarat batas ujung jepit/tumpuan balok dibahas di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan Bab 3.B ke persamaan orde tiga dan empat.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa pada $y''' + y' = 3x^2 + 6$, $y_p = Ax^3 + Bx^2 + Cx$ masih menghasilkan $6A$ di suku konstanta akibat $y'''$.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan laju tumbuh s = 1, 2, 3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara kuantitatif lonjakan amplitudo atau nilai solusi akibat kenaikan multiplisitas akar $s$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan $x^s$ pada $x = 2, 5, 10$.</li>
    <li>Dampak pada waktu kegagalan komponen mekanik.</li>
    <li>Kontrol desain: memisahkan akar kembar agar tidak menjadi resonansi orde tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pemaksa yang sejenis dengan akar bermultiplisitas $s$, rasio amplitudo antara kasus $s$ dan $s - 1$ tumbuh secara linier sebesar $O(x)$. <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membandingkan sensitivitas:</p>
  <ul>
    <li>Evaluasi selubung $x^s$ pada titik uji yang sama ($x = 1, 5, 10$).</li>
    <li>Bandingkan persen kenaikan relatif terhadap kasus dasar $s = 0$.</li>
    <li>Catat ambang batas fisik di mana model linier tidak lagi valid.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x = 10$, faktor $x^0 = 1$, $x^1 = 10$, $x^2 = 100$, dan $x^3 = 1.000$. Jadi meski koefisien awal kecil ($\frac{1}{32}$ pada Bab 8.B), pada $x = 10$ nilainya telah membesar menjadi $\frac{100}{32} = 3{,}125$, dan pada $x = 50$ mencapai $\frac{2500}{32} = 78{,}125$.</p>
  <ul>
    <li>Hitung nilai selubung pada $x = 20$ untuk $y_p = -\frac{1}{32}x^2\cos 2x$ vs $y_p = \frac{1}{4}x\sin 2x$.</li>
    <li>Tentukan di titik $x > 0$ mana kurva $\frac{1}{32}x^2$ melampaui $\frac{1}{4}x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan efek nonlinier pegas keras (hardening spring).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori resonansi orde tinggi dengan analisis batas aman di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kecil-besarnya efek resonansi hanya dari koefisien di depan $x^s$ tanpa memperhitungkan pangkat $x^s$.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa resonansi persamaan orde tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit tebakan $y_p$ pada persamaan orde 3 atau 4 agar tidak ada akar yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memfaktorkan polinomial derajat 3/4 secara menyeluruh.</li>
    <li>Menguji akar kompleks dan akar real sekaligus.</li>
    <li>Memastikan semua blok $g(x)$ diperiksa terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multiplisitas total $s$ dihitung pada $\mathbb{C}$ (termasuk akar kompleks konjugat dan akar real nol). <em>Rujukan: (Nagle, Saff, &amp; Snider, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan audit orde tinggi:</p>
  <ul>
    <li>Pastikan jumlah akar (terhitung dengan multiplisitasnya) sama dengan orde persamaan $n$.</li>
    <li>Cocokkan tiap blok pemaksa dengan daftar akar tersebut.</li>
    <li>Gunakan faktor $x^s$ sesuai jumlah kemunculan akar yang cocok, lalu uji balik residu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y^{(4)} - 2y'' + y = e^x + \cos x$, faktorkan $P(r) = (r^2 - 1)^2 = (r - 1)^2(r + 1)^2$. Akar: $1, 1, -1, -1$. Maka blok $e^x$ memiliki $s = 2$ (akar kembar dua), sedangkan blok $\cos x$ memiliki $s = 0$ (tidak ada akar $\pm i$).</p>
  <ul>
    <li>Audit nilai $s$ untuk tiap suku pada $(D^2 + 1)(D - 2)^2 y = 3e^{2x} + 4\sin x + 5x$.</li>
    <li>Tulis bentuk tebakan lengkap tanpa menghitung koefisien.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode numerik pencarian akar derajat 5+ berada di luar ruang lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebelum masuk ke topik utama frekuensi kritis (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari akar real saja dan melewatkan akar kompleks $\pm i\omega$ saat memeriksa pemaksa sinus/kosinus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Frekuensi kritis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan frekuensi alami tak teredam $\omega_0$, frekuensi osilasi teredam $\omega_d$, dan frekuensi resonansi (kritis) $\omega_r$ tempat amplitudo respon tunak mencapai maksimum global.</p>

  <details>
  <summary><h3>A. Turunan amplitudo untuk mencari frekuensi puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus frekuensi kritis $\omega_r = \sqrt{\omega_0^2 - 2\gamma^2}$ dari syarat ekstrem $dR/d\omega = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan fungsi penyebut $h(\omega) = (\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2$ dengan $\gamma = c/(2m)$.</li>
    <li>Meminimumkan $h(\omega)$ ekuivalen dengan memaksimumkan $R(\omega) = f_0 / \sqrt{h(\omega)}$.</li>
    <li>Menghitung $h'(\omega) = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem $y'' + 2\gamma y' + \omega_0^2 y = f_0\cos\omega t$, amplitudo tunak $R(\omega) = \frac{f_0}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2}}$ mencapai maksimum pada frekuensi kritis $\omega_r = \sqrt{\omega_0^2 - 2\gamma^2}$ bila $\omega_0^2 > 2\gamma^2$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan kalkulus:</p>
  <ul>
    <li>Tulis $u = \omega^2$ agar penyebut menjadi kuadratik $h(u) = (\omega_0^2 - u)^2 + 4\gamma^2 u$.</li>
    <li>Turunkan: $h'(u) = -2(\omega_0^2 - u) + 4\gamma^2 = 0 \implies u = \omega_0^2 - 2\gamma^2$.</li>
    <li>Karena $u \geq 0$, syarat puncak interior adalah $\omega_0^2 > 2\gamma^2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y'' + 2y' + 100y = 100\cos\omega t$, $\gamma = 1, \omega_0 = 10$ ($\omega_0^2 = 100 > 2$). Maka $\omega_r = \sqrt{100 - 2} = \sqrt{98} = 7\sqrt{2} \approx 9{,}8995\,\text{rad/s}$. Nilai puncak $R(\omega_r) = \frac{100}{2(1)\sqrt{99}} \approx 5{,}0252$.</p>
  <ul>
    <li>Turunkan $\omega_r$ dan $R(\omega_r)$ untuk $y'' + 4y' + 25y = 50\cos\omega t$.</li>
    <li>Bandingkan $R(\omega_r)$ dengan $R(\omega_0)$ pada soal di atas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Faktor pembesaran tak berdimensi $M(\omega)$ dibahas mendalam pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan fungsi $R(\beta)$ dari Bab 5.D ke optimasi eksak.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah $2\gamma^2 < \omega_0^2$, sehingga menulis akar dari bilangan negatif saat redaman besar.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan tiga frekuensi: alami, teredam, dan kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan $\omega_r < \omega_d < \omega_0$ pada sistem teredam lemah dan menjelaskan makna fisis masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi alami tak teredam: $\omega_0 = \sqrt{k/m}$.</li>
    <li>Frekuensi osilasi teredam (bebas): $\omega_d = \sqrt{\omega_0^2 - \gamma^2}$.</li>
    <li>Frekuensi kritis (puncak respon paksa): $\omega_r = \sqrt{\omega_0^2 - 2\gamma^2}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam rasio redaman $\zeta = \gamma / \omega_0$, ketiga frekuensi dinyatakan oleh $\omega_0$, $\omega_d = \omega_0\sqrt{1 - \zeta^2}$, dan $\omega_r = \omega_0\sqrt{1 - 2\zeta^2}$. Untuk $0 < \zeta < 1/\sqrt{2}$, selalu berlaku $\omega_r < \omega_d < \omega_0$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pengecekan:</p>
  <ul>
    <li>Hitung $\omega_0 = \sqrt{k/m}$ dan $\gamma = c / (2m)$.</li>
    <li>Hitung rasio redaman $\zeta = \gamma / \omega_0$.</li>
    <li>Evaluasi $\omega_d$ (bila $\zeta < 1$) dan $\omega_r$ (bila $\zeta < 1/\sqrt{2} \approx 0{,}7071$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\omega_0 = 10$ dan $\zeta = 0{,}1$ ($\gamma = 1$): $\omega_r = 10\sqrt{0{,}98} \approx 9{,}8995$, $\omega_d = 10\sqrt{0{,}99} \approx 9{,}9499$, dan $\omega_0 = 10{,}0000$. Selisih ketiganya mengecil mendekati nol saat $\zeta \to 0$.</p>
  <ul>
    <li>Hitung dan urutkan $\omega_r, \omega_d, \omega_0$ untuk $\omega_0 = 10, \zeta = 0{,}5$.</li>
    <li>Apa yang terjadi saat $\zeta = 0{,}8$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sistem redaman kritis ($\zeta = 1$) tidak memiliki osilasi bebas maupun puncak resonansi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas istilah yang sering tertukar antara Bab 5, Bab 7, dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\omega_d$ sebagai lokasi puncak amplitudo terpaksa; puncak sebenarnya lebih rendah lagi di $\omega_r$.</p>

  </details>

  <details>
  <summary><h3>C. Ambang rasio redaman penghapus puncak resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pada $\zeta \geq 1/\sqrt{2} \approx 0{,}7071$, amplitudo tunak $R(\omega)$ turun monoton dan puncak resonansi lenyap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $\omega_0^2 - 2\gamma^2 \leq 0 \iff \zeta \geq 1/\sqrt{2}$.</li>
    <li>Implikasi perancangan peredam agar kurva $R(\omega) \leq R(0)$ untuk semua $\omega$.</li>
    <li>Kaitan dengan nilai ambang $-3\,\text{dB}$ pada rekayasa dasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika rasio redaman $\zeta \geq \frac{1}{\sqrt{2}} \approx 0{,}7071$, fungsi $R(\omega)$ tidak memiliki puncak interior dan nilai maksimumnya tepat di $\omega = 0$ sebesar $R(0) = F_0 / k$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ambang anti-resonansi:</p>
  <ul>
    <li>Hitung $c_{\text{min}} = \sqrt{2mk}$ (setara $\zeta = 1/\sqrt{2}$).</li>
    <li>Bandingkan nilai redaman aktual $c$ dengan $c_{\text{min}}$.</li>
    <li>Jika $c \geq c_{\text{min}}$, sistem aman dari lonjakan amplitudo pada seluruh spektrum frekuensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk massa $m = 2\,\text{kg}$ dan pegas $k = 50\,\text{N/m}$, redaman kritis penuh adalah $c_{\text{cr}} = 2\sqrt{100} = 20\,\text{Ns/m}$, tetapi untuk menghilangkan puncak resonansi cukup $c \geq \sqrt{2(2)(50)} = \sqrt{200} \approx 14{,}14\,\text{Ns/m}$.</p>
  <ul>
    <li>Hitung $c_{\text{min}}$ penghapus puncak untuk $m = 5, k = 45$.</li>
    <li>Verifikasi bahwa pada $c = 15, m = 5, k = 45$, $R(3) < R(0)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Topik kontrol aktif getaran tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan syarat keberadaan akar subbab A untuk keputusan rekayasa praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sistem harus <em>critically damped</em> ($\zeta = 1$) agar tidak punya puncak resonansi; cukup $\zeta \geq 0{,}7071$.</p>

  </details>

  <details>
  <summary><h3>D. Pergeseran fase di sekitar frekuensi kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut fase $\delta(\omega) = \arctan\left(\frac{2\gamma\omega}{\omega_0^2 - \omega^2}\right)$ dan menjelaskan lompatan fase di sekitar $\omega_0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $\omega \ll \omega_0$, $\delta \approx 0$ (sefase dengan gaya).</li>
    <li>Tepat di $\omega = \omega_0$, $\delta = \pi / 2$ ($90^\circ$, tertinggal seperempat siklus).</li>
    <li>Pada $\omega \gg \omega_0$, $\delta \to \pi$ ($180^\circ$, berlawanan fase).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut keterlambatan fase respon tunak terhadap gaya pemaksa $F_0\cos\omega t$ diberikan oleh $\tan\delta = \frac{2\gamma\omega}{\omega_0^2 - \omega^2}$ dengan $\delta \in [0, \pi]$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membaca fase:</p>
  <ul>
    <li>Evaluasi tanda pembilang ($2\gamma\omega \geq 0$) dan penyebut ($\omega_0^2 - \omega^2$).</li>
    <li>Jika $\omega < \omega_0$, $\delta \in (0, \pi/2)$.</li>
    <li>Jika $\omega > \omega_0$, $\delta \in (\pi/2, \pi)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem $y'' + 2y' + 100y = 100\cos\omega t$: saat $\omega = 1$, $\delta = \arctan(2/99) \approx 0{,}020\,\text{rad}$ (sefase). Saat $\omega = 10$, $\delta = \pi/2 \approx 1{,}571\,\text{rad}$. Saat $\omega = 20$, $\delta = \pi + \arctan(40/-300) \approx 3{,}009\,\text{rad}$ (hampir berlawanan fase).</p>
  <ul>
    <li>Hitung $\delta$ pada $\omega = 5, 10, 15$ untuk $y'' + 0{,}5y' + 100y = 100\cos\omega t$.</li>
    <li>Jelaskan mengapa semakin kecil redaman, semakin tajam transisi fase di $\omega = \omega_0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Diagram Bode fasa tingkat lanjut dibahas pada buku sistem kendali (bidang lain).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan amplitudo (subbab A–C) dengan informasi fase dari Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\delta$ negatif ketika $\omega > \omega_0$; secara fisis respon selalu <em>tertinggal</em> dari gaya pemaksa.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan diagnostik spektrum frekuensi kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum daerah kerja frekuensi rendah ($\omega \ll \omega_0$), daerah resonansi ($\omega \approx \omega_0$), dan daerah isolasi ($\omega \gg \omega_0$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah kendali kekakuan ($\omega \ll \omega_0$): $R \approx F_0 / k$.</li>
    <li>Daerah kendali redaman ($\omega \approx \omega_0$): $R \approx F_0 / (c\omega_0)$.</li>
    <li>Daerah kendali massa ($\omega \gg \omega_0$): $R \approx F_0 / (m\omega^2)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga rezim kerja frekuensi membantu perancang menentukan parameter mana ($k$, $c$, atau $m$) yang paling efektif diubah untuk menekan amplitudo getaran. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi diagnosa cepat:</p>
  <ul>
    <li>Hitung rasio frekuensi $u = \omega / \omega_0$.</li>
    <li>Jika $u < 0{,}5$, perbesar kekakuan $k$ untuk menekan amplitudo.</li>
    <li>Jika $0{,}8 \leq u \leq 1{,}2$, perbesar redaman $c$ atau geser $\omega_0$.</li>
    <li>Jika $u > \sqrt{2}$, amplitudo sudah lebih kecil daripada statis $R(0)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin berputar dengan $\omega = 20\,\text{rad/s}$ di atas pondasi $\omega_0 = 10\,\text{rad/s}$ ($u = 2 > \sqrt{2}$), sistem berada di rezim isolasi: responnya lebih kecil dari simpangan statis dan justru memburuk bila redaman dinaikkan terlalu tinggi.</p>
  <ul>
    <li>Tentukan rezim kerja untuk $u = 0{,}3$, $u = 1{,}0$, dan $u = 3{,}0$.</li>
    <li>Sebutkan parameter utama yang diubah pada masing-masing rezim.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Desain isolator karet atau pegas aktual masuk rumpun rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum beralih ke pemaksa berperiode umum (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah redaman pada daerah isolasi ($u > \sqrt{2}$) sambil berharap amplitudo makin kecil; justru gaya yang diteruskan membesar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemaksa berperiode umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan superposisi pada pemaksa periodik non-sinusoidal melalui dekomposisi harmonik (deret Fourier), termasuk konsep resonansi harmonik ke-$k$ ketika $k\omega = \omega_0$.</p>

  <details>
  <summary><h3>A. Pemaksa jumlah harmonik diskret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari respon tunak pada pemaksa multi-frekuensi $g(t) = \sum_{k=1}^N (a_k\cos k\omega t + b_k\sin k\omega t)$ secara blok per blok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap harmonik ke-$k$ memiliki amplitudo dan fase respon tersendiri.</li>
    <li>Harmonik yang dekat $\omega_0$ diperbesar jauh lebih kuat.</li>
    <li>Penjumlahan kembali memakai prinsip superposisi Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pemaksa multi-frekuensi $g(t) = \sum_{k=1}^N g_k(t)$, setiap suku $g_k$ dengan frekuensi $k\omega$ diselesaikan secara terpisah menjadi $y_{pk}(t)$, lalu dijumlahkan. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian:</p>
  <ul>
    <li>Identifikasi frekuensi masing-masing suku $k\omega$ dan periksa apakah ada yang sama dengan $\omega_0$.</li>
    <li>Selesaikan $L[y_{pk}] = g_k(t)$ satu per satu.</li>
    <li>Jumlahkan seluruh $y_{pk}(t)$ untuk memperoleh respon tunak total.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 9y = 8\cos t + 5\sin 2t$, $\omega_0 = 3$. Suku 1 ($\omega = 1$): $y_{p1} = \frac{8}{9 - 1}\cos t = \cos t$. Suku 2 ($\omega = 2$): $y_{p2} = \frac{5}{9 - 4}\sin 2t = \sin 2t$. Maka $y_p = \cos t + \sin 2t$.</p>
  <ul>
    <li>Selesaikan $y'' + 16y = 15\cos t + 7\sin 3t$.</li>
    <li>Bandingkan amplitudo kedua suku jika salah satu diubah ke $\cos 4t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema konvergensi deret Fourier secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemaksa harmonik Bab 5 dengan superposisi Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi seluruh ruas kanan dengan satu penyebut $(\omega_0^2 - \omega^2)$ yang sama untuk semua harmonik.</p>

  </details>

  <details>
  <summary><h3>B. Representasi deret Fourier fungsi periodik dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan sinyal persegi atau segitiga berperiode $T = 2\pi / \omega$ menjadi komponen DC $a_0/2$ dan harmonik $\cos k\omega t, \sin k\omega t$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi fundamental $\omega = 2\pi / T$.</li>
    <li>Rumus koefisien $a_0, a_k, b_k$ untuk fungsi periodik.</li>
    <li>Penggunaan simetri genap/ganjil untuk memotong separuh hitungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi periodik sepotong-sepotong mulus $g(t)$ berperiode $T = 2L$ memiliki deret Fourier $g(t) \sim \frac{a_0}{2} + \sum_{k=1}^{\infty} \left(a_k\cos\frac{k\pi t}{L} + b_k\sin\frac{k\pi t}{L}\right)$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan dekomposisi:</p>
  <ul>
    <li>Tentukan periode $T$ dan frekuensi dasar $\omega = 2\pi / T$.</li>
    <li>Periksa simetri: fungsi ganjil hanya memuat $b_k$; fungsi genap hanya memuat $a_0, a_k$.</li>
    <li>Ambil $3$–$5$ harmonik pertama yang paling dominan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang persegi ganjil berperiode $T = 2\pi$ ($\omega = 1$) bernilai $+1$ pada $(0,\pi)$ dan $-1$ pada $(-\pi,0)$ memiliki uraian $g(t) = \frac{4}{\pi}\left(\sin t + \frac{1}{3}\sin 3t + \frac{1}{5}\sin 5t + \dots\right)$.</p>
  <ul>
    <li>Tentukan frekuensi tiga harmonik pertama gelombang persegi berperiode $T = 2\,\text{s}$.</li>
    <li>Hitung rasio amplitudo harmonik ke-3 terhadap fundamental.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti konvergensi Dirichlet dan fenomena Gibbs di luar ruang lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan masukan multi-frekuensi untuk dianalisis pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal berperiode $T$ dengan frekuensi dasar $\omega \neq \omega_0$ mustahil memicu resonansi.</p>

  </details>

  <details>
  <summary><h3>C. Resonansi harmonik ke-k saat k omega = omega_0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi resonansi tersembunyi ketika kelipatan bulat frekuensi dasar ($k\omega$) tepat menyamai $\omega_0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi resonansi sub-harmonik $k\omega = \omega_0$ untuk $k = 1, 2, 3, \dots$.</li>
    <li>Pengaruh koefisien Fourier $a_k, b_k$ yang tak nol.</li>
    <li>Mengapa gelombang persegi dapat memicu resonansi di $\omega_0/3, \omega_0/5, \dots$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun frekuensi dasar $\omega < \omega_0$, pemaksa periodik non-sinusoidal tetap dapat memicu resonansi jika salah satu harmonik ke-$k$ yang berkoefisien tak nol memenuhi $k\omega = \omega_0$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur deteksi resonansi Fourier:</p>
  <ul>
    <li>Hitung rasio $k = \omega_0 / \omega$.</li>
    <li>Periksa apakah $k$ bilangan bulat positif (atau sangat dekat).</li>
    <li>Periksa apakah koefisien Fourier $a_k$ atau $b_k$ pada indeks $k$ tersebut tak nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah osilator $\omega_0 = 3\,\text{rad/s}$ didorong gelombang persegi ganjil $\omega = 1\,\text{rad/s}$. Walau $\omega = 1 \neq 3$, harmonik ke-3 memiliki koefisien $b_3 = \frac{4}{3\pi} \neq 0$ dan frekuensi $3(1) = 3 = \omega_0$, sehingga memicu resonansi murni!</p>
  <ul>
    <li>Pada $\omega_0 = 6\,\text{rad/s}$, tentukan semua frekuensi dasar gelombang persegi ganjil yang memicu resonansi pada 3 harmonik pertamanya.</li>
    <li>Jelaskan mengapa $\omega = 3\,\text{rad/s}$ tidak memicu resonansi pada gelombang persegi ganjil murni ($b_2 = 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Efek redaman pada harmonik tinggi dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7 (resonansi) pada sinyal periodik Bab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa $k = 1$ ($\omega = \omega_0$) dan menyatakan aman padahal harmonik $k = 3$ tepat beresonansi.</p>

  </details>

  <details>
  <summary><h3>D. Respon tunak deret dengan redaman lemah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis suku ke-$k$ solusi tunak sistem teredam $y_p(t) = \frac{a_0}{2\omega_0^2} + \sum_{k=1}^{\infty} R_k\cos(k\omega t - \delta_k)$ dan menaksir suku dominannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut membesar sebagai $O(k^2)$ sehingga harmonik sangat tinggi cepat teredam.</li>
    <li>Selektivitas resonansi: harmonik terdekat $\omega_0$ mendominasi kurva $y_p(t)$.</li>
    <li>Filter lolos-rendah mekanik alami.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan redaman $\gamma > 0$, setiap harmonik ke-$k$ memiliki amplitudo $R_k = \frac{\sqrt{a_k^2 + b_k^2}}{\sqrt{(\omega_0^2 - k^2\omega^2)^2 + 4\gamma^2 k^2\omega^2}}$, sehingga konvergensi $y_p(t)$ jauh lebih cepat daripada deret $g(t)$ itu sendiri. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menaksir respon periodik:</p>
  <ul>
    <li>Hitung $R_k$ untuk $k = 1, 2, 3, 5$ dan nilai statis $R_0 = a_0 / (2\omega_0^2)$.</li>
    <li>Tandai suku dengan $R_k$ terbesar sebagai komponen dominan.</li>
    <li>Abaikan ekor harmonik tinggi yang menyumbang kurang dari $1\%$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y'' + 0{,}2y' + 9y = \frac{4}{\pi}(\sin t + \frac{1}{3}\sin 3t + \frac{1}{5}\sin 5t + \dots)$: di $k = 1$, $R_1 \approx \frac{1{,}273}{8{,}00} \approx 0{,}159$; di $k = 3$ (resonansi teredam), $R_3 = \frac{0{,}424}{0{,}60} \approx 0{,}707$ (lebih dari $4\times$ fundamental!).</p>
  <ul>
    <li>Hitung $R_5$ pada contoh di atas dan bandingkan dengan $R_3$.</li>
    <li>Jelaskan mengapa respon $y_p(t)$ terlihat hampir seperti sinus murni $\sin 3t$ meskipun masukannya berbentuk persegi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Implementasi FFT/numerik di luar cakupan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan rumus amplitudo Bab 5.D dan Bab 9 ke deret Fourier.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong deret sebelum mencapai harmonik yang berdekatan dengan $\omega_0$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan sinyal sinusoidal vs persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan respon sistem terhadap gaya sinus murni dan gaya persegi beramplitudo sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien fundamental gelombang persegi adalah $4/\pi \approx 1{,}273$ kali amplitudo aslinya.</li>
    <li>Puncak respon gelombang persegi bisa jauh melebihi gelombang sinus.</li>
    <li>Penerapan superposisi berurutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang persegi beramplitudo $F_0$ mengandung komponen sinus fundamental beramplitudo $\frac{4}{\pi} F_0 \approx 1{,}273 F_0$, sehingga pada frekuensi yang sama pun responnya umumnya lebih besar daripada sinus murni $F_0\sin\omega t$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah komparasi:</p>
  <ul>
    <li>Hitung amplitudo harmonik fundamental $b_1 = 4F_0/\pi$.</li>
    <li>Hitung amplitudo respon terhadap sinus murni $F_0\sin\omega t$.</li>
    <li>Tambahkan koreksi harmonik ke-3 dan ke-5 pada gelombang persegi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem $y'' + 16y = g(t)$ dengan $\omega = 1$, sinus murni $g = \sin t$ memberi $R = \frac{1}{15} \approx 0{,}0667$. Gelombang persegi $\pm 1$ memberi $y_{p1} = \frac{4/\pi}{15}\sin t \approx 0{,}0849\sin t$, ditambah $y_{p3} = \frac{4/(3\pi)}{7}\sin 3t \approx 0{,}0606\sin 3t$.</p>
  <ul>
    <li>Uji perbandingan serupa pada $\omega = 2$ (harmonik ke-2 nol pada gelombang persegi ganjil).</li>
    <li>Bandingkan simpangan maksimum pada $t = \pi/2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sinyal acak atau stokastik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kepekaan memilih model beban periodik dalam soal aplikasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa amplitudo puncak gelombang persegi $\pm F_0$ dapat langsung dimodelkan sebagai $F_0\sin\omega t$ tanpa faktor $4/\pi$.</p>

  </details>

  <details>
  <summary><h3>F. Uji keabsahan pemotongan deret respon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas orde harmonik $N$ agar galat pemotongan respon tunak memenuhi toleransi tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi batas atas $|R_k|$ untuk $k > N$ saat $k\omega > \omega_0$.</li>
    <li>Peluruhan koefisien $|a_k, b_k| \leq C/k$ membuat $|R_k| = O(1/k^3)$.</li>
    <li>Syarat memilih $N > \omega_0 / \omega$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sinyal sepotong-sepotong mulus dengan koefisien $O(1/k)$, tail amplitudo respon meluruh secepat $O(1/k^3)$ setelah melewati $\omega_0 / \omega$, sehingga $N$ yang sedikit melebihi $\omega_0 / \omega$ biasanya sudah sangat akurat. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menetapkan batas $N$:</p>
  <ul>
    <li>Pastikan $N > \omega_0 / \omega$ sehingga seluruh kandidat resonansi masuk ke jumlah parsial.</li>
    <li>Perkirakan rasio $R_{N+1} / R_{\text{max}}$.</li>
    <li>Naikkan $N$ bila rasio tersebut masih di atas $1\%$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\omega_0 = 5, \omega = 2$, maka $\omega_0 / \omega = 2{,}5$. Wajib mengambil minimal $N = 3$ agar harmonik ke-3 ($6\,\text{rad/s}$) yang sangat dekat $\omega_0 = 5$ ikut terhitung sebelum memotong ekornya.</p>
  <ul>
    <li>Tentukan $N$ minimum yang aman untuk $\omega_0 = 10, \omega = 1{,}5$.</li>
    <li>Taksir galat relatif antara $k = 5$ dan $k = 7$ pada gelombang persegi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Estimasi deret asimtotik formal tidak diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan kendali kualitas numerik sebelum merangkum tabel tebakan (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu mengambil $N = 2$ tanpa memeriksa apakah $\omega_0 / \omega > 2$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel tebakan solusi khusus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun referensi kerja terpadu berupa pemetaan lengkap dari bentuk suku pemaksa $g(x)$ ke bentuk tebakan $y_p(x)$ beserta faktor modifikasi $x^s$.</p>

  <details>
  <summary><h3>A. Kolom keluarga fungsi pemaksa baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan setiap pemaksa keluarga UC ke dalam 6 kategori standar tabel tebakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinom $P_n(x)$.</li>
    <li>Eksponensial $K e^{\alpha x}$ dan $P_n(x)e^{\alpha x}$.</li>
    <li>Trigonometri $\cos\beta x, \sin\beta x$ dan kombinasi $P_n(x)e^{\alpha x}\cos\beta x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam kategori kanonik mencakup seluruh fungsi UC: (1) konstanta $K$, (2) polinom $P_n(x)$, (3) $K e^{\alpha x}$, (4) $P_n(x)e^{\alpha x}$, (5) $K_1\cos\beta x + K_2\sin\beta x$, dan (6) $P_n(x)e^{\alpha x}(K_1\cos\beta x + K_2\sin\beta x)$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara membaca kolom kiri tabel:</p>
  <ul>
    <li>Identifikasi eksponen $\alpha$ (bila tidak ada $e^{\alpha x}$, anggap $\alpha = 0$).</li>
    <li>Identifikasi frekuensi $\beta$ (bila tidak ada $\sin/\cos$, anggap $\beta = 0$).</li>
    <li>Identifikasi derajat tertinggi polinom $n$ di antara seluruh suku dengan $(\alpha, \beta)$ yang sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $g(x) = 4x^2 e^{-x}\sin 3x + 2e^{-x}\cos 3x$, parameternya adalah $\alpha = -1, \beta = 3$, dan derajat maksimum $n = 2$. Jadi ia masuk kategori (6) sebagai satu entri tunggal.</p>
  <ul>
    <li>Klasifikasikan pasangan $(\alpha, \beta, n)$ untuk 5 fungsi pemaksa berbeda.</li>
    <li>Ubah $g(x) = 3\cosh 2x$ menjadi bentuk kategori (3) memakai definisi eksponensial.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fungsi non-UC ($\ln x, \tan x, 1/x$) tidak masuk tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyeragamkan semua bentuk dari Bab 3–6 dalam satu sistem parameter $(\alpha, \beta, n)$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\cosh 2x$ tidak dapat masuk tabel padahal $\cosh 2x = \frac{1}{2}(e^{2x} + e^{-2x})$.</p>

  </details>

  <details>
  <summary><h3>B. Kolom tebakan dasar dan faktor pengali s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bentuk tebakan $y_p = x^s e^{\alpha x}[P_n^*(x)\cos\beta x + Q_n^*(x)\sin\beta x]$ langsung dari pasangan $(\alpha, \beta, n)$ dan akar karakteristik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan $s$ sebagai multiplisitas akar kompleks $r = \alpha + i\beta$ pada $P(r) = 0$.</li>
    <li>Menulis $P_n^*$ dan $Q_n^*$ sebagai polinom lengkap berderajat $n$.</li>
    <li>Penghapusan bagian sinus otomatis saat $\beta = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus induk tabel tebakan: bila $g(x)$ berparameter $(\alpha, \beta, n)$ dan $s \geq 0$ adalah multiplisitas $r = \alpha + i\beta$ sebagai akar persamaan karakteristik, maka $y_p(x) = x^s e^{\alpha x}\left[\sum_{j=0}^n A_j x^j \cos\beta x + \sum_{j=0}^n B_j x^j \sin\beta x\right]$ (hilangkan suku $\sin$ bila $\beta = 0$). <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengisian kolom kanan:</p>
  <ul>
    <li>Bentuk bilangan uji $r_{\text{uji}} = \alpha + i\beta$.</li>
    <li>Hitung berapa kali $r_{\text{uji}}$ muncul sebagai akar $P(r) = 0$; itulah nilai $s$.</li>
    <li>Masukkan $(s, \alpha, \beta, n)$ ke rumus induk.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y' + 4y = x e^{-2x}\cos 3x$: $r_{\text{uji}} = -2 + 3i$. Akar karakteristik adalah $r = -2, -2$ (tidak sama dengan $-2 + 3i$). Maka $s = 0$, sehingga $y_p = e^{-2x}[(Ax + B)\cos 3x + (Cx + D)\sin 3x]$.</p>
  <ul>
    <li>Tentukan $r_{\text{uji}}$, nilai $s$, dan bentuk $y_p$ untuk $y'' + 4y' + 13y = x e^{-2x}\cos 3x$.</li>
    <li>Bandingkan hasil dua contoh tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyelesaian sistem aljabar untuk koefisien $A_j, B_j$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan seluruh aturan Bab 2–8 cukup dalam satu rumus induk terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencocokkan hanya bagian real $\alpha = -2$ tanpa mengecek apakah $\beta = 3$ juga cocok dengan bagian imajiner akar.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian tabel untuk sepuluh pola soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu berlatih mengisi tabel tiga kolom (Pemaksa, Akar Uji &amp; $s$, Tebakan $y_p$) secara konsisten pada 10 variasi soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan kasus $s = 0, 1, 2$ dalam satu tabel kerja.</li>
    <li>Memasukkan kasus multi-blok yang perlu dipecah.</li>
    <li>Menggabungkan kasus identitas trigonometri seperti $\sin^2 x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kerja tiga kolom memisahkan tahap pemodelan tebakan dari tahap perhitungan turunan, sehingga meminimalkan kesalahan aljabar sejak awal. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format tabel kerja mandiri:</p>
  <ul>
    <li>Kolom 1: Pecah $g(x)$ per pasangan $(\alpha, \beta)$.</li>
    <li>Kolom 2: Tulis $r_{\text{uji}} = \alpha + i\beta$ dan $s$ hasil perbandingan dengan akar $P(r)$.</li>
    <li>Kolom 3: Tulis $y_p$ lengkap dengan simbol konstanta berbeda ($A, B, C, \dots$) untuk tiap suku.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris pada $y''' - y'' = 4x + 3e^x + 2\cos x$ (akar $r = 0, 0, 1$): blok $4x$ ($r_{\text{uji}}=0, s=2$) memberi $x^2(Ax+B)$; blok $3e^x$ ($r_{\text{uji}}=1, s=1$) memberi $Cxe^x$; blok $2\cos x$ ($r_{\text{uji}}=i, s=0$) memberi $D\cos x + E\sin x$.</p>
  <ul>
    <li>Lengkapi tabel 3 kolom untuk $y^{(4)} + 4y'' = 5x^2 + 6\sin 2x + e^{-x}$.</li>
    <li>Tentukan total konstanta tak tentu yang harus dicari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kunci lengkap koefisien dikerjakan pada latihan Bab 13 dan 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lembar kerja praktis dari rumus subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai huruf konstanta $A$ berulang untuk dua blok berbeda dalam satu persamaan.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi tabel dengan operator anihilator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa setiap baris tabel tebakan menggunakan metode operator anihilator sebagai uji silang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anihilator $(D - \alpha)^{n+1}$ untuk $\beta = 0$.</li>
    <li>Anihilator $[(D - \alpha)^2 + \beta^2]^{n+1}$ untuk $\beta \neq 0$.</li>
    <li>Orde anihilator harus sama dengan jumlah konstanta tak tentu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji silang validitas tebakan: jumlah konstanta tak tentu dalam suatu blok wajib sama dengan orde anihilator minimal blok tersebut. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji silang:</p>
  <ul>
    <li>Tulis anihilator terkecil $A_i(D)$ untuk blok $g_i$.</li>
    <li>Pastikan derajat $A_i(D)$ sama persis dengan banyaknya koefisien $A, B, \dots$ pada $y_{pi}$.</li>
    <li>Pastikan faktor bersama antara $A_i(D)$ dan $P(D)$ sesuai dengan $x^s$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada blok $x e^{-2x}\cos 3x$ ($n=1, \alpha=-2, \beta=3$), anihilatornya adalah $[(D + 2)^2 + 9]^2$ yang berorde $4$. Cocok dengan jumlah konstanta $A, B, C, D$ (4 buah) di subbab B.</p>
  <ul>
    <li>Lakukan uji silang anihilator untuk $g(x) = x^2 e^{3x}$ dan $g(x) = x^2\sin x$.</li>
    <li>Temukan konstanta hilang pada tebakan salah $y_p = (Ax + B)e^{3x}$ untuk $g = x^2 e^{3x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan ekspansi penuh operator $A(D)P(D)$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke dasar teori Bab 2.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung derajat $[(D - \alpha)^2 + \beta^2]^{n+1}$ sebagai $n + 1$ alih-alih $2(n + 1)$.</p>

  </details>

  <details>
  <summary><h3>E. Lembar acuan cepat sebelum ujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadatkan seluruh aturan tabel tebakan menjadi satu halaman ringkas tanpa ambiguitas untuk dipakai saat latihan soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta keputusan 3 langkah: cek UC $\to$ hitung $r_{\text{uji}}$ &amp; $s$ $\to$ tulis tebakan.</li>
    <li>Catatan khusus kasus $\cosh, \sinh, \sin^2, \cos^2$.</li>
    <li>Peringatan saat koefisien $b = 0$ vs $b \neq 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan satu halaman menekan waktu penentuan tebakan sekaligus menghilangkan kesalahan paling mahal di awal pengerjaan (salah bentuk $y_p$). <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan cek 10 detik:</p>
  <ul>
    <li>Pastikan $a, b, c$ konstan dan $g(x)$ dalam keluarga UC.</li>
    <li>Faktorkan $P(r) = 0$ terlebih dahulu — jangan pernah menulis $y_p$ sebelum tahu akar homogen.</li>
    <li>Terapkan rumus induk $(\alpha, \beta, n, s)$ dan pastikan tidak ada suku $y_p$ yang ada di $y_h$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji cepat 10 detik pada $y'' + 4y = 3\sinh 2x$: ubah $\sinh 2x = \frac{1}{2}(e^{2x} - e^{-2x})$. Akar homogen $\pm 2i$ tidak sama dengan $\pm 2$, jadi $s = 0$ dan $y_p = Ae^{2x} + Be^{-2x}$.</p>
  <ul>
    <li>Lakukan uji 10 detik pada $y'' - 4y = 3\sinh 2x$.</li>
    <li>Catat perbedaan hasil $s$ antara kedua soal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup kelompok referensi; bab berikutnya membedah kesalahan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Siap dipakai langsung sebagai panduan audit Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $y_p$ sebelum memfaktorkan persamaan karakteristik homogen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum koefisien tak tentu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara sistematis empat kesalahan paling sering pada metode koefisien tak tentu lengkap dengan gejala kegagalan dan protokol perbaikannya.</p>

  <details>
  <summary><h3>A. Lupa mengalikan faktor x saat terjadi resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala $0 = K$ ($K \neq 0$) saat substitusi dan segera memperbaikinya dengan pengali $x^s$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh pengerjaan gagal pada akar sederhana ($s = 1$) dan akar kembar ($s = 2$).</li>
    <li>Cara mendiagnosis mengapa semua variabel $A, B$ hilang saat substitusi.</li>
    <li>Prosedur koreksi tanpa mengulang perhitungan $y_h$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika semua koefisien tak tentu lenyap dari ruas kiri setelah substitusi (menghasilkan pernyataan mustahil seperti $0 = 5$), itu merupakan tanda pasti bahwa $s$ terlalu kecil. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbaikan:</p>
  <ul>
    <li>Hentikan substitusi dan periksa kembali akar karakteristik $P(r) = 0$.</li>
    <li>Naikkan pangkat pengali $x^s$ sebesar $1$.</li>
    <li>Ulangi substitusi hingga seluruh koefisien tak tentu dapat ditentukan secara unik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 4y = 6e^{2x}$, tebakan salah $y_p = Ae^{2x}$ menghasilkan $(4A - 4A)e^{2x} = 0 = 6e^{2x}$ (mustahil!). Karena $r = 2$ akar sederhana, naikkan $s$ ke $1$: $y_p = Axe^{2x}$ memberi $4Ae^{2x} = 6e^{2x} \implies A = \frac{3}{2}$, jadi $y_p = \frac{3}{2}xe^{2x}$.</p>
  <ul>
    <li>Temukan letak kesalahan pada tebakan $y_p = Axe^x$ untuk $y'' - 2y' + y = 4e^x$ dan perbaiki.</li>
    <li>Uji residu jawaban koreksi Anda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas galat aritmetika biasa seperti salah tambah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengevaluasi penerapan Bab 2.B dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah konstanta sembarang atau memodifikasi ruas kanan saat mendapati $0 = 6$.</p>

  </details>

  <details>
  <summary><h3>B. Salah memilih bentuk tebakan tidak lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi suku yang hilang (seperti konstanta pada polinom atau pasangan $\sin/\cos$) dari kontradiksi antar-persamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan suku derajat rendah pada pemaksa polinom.</li>
    <li>Menghilangkan $\cos\beta x$ saat $g(x) = \sin\beta x$ dan $b \neq 0$.</li>
    <li>Menulis $P_n(x)e^{\alpha x}$ tanpa melengkapi derajat polinomnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebakan yang kurang lengkap menimbulkan sistem persamaan <em>overdetermined</em> (jumlah persamaan melebihi jumlah variabel) yang tidak memiliki solusi. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mendiagnosis suku hilang:</p>
  <ul>
    <li>Bandingkan himpunan fungsi basis yang muncul di $L[y_p]$ dengan yang muncul di $y_p$.</li>
    <li>Jika $L[y_p]$ memunculkan fungsi basis baru yang belum ada di $y_p$, tambahkan fungsi tersebut dengan koefisien baru.</li>
    <li>Ulangi pencocokan koefisien.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + y' = x$, tebakan $y_p = Ax$ memberi $A = x$ (inkonsisten karena suku $x$ hilang!). Penambahan derajat $x^2$ (karena $s=1$) menjadi $y_p = Ax^2 + Bx$ memberi $2Ax + (2A + B) = x \implies A = \frac{1}{2}, B = -1$.</p>
  <ul>
    <li>Perbaiki tebakan salah $y_p = A\cos 3x$ pada $y'' + 2y' + y = \cos 3x$.</li>
    <li>Perbaiki tebakan $y_p = Ax^2 e^x$ pada $y'' + y = x^2 e^x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan metode alternatif variasi parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi audit langsung atas penguasaan Bab 3–6 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang suku $A$ atau $B$ secara sembarangan ketika melihat ruas kanan hanya punya satu suku.</p>

  </details>

  <details>
  <summary><h3>C. Lupa menambahkan solusi homogen sebelum syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi solusi MNA yang diperoleh dengan menerapkan syarat awal hanya pada $y_p$ atau hanya pada $y_h$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan dua hasil salah vs satu hasil benar pada soal MNA.</li>
    <li>Mengapa $y_p(0)$ hampir tidak pernah bernilai $0$.</li>
    <li>Dampak kesalahan terhadap amplitudo transien awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta $C_1, C_2$ dalam solusi homogen hanya boleh dihitung dari persamaan total $y(x) = y_h(x) + y_p(x)$ agar $y(x_0) = y_0$ dan $y'(x_0) = y_1$ terpenuhi. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit MNA:</p>
  <ul>
    <li>Substitusikan $x = x_0$ ke jawaban akhir $y(x)$ dan periksa apakah sama dengan $y_0$.</li>
    <li>Turunkan jawaban akhir dan periksa apakah $y'(x_0) = y_1$.</li>
    <li>Jika salah satu gagal padahal $L[y_p] = g(x)$ benar, hitung ulang $C_1, C_2$ dari $y_h + y_p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y = 8$ dengan $y(0) = 0, y'(0) = 0$: $y_h = C_1\cos 2x + C_2\sin 2x$, $y_p = 2$. Cara salah: mencari $C_1, C_2$ dari $y_h$ memberi $y = 2$ (gagal: $y(0)=2 \neq 0$!). Cara benar: $y(0) = C_1 + 2 = 0 \implies C_1 = -2, C_2 = 0$, sehingga $y = 2 - 2\cos 2x$.</p>
  <ul>
    <li>Audit dan perbaiki klaim $y = e^x + e^{2x} + 3x + \frac{9}{2}$ untuk $y'' - 3y' + 2y = 6x, y(0) = 2, y'(0) = 3$.</li>
    <li>Verifikasi ulang $y(0), y'(0)$, dan persamaan diferensialnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus masalah nilai awal orde dua dan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan kembali disiplin kerja Bab 1.B dan Bab 2.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi khusus $y_p$ sudah otomatis memenuhi syarat awal nol.</p>

  </details>

  <details>
  <summary><h3>D. Protokol perbaikan langkah demi langkah saat macet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan daftar alir 4 tahap untuk menyelamatkan pengerjaan ketika hasil substitusi buntu atau residu tidak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kelinieran dan konstanta koefisien.</li>
    <li>Cek pemfaktoran ulang polinomial karakteristik.</li>
    <li>Cek diferensiasi ulang $y_p'$ dan $y_p''$ baris per baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kebuntuan dalam koefisien tak tentu pasti berasal dari salah satu dari empat sumber: (1) metode tidak berlaku, (2) akar $y_h$ salah, (3) $s$ atau bentuk tebakan salah, atau (4) salah hitung turunan/tanda. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol penyelamatan 4 langkah:</p>
  <ul>
    <li>Pastikan $a, b, c$ konstan dan $g(x)$ dalam keluarga UC.</li>
    <li>Substitusikan akar $r_i$ ke $P(r) = 0$ untuk memastikan tidak salah tanda akar.</li>
    <li>Uji apakah ada suku $y_p$ yang merupakan kelipatan basis $y_h$.</li>
    <li>Turunkan ulang $y_p$ secara perlahan dan uji di satu titik numerik ($x = 0$ atau $x = 1$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seseorang mengerjakan $y'' - y = \frac{1}{x}$ dan terus gagal mencari tebakan, langkah (1) langsung menghentikan upaya dan mengarahkan ke metode variasi parameter (Buku 05).</p>
  <ul>
    <li>Gunakan protokol 4 langkah untuk memperbaiki 3 pengerjaan keliru yang berbeda.</li>
    <li>Catat sumber kesalahan terbanyak Anda sendiri.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbaikan skrip numerik komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan perbaikan dari subbab A, B, dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus seluruh pekerjaan padahal hanya salah satu tanda minus pada turunan $\cos$.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pra-kumpul bebas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan audit mandiri 5 butir untuk setiap jawaban akhir persamaan tak homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y = y_h + y_p$ dengan tepat $n$ konstanta sembarang.</li>
    <li>Jumlah suku bebas linier di $y_h$ sama dengan orde $n$.</li>
    <li>Uji residu $L[y_p] - g(x) \equiv 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan jawaban hanya dinyatakan tuntas apabila lulus seluruh 5 butir: orde/jumlah konstanta tepat, $L[y_h] = 0$, $L[y_p] = g(x)$, syarat awal terpenuhi (bila ada), dan satuan/notasi konsisten. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan audit akhir:</p>
  <ul>
    <li>Hitung banyak konstanta bebas ($C_1, \dots, C_n$): harus tepat sama dengan orde persamaan.</li>
    <li>Uji satu nilai numerik ke dalam $L[y] = g(x)$.</li>
    <li>Pastikan syarat awal $y(x_0), y'(x_0)$ cocok.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jawaban $y = C_1 e^x + C_2 e^{2x} + 3x + \frac{9}{2}$: (1) 2 konstanta (orde 2, lolos); (2) $e^x, e^{2x}$ memenuhi $r^2 - 3r + 2 = 0$; (3) $L[3x + 4{,}5] = -9 + 6x + 9 = 6x$ (lolos); (4) tidak ada syarat awal; (5) notasi $x, y$ konsisten.</p>
  <ul>
    <li>Lakukan audit 5 butir pada hasil pengerjaan Bab 3.A dan Bab 4.B.</li>
    <li>Tuliskan satu catatan peringatan pribadi yang paling penting.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup kelompok teori; Bab 13–14 murni latihan berjenjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kualitas sebelum masuk ke bank latihan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah memperoleh angka $A, B, C$ tanpa pernah memasukkannya kembali ke persamaan awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan pemaksa polinom</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan bank latihan terstruktur khusus pemaksa polinom dan kombinasinya pada persamaan orde dua, orde tiga, serta campuran dengan akar nol bermultiplisitas.</p>

  <details>
  <summary><h3>A. Latihan orde dua dengan c tak nol dan c nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan soal polinom derajat 1–3 pada persamaan orde dua baik kasus $s = 0$ maupun $s = 1, 2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi $c \neq 0$ (solusi polinom derajat sama).</li>
    <li>Variasi $c = 0, b \neq 0$ (naik 1 derajat).</li>
    <li>Variasi $c = b = 0$ (integrasi langsung).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan soal orde dua melatih transisi mulus antara sistem eliminasi mundur ($c \neq 0$) dan integrasi berulang ($c = 0$). <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pengerjaan:</p>
  <ul>
    <li>Tentukan $y_h$ dan nilai $s$ terlebih dahulu.</li>
    <li>Susun sistem koefisien mulai dari pangkat $x$ tertinggi.</li>
    <li>Verifikasi tiap jawaban akhir di $x = 0$ dan $x = 1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: $y'' + 2y' = x^2$. Diperoleh $y_h = C_1 + C_2 e^{-2x}$ dan $y_p = \frac{1}{6}x^3 - \frac{1}{4}x^2 + \frac{1}{4}x$ (terverifikasi substitusi langsung). Solusi umum: $y = C_1 + C_2 e^{-2x} + \frac{1}{6}x^3 - \frac{1}{4}x^2 + \frac{1}{4}x$.</p>
  <ul>
    <li>Selesaikan $y'' - 4y' + 4y = 8x^2 + 4x$.</li>
    <li>Selesaikan $y'' + 5y' = 10x + 3$.</li>
    <li>Selesaikan $y'' = 6x^2 - 2x + 1$ dengan $y(0) = 1, y'(0) = 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada polinom murni tanpa eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 secara menyeluruh dalam latihan aktif.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghapus suku konstanta dari $y_p$ (karena sudah diserap $C_1$ pada $y_h$) saat $c = 0$.</p>

  </details>

  <details>
  <summary><h3>B. Latihan orde tiga berpemaksa polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan koefisien tak tentu pada persamaan orde tiga termasuk kasus akar nol ganda ($a_0 = a_1 = 0$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari tiga akar karakteristik.</li>
    <li>Menentukan derajat efektif $n + s$ untuk $s \in \{0, 1, 2, 3\}$.</li>
    <li>Menyusun persamaan koefisien dari $y''', y'', y', y$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan orde tiga $a_3 y''' + a_2 y'' + a_1 y' + a_0 y = P_n(x)$, nilai $s$ ditentukan oleh jumlah koefisien nol berturut-turut dari ujung kanan ($a_0, a_1, a_2$). <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian:</p>
  <ul>
    <li>Faktorkan polinomial karakteristik berderajat 3.</li>
    <li>Tentukan $s$ dari kemunculan akar $r = 0$.</li>
    <li>Hitung koefisien mulai dari pangkat tertinggi ke terendah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: $y''' + y' = 3x^2 + 6$. Akar $r = 0, \pm i$ ($s = 1$). Tebakan $y_p = Ax^3 + Bx^2 + Cx$. Didapat $A = 1, B = 0, C = 0$, sehingga $y_p = x^3$. Uji: $(x^3)''' + (x^3)' = 6 + 3x^2$ (cocok!).</p>
  <ul>
    <li>Selesaikan $y''' - y'' = 12x + 4$.</li>
    <li>Cari $y_p$ untuk $y''' + 2y'' - y' - 2y = 4x - 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Persamaan orde empat polinom tidak diulang karena pola identik.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3 dengan Bab 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung turunan ketiga $y'''$ pada suku $Ax^3$ (menulis $3A$ alih-alih $6A$).</p>

  </details>

  <details>
  <summary><h3>C. Latihan campuran polinom dan eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan yang ruas kanannya berupa jumlah atau hasil kali polinom dan eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah penjumlahan menjadi submasalah.</li>
    <li>Menggunakan pergeseran eksponensial untuk perkalian $P_n(x)e^{\alpha x}$.</li>
    <li>Menjaga ketelitian tanda pada akar negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi polinom-eksponensial menguji kemampuan memilih kapan harus memecah blok (jumlah) dan kapan memakai pergeseran $D \to D + \alpha$ (hasil kali). <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah efisien:</p>
  <ul>
    <li>Pisahkan blok $\alpha = 0$ dari blok $\alpha \neq 0$.</li>
    <li>Selesaikan blok polinom dengan Bab 3, blok eksponensial dengan Bab 4.D.</li>
    <li>Gabungkan dengan $y_h$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' - 4y' + 3y = 6x + 12e^{5x}$: blok 1 memberi $y_{p1} = 2x + \frac{8}{3}$ (karena $-4(2) + 3(2x+\frac{8}{3}) = 6x$); blok 2 memberi $y_{p2} = \frac{3}{2}e^{5x}$.</p>
  <ul>
    <li>Selesaikan $y'' - 2y' + y = x^2 + 3e^x$.</li>
    <li>Selesaikan $y'' - 4y = 4x + 8xe^{2x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kombinasi harmonik dilatih di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi latihan dari polinom murni menuju pemaksa majemuk.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa blok $x^2$ dan blok $xe^{2x}$ memiliki nilai $s$ masing-masing.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan kunci langkah demi langkah polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan seluruh alur pengerjaannya dengan kunci beranotasi agar menemukan celah kesalahan aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci lengkap beserta residu nol.</li>
    <li>Penjelasan pilihan $s$ pada tiap soal.</li>
    <li>Alternatif cara cepat (pergeseran atau integrasi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan beranotasi menyoroti titik keputusan kritis: penentuan $s$, penyusunan sistem koefisien, dan uji titik akhir. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara memakai pembahasan:</p>
  <ul>
    <li>Kerjakan minimal satu soal hingga tuntas sebelum melihat kunci.</li>
    <li>Cocokkan bentuk tebakan dulu, baru cocokkan angka koefisien.</li>
    <li>Catat baris pertama tempat pengerjaan Anda berbeda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal latihan $y'' - 4y = x^2$, kunci: $y_p = -\frac{1}{4}x^2 - \frac{1}{8}$. Uji balik: $y_p'' - 4y_p = -\frac{1}{2} - 4(-\frac{1}{4}x^2 - \frac{1}{8}) = -\frac{1}{2} + x^2 + \frac{1}{2} = x^2$.</p>
  <ul>
    <li>Periksa kembali jawaban soal A–C Anda terhadap uji residu.</li>
    <li>Bandingkan waktu kerja memakai tabel koefisien vs substitusi langsung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan latihan mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi umpan balik langsung atas soal A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin kunci tanpa mencoba mendeteksi mengapa baris sendiri berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menebak derajat dan jumlah konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan derajat efektif $n + s$ dan banyak konstanta untuk 6 soal polinom dalam waktu singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menebak tanpa menghitung koefisien.</li>
    <li>Menguji kepekaan terhadap $c = 0$ dan $b = 0$.</li>
    <li>Membangun kecepatan seleksi bentuk $y_p$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan mengidentifikasi $(n, s)$ menentukan efisiensi waktu saat menghadapi soal ujian atau pemodelan nyata. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan latihan cepat:</p>
  <ul>
    <li>Tutup semua catatan, beri waktu 15 detik per soal.</li>
    <li>Tulis hanya $(s, \text{bentuk } y_p, \text{banyak konstanta})$.</li>
    <li>Cocokkan setelah semua 6 soal selesai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y''' + 4y'' = 5x^2 - 1$: $r = 0, 0, -4 \implies s = 2$. Derajat efektif $2 + 2 = 4$, bentuk $y_p = x^2(Ax^2 + Bx + C)$, banyak konstanta = $3$.</p>
  <ul>
    <li>Tentukan $(s, y_p, m)$ untuk $y'' + y = x^4$, $y'' + 3y' = x^3$, $y^{(4)} = x$, dan $y''' + y' = x^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus pemaksa polinom.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih refleks identifikasi dari Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jumlah konstanta sama dengan derajat efektif $n + s$ padahal suku berderajat $< s$ sudah diserap $y_h$.</p>

  </details>

  <details>
  <summary><h3>F. Uji titik resonansi akar nol ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketika $c = b = 0$ (atau $a_0 = a_1 = 0$) dan membuktikan dengan substitusi mengapa $s = 1$ gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian kegagalan tebakan $s = 1$.</li>
    <li>Kontras antara integrasi langsung dan koefisien tak tentu.</li>
    <li>Interpretasi gerak benda dipercepat/balok lentur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $r = 0$ memiliki multiplisitas $2$, fungsi $1$ dan $x$ sama-sama berada di $y_h$, sehingga setiap suku polinom $y_p$ wajib dimulai minimal dari $x^2$. <em>Rujukan: (Tenenbaum &amp; Pollard, 1985).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji:</p>
  <ul>
    <li>Substitusikan $1$ dan $x$ ke ruas kiri $L[y]$; keduanya harus memberi $0$.</li>
    <li>Kalikan polinom lengkap dengan $x^2$.</li>
    <li>Selesaikan koefisien dan uji balik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' = 6x$, tebakan $y_p = x(Ax + B) = Ax^2 + Bx$ hanya menghasilkan $2A = 6x$ (mustahil!). Dengan $s = 2$: $y_p = x^2(Ax + B) = Ax^3 + Bx^2$ memberi $6Ax + 2B = 6x \implies A = 1, B = 0$, yakni $y_p = x^3$.</p>
  <ul>
    <li>Buktikan kegagalan $s = 1$ pada $y''' + y'' = 12x$ dan selesaikan dengan $s = 2$.</li>
    <li>Verifikasi hasil dengan integrasi langsung dua kali.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 sebelum masuk latihan harmonik Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci pemahaman kasus batas polinom.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa meski $B = 0$ pada $y_p = x^3$, suku $Bx^2$ tetap wajib ditulis dulu pada tebakan umum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan pemaksa harmonik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan latihan intensif pada pemaksa sinus dan kosinus, baik tanpa resonansi ($b > 0$ maupun $\omega \neq \omega_0$) maupun dengan resonansi murni ($b = 0, \omega = \omega_0$).</p>

  <details>
  <summary><h3>A. Latihan harmonik tanpa resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung solusi khusus dan bentuk amplitudo-fase $R\cos(\omega t - \delta)$ untuk sistem teredam maupun tak teredam non-resonansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyelesaikan dengan metode sistem $2\times 2$ maupun metode Euler kompleks.</li>
    <li>Konversi ke amplitudo-fase dengan kuadran $\delta$ benar.</li>
    <li>Uji residu pada dua titik ($t = 0, \pi/(2\omega)$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tanpa resonansi membiasakan perhitungan sudut fase $\delta$ dan amplitudo $R$ secara cepat dan akurat. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur latihan:</p>
  <ul>
    <li>Pastikan $s = 0$ (baik karena $b > 0$ atau $\omega \neq \omega_0$).</li>
    <li>Cari $A, B$ menggunakan metode Euler (Bab 5.B).</li>
    <li>Hitung $R = \sqrt{A^2 + B^2}$ dan $\delta$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 2y' + 5y = 10\sin t$: $y_p = -\cos t + 2\sin t$ (terverifikasi substitusi langsung). Amplitudo $R = \sqrt{5} \approx 2{,}236$, sudut fase $\delta = \pi + \arctan(-2) \approx 2{,}034\,\text{rad}$ (kuadran II).</p>
  <ul>
    <li>Selesaikan $y'' + 4y' + 13y = 26\cos 2t$ dan tentukan $R, \delta$.</li>
    <li>Selesaikan $y'' + 9y = 15\sin 2t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Resonansi murni dikerjakan pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih secara langsung Bab 5.A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\delta = \arctan(B/A)$ ketika $A < 0$, sehingga sudut fase meleset $\pi$ radian.</p>

  </details>

  <details>
  <summary><h3>B. Latihan harmonik dengan resonansi murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari $y_p$ dan selubung amplitudo linier untuk persamaan $y'' + \omega_0^2 y = f_0\cos\omega_0 t$ dan $f_0\sin\omega_0 t$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran fase $90^\circ$ antara pemaksa dan respon resonansi.</li>
    <li>Menuliskan solusi MNA lengkap $y = C_1\cos\omega_0 t + C_2\sin\omega_0 t + y_p$.</li>
    <li>Menentukan kapan $|y(t)|$ melampaui ambang batas tertentu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi murni, pemaksa $\cos\omega_0 t$ menghasilkan $t\sin\omega_0 t$ positif, sedangkan pemaksa $\sin\omega_0 t$ menghasilkan $-t\cos\omega_0 t$ negatif. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengerjaan:</p>
  <ul>
    <li>Pastikan $b = 0$ dan $\omega = \omega_0$.</li>
    <li>Gunakan $y_p = \frac{f_0}{2\omega_0} t\sin\omega_0 t$ (untuk $\cos$) atau $-\frac{f_0}{2\omega_0} t\cos\omega_0 t$ (untuk $\sin$).</li>
    <li>Terapkan syarat awal pada $y_h + y_p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 16y = 8\cos 4t$ dengan $y(0) = 1, y'(0) = 0$: $y_p = t\sin 4t$ (terverifikasi substitusi langsung). Solusi umum $y = C_1\cos 4t + C_2\sin 4t + t\sin 4t$. Dari syarat awal: $C_1 = 1, C_2 = 0$, jadi $y = \cos 4t + t\sin 4t$.</p>
  <ul>
    <li>Selesaikan MNA $y'' + 9y = 6\sin 3t$ dengan $y(0) = 0, y'(0) = 0$.</li>
    <li>Perkirakan waktu $t$ saat amplitudo mencapai $15$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Redaman kecil di sekitar resonansi dibahas di Bab 15–16.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih secara langsung Bab 7.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif saat menurunkan $\cos\omega_0 t$, sehingga salah tanda pada solusi resonansi $\sin\omega_0 t$.</p>

  </details>

  <details>
  <summary><h3>C. Latihan campuran harmonik dan identitas trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melinierkan pangkat/perkalian trigonometri lebih dulu sebelum menyelesaikan masing-masing blok frekuensinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah $\cos^2, \sin^2, \sin\alpha t\cos\beta t$ ke bentuk linier.</li>
    <li>Memisahkan blok DC, blok non-resonansi, dan blok resonansi.</li>
    <li>Menguji balik seluruh hasil pada $t = 0$ dan $t = \pi/4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas produk-ke-jumlah $\sin A \cos B = \frac{1}{2}[\sin(A+B) + \sin(A-B)]$ wajib diterapkan sebelum menerapkan metode koefisien tak tentu. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian:</p>
  <ul>
    <li>Uraikan bentuk perkalian/pangkat ke jumlah sinus/kosinus linier.</li>
    <li>Tandai frekuensi tiap suku dan bandingkan dengan $\omega_0$.</li>
    <li>Selesaikan tiap blok dengan superposisi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 9y = 4\sin t \cos 2t$, uraikan menjadi $2\sin 3t - 2\sin t$. Suku $2\sin 3t$ beresonansi ($y_{p1} = -\frac{1}{3}t\cos 3t$); suku $-2\sin t$ tidak beresonansi ($y_{p2} = -\frac{1}{4}\sin t$).</p>
  <ul>
    <li>Selesaikan $y'' + 4y = 8\cos^2 t$.</li>
    <li>Selesaikan $y'' + 25y = 6\sin 2t \sin 3t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Deret Fourier tak hingga dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kemampuan Bab 7.E dalam variasi latihan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menebak $y_p = A\sin t \cos 2t$ tanpa menyadari produknya membangkitkan dua frekuensi berbeda ($1$ dan $3$).</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap kesalahan tanda dan fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit solusi harmonik sendiri dengan fokus pada tanda minus turunan trigonometri dan kuadran sudut fase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi pada $t = 0$ dan $t = \pi / (2\omega)$.</li>
    <li>Deteksi apakah $y_p$ tertinggal fase dari pemaksa ($\delta \in (0,\pi)$).</li>
    <li>Checklist substitusi kompleks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y'' + 2\gamma y' + \omega_0^2 y = f_0\cos\omega t$, dua titik uji $t = 0$ dan $t = \pi/(2\omega)$ cukup untuk mengunci kebenaran kedua konstanta $A$ dan $B$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji dua titik:</p>
  <ul>
    <li>Masukkan $t = 0$: $\cos 0 = 1, \sin 0 = 0$, sehingga hanya suku $A$ (dan turunan $B$) yang tersisa.</li>
    <li>Masukkan $t = \pi/(2\omega)$: hanya suku $B$ (dan turunan $A$) yang tersisa.</li>
    <li>Pastikan kedua evaluasi sama persis dengan $g(t)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y_p = -\cos t + 2\sin t$ untuk $y'' + 2y' + 5y = 10\sin t$: di $t = 0$, $y_p = -1, y_p' = 2, y_p'' = 1 \implies 1 + 4 - 5 = 0 = 10\sin 0$. Di $t = \pi/2$, $y_p = 2, y_p' = 1, y_p'' = -2 \implies -2 + 2 + 10 = 10 = 10\sin(\pi/2)$.</p>
  <ul>
    <li>Lakukan uji dua titik pada hasil soal A–C.</li>
    <li>Perbaiki tanda bila ada satu titik yang meleset.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus pemaksa frekuensi tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi jaring pengaman akurasi sebelum masuk ke soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan $\sin(\pi/2)$ atau lupa mengalikan faktor $\omega$ saat menurunkan $\cos\omega t$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat klasifikasi layangan vs resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan apakah sistem tak teredam akan mengalami layangan terbatas atau resonansi tak terbatas berdasarkan perbandingan $\omega$ dan $\omega_0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat layangan: $b = 0$ dan $|\omega - \omega_0| / \omega_0$ kecil namun tak nol.</li>
    <li>Syarat resonansi: $b = 0$ dan $\omega = \omega_0$.</li>
    <li>Menghitung periode selubung layangan $T_{\text{beat}} = \frac{2\pi}{|\omega_0 - \omega|}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kecil $|\omega_0 - \omega| > 0$ menghasilkan osilasi layangan terbatas dengan puncak $\frac{2f_0}{|\omega_0^2 - \omega^2|}$, bukan pertumbuhan tak hingga. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi:</p>
  <ul>
    <li>Pastikan $b = 0$.</li>
    <li>Hitung selisih $|\omega_0 - \omega|$.</li>
    <li>Jika nol $\to$ resonansi linier $t$; jika kecil tak nol $\to$ layangan dengan periode $T_{\text{beat}} = 2\pi / |\omega_0 - \omega|$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 16y = 4\cos 3{,}8t$ ($y(0)=y'(0)=0$): $\omega_0 = 4, \omega = 3{,}8$. Terjadi layangan dengan $T_{\text{beat}} = \frac{2\pi}{0{,}2} = 10\pi \approx 31{,}4\,\text{s}$ dan amplitudo maksimum $\frac{8}{16 - 14{,}44} = \frac{8}{1{,}56} \approx 5{,}13$.</p>
  <ul>
    <li>Klasifikasikan dan hitung parameter $T_{\text{beat}}$ untuk $y'' + 25y = 5\cos 4{,}9t$.</li>
    <li>Bandingkan dengan $y'' + 25y = 5\cos 5t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum pemodelan cerita fisis Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani latihan aljabar dengan soal fisika Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut semua soal dengan $\omega \approx \omega_0$ sebagai resonansi tak terbatas meski $\omega \neq \omega_0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita getaran terpaksa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan narasi fisis sistem massa-pegas-peredam menjadi persamaan diferensial tak homogen lengkap dengan satuan SI, menyelesaikannya, lalu menafsirkan hasilnya.</p>

  <details>
  <summary><h3>A. Menerjemahkan soal cerita menjadi model massa-pegas-peredam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak parameter $m, c, k, F_0, \omega$ serta syarat awal $y(0), y'(0)$ dalam satuan SI konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Newton II: $my'' + cy' + ky = F(t)$.</li>
    <li>Menghitung $k$ dari berat $mg$ dan regangan statis $\Delta L$: $k = mg / \Delta L$.</li>
    <li>Konversi satuan (cm $\to$ m, rpm $\to$ rad/s).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model baku getaran terpaksa satu derajat kebebasan adalah $my'' + cy' + ky = F_0\cos\omega t$ dengan satuan SI: $m$ (kg), $c$ (N·s/m), $k$ (N/m), $F_0$ (N), $\omega$ (rad/s). <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemodelan:</p>
  <ul>
    <li>Konversi seluruh besaran ke satuan SI dasar (m, kg, s, N).</li>
    <li>Hitung $k = mg / \Delta L$ bila yang diketahui adalah perpanjangan statis (gunakan $g = 9{,}8\,\text{m/s}^2$).</li>
    <li>Ubah laju putar $f$ (Hz) atau $N$ (rpm) menjadi $\omega = 2\pi f = 2\pi N / 60$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Massa $m = 1\,\text{kg}$ dengan pegas $k = 10\,\text{N/m}$ dan peredam $c = 2\,\text{N}\cdot\text{s/m}$ didorong gaya $F(t) = 26\cos 3t\,\text{N}$ menghasilkan model $y'' + 2y' + 10y = 26\cos 3t$.</p>
  <ul>
    <li>Susun persamaan diferensial untuk massa $2\,\text{kg}$ yang meregangkan pegas $0{,}196\,\text{m}$, peredam $8\,\text{N}\cdot\text{s/m}$, dan gaya $10\sin 5t\,\text{N}$.</li>
    <li>Konversi putaran mesin $300\,\text{rpm}$ menjadi $\omega$ (rad/s).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian listrik RLC analog tidak dibahas mendalam di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh alat matematika Bab 1–14 ke konteks fisis.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan angka perpanjangan dalam cm atau putaran dalam rpm ke persamaan SI tanpa konversi.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan model getaran terpaksa lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bagian transien $y_h(t)$ dan bagian tunak $y_p(t)$ serta menentukan konstanta syarat awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan $y_h$ (akar $r = -\gamma \pm i\omega_d$) dari $y_p$.</li>
    <li>Menghitung amplitudo tunak $R$ dan fase $\delta$ dengan tepat.</li>
    <li>Menyusun solusi MNA lengkap $y(t) = y_h(t) + y_p(t)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi lengkap sistem massa-pegas-peredam teredam lemah adalah $y(t) = e^{-\gamma t}(C_1\cos\omega_d t + C_2\sin\omega_d t) + R\cos(\omega t - \delta)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian:</p>
  <ul>
    <li>Hitung $\gamma = c/(2m)$, $\omega_0 = \sqrt{k/m}$, dan $\omega_d = \sqrt{\omega_0^2 - \gamma^2}$.</li>
    <li>Selesaikan $y_p(t)$ memakai metode Euler (Bab 5.B).</li>
    <li>Substitusikan $y(0), y'(0)$ pada $y_h + y_p$ untuk memperoleh $C_1, C_2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model $y'' + 2y' + 10y = 26\cos 3t$: $\gamma = 1, \omega_d = 3$. Untuk $y_p$: $P(3i) = (10 - 9) + 6i = 1 + 6i$. Maka $y_p = \text{Re}\left(\frac{26}{1 + 6i}e^{3it}\right) = \frac{26}{37}(\cos 3t + 6\sin 3t)$, dengan amplitudo $R = \frac{26}{\sqrt{37}} \approx 4{,}274\,\text{m}$.</p>
  <ul>
    <li>Tentukan $C_1, C_2$ bila $y(0) = 0, y'(0) = 0$ pada model di atas.</li>
    <li>Bandingkan nilai $y(1)$ dengan $y_p(1)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model multi-derajat kebebasan (matriks) adalah milik Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan penyelesaian MNA Bab 2.E dengan interpretasi fisis subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membagi $F_0$ dengan $m$ pada $y_p$ setelah membagi persamaan dengan $m$.</p>

  </details>

  <details>
  <summary><h3>C. Menafsirkan solusi transien dan tunak secara fisis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu peluruhan transien ($t \approx 5/\gamma$) dan menjelaskan arti sudut fase $\delta / \omega$ sebagai keterlambatan waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta waktu peluruhan $\tau = 1/\gamma$.</li>
    <li>Setelah $t = 5\tau$, faktor $e^{-5} \approx 0{,}0067$ (kurang dari $1\%$).</li>
    <li>Jeda waktu antara puncak gaya dan puncak simpangan: $\Delta t = \delta / \omega$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu $\tau = 1/\gamma = 2m/c$ menyatakan lama waktu yang dibutuhkan amplitudo transien untuk menyusut hingga $e^{-1} \approx 36{,}8\%$ nilai awalnya. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah interpretasi fisis:</p>
  <ul>
    <li>Hitung $\tau = 2m / c$ dan waktu tunak praktis $t_s \approx 5\tau$.</li>
    <li>Hitung amplitudo tunak $R$ dan bandingkan dengan regangan statis $F_0 / k$.</li>
    <li>Hitung keterlambatan waktu $\Delta t = \delta / \omega$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model subbab B ($\gamma = 1, \omega = 3$): $\tau = 1\,\text{s}$, sehingga setelah $t \approx 5\,\text{s}$ bagian transien tinggal $0{,}67\%$ dan massa berosilasi tunak dengan amplitudo $4{,}274\,\text{m}$ (dibanding simpangan statis $2{,}6\,\text{m}$). Sudut fase $\delta = \arctan(6) \approx 1{,}406\,\text{rad}$ memberi jeda waktu $\Delta t \approx 0{,}469\,\text{s}$.</p>
  <ul>
    <li>Hitung waktu tunak praktis jika redaman $c$ digandakan menjadi $4\,\text{N}\cdot\text{s/m}$.</li>
    <li>Tentukan apakah rasio $R / (F_0/k)$ membesar atau mengecil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis getaran acak gempa berada di luar ruang lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan simbol matematika menjadi informasi praktis bagi perancang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y_p(t)$ baru mulai bekerja setelah transien selesai; keduanya hadir bersamaan sejak $t = 0$.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi dimensi dan batas ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi jawaban soal cerita dengan mengecek satuan tiap suku dan menguji limit $\omega \to 0$ serta $\omega \to \infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi $y_p$: $[F_0] / [k] = \text{N} / (\text{N/m}) = \text{m}$.</li>
    <li>Limit $\omega \to 0$ wajib kembali ke simpangan statis $F_0 / k$.</li>
    <li>Limit $\omega \to \infty$ wajib menuju $0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji konsistensi dimensi menjamin tidak ada koefisien $m, c,$ atau $k$ yang tertukar atau lupa dibagi saat menormalkan persamaan. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi 3 langkah:</p>
  <ul>
    <li>Cek satuan akhir $R$ adalah meter (atau rad untuk sudut).</li>
    <li>Masukkan $\omega = 0$ ke rumus $R(\omega)$: harus menghasilkan $F_0 / k$.</li>
    <li>Masukkan $\omega \to \infty$: harus menuju $0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R(\omega) = \frac{26}{\sqrt{(10 - \omega^2)^2 + 4\omega^2}}$: di $\omega = 0$, $R(0) = 26/10 = 2{,}6\,\text{m}$ (cocok dengan $F_0/k$). Satuan pembilang $\text{N/kg} = \text{m/s}^2$, satuan penyebut $\text{s}^{-2}$, hasil bagi = $\text{m}$.</p>
  <ul>
    <li>Uji dimensi dan limit ekstrem untuk rumus $R(\omega)$ pada soal latihan subbab A.</li>
    <li>Temukan kesalahan rumus bila seseorang menulis $R = F_0 / \sqrt{(k + m\omega^2)^2 + (c\omega)^2}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis dimensi Buckingham-Pi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian hasil aplikasi sebelum menaksir amplitudo resonansi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa tanda minus di antara $k$ dan $m\omega^2$, sehingga limit resonansi tidak muncul.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan alur pemodelan getaran terpaksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan penyelesaian soal cerita secara rapi dalam 4 blok: Model, Solusi, Verifikasi, dan Tafsiran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan asumsi linier dan redaman viskos.</li>
    <li>Menyertakan satuan pada seluruh hasil numerik akhir.</li>
    <li>Menyajikan rasio pembesaran terhadap simpangan statis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur laporan ringkas 4 blok memudahkan pemeriksaan ulang baik untuk tugas akademik maupun perhitungan teknik awal. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format 4 blok:</p>
  <ul>
    <li>Model: parameter SI dan persamaan $my'' + cy' + ky = F(t)$.</li>
    <li>Solusi: $y_h$, $y_p$, dan $y(t)$ lengkap.</li>
    <li>Verifikasi: residu nol, dimensi, dan limit $\omega \to 0$.</li>
    <li>Tafsiran: amplitudo tunak $R$, waktu tunak $5\tau$, dan fase $\delta$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kesimpulan singkat: 'Dengan redaman $c = 2\,\text{N}\cdot\text{s/m}$, simpangan tunak mencapai $4{,}27\,\text{m}$ ($1{,}64\times$ statis) setelah sekitar $5\,\text{s}$, tertinggal $0{,}47\,\text{s}$ di belakang gaya pemaksa.'</p>
  <ul>
    <li>Susun laporan 4 blok untuk model $2y'' + 4y' + 18y = 36\cos 3t$.</li>
    <li>Tambahkan rekomendasi apakah perlu menaikkan redaman.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum analisis faktor magnifikasi Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke perhitungan taksiran puncak Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada angka aljabar tanpa menyimpulkan makna fisis dan satuan akhirnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir amplitudo resonansi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan faktor magnifikasi dinamik tak berdimensi $M(u, \zeta)$ untuk menaksir secara cepat seberapa besar puncak amplitudo resonansi terhadap simpangan statis.</p>

  <details>
  <summary><h3>A. Faktor magnifikasi dinamik tak berdimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menormalisasi $R(\omega)$ menjadi $M(u, \zeta) = \frac{1}{\sqrt{(1 - u^2)^2 + (2\zeta u)^2}}$ dengan $u = \omega / \omega_0$ dan $\zeta = \frac{c}{2\sqrt{mk}}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian rasio frekuensi $u = \omega / \omega_0$.</li>
    <li>Pengertian rasio redaman $\zeta = \gamma / \omega_0$.</li>
    <li>Hubungan langsung $R(\omega) = y_{\text{st}} \cdot M(u, \zeta)$ dengan $y_{\text{st}} = F_0 / k$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor magnifikasi dinamik $M(u, \zeta) = \frac{R(\omega)}{F_0 / k} = \frac{1}{\sqrt{(1 - u^2)^2 + (2\zeta u)^2}}$ mengukur berapa kali lipat amplitudo dinamik melampaui simpangan statis. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah normalisasi:</p>
  <ul>
    <li>Hitung simpangan statis $y_{\text{st}} = F_0 / k$.</li>
    <li>Hitung $\omega_0 = \sqrt{k/m}$, $u = \omega / \omega_0$, dan $\zeta = c / (2\sqrt{mk})$.</li>
    <li>Hitung $M(u, \zeta)$ lalu kalikan dengan $y_{\text{st}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem $y'' + 2y' + 100y = 100\cos\omega t$: $y_{\text{st}} = 1$, $\omega_0 = 10$, $\zeta = 0{,}1$. Pada $u = 1$ ($\omega = 10$), $M(1, 0{,}1) = \frac{1}{2(0{,}1)} = 5$. Pada $u = 0{,}9$ tanpa redaman, $M(0{,}9, 0) = \frac{1}{1 - 0{,}81} \approx 5{,}263$.</p>
  <ul>
    <li>Hitung $M(u, \zeta)$ untuk $\zeta = 0{,}05$ pada $u = 0{,}5, 0{,}9, 1{,}0, 1{,}5, 2{,}0$.</li>
    <li>Taksir $R(\omega)$ bila $y_{\text{st}} = 2\,\text{mm}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pemaksa harmonik tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Membuat hasil Bab 5.D dan Bab 9 menjadi universal lintas sistem.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktor $M$ memiliki satuan meter; $M$ murni tak berdimensi.</p>

  </details>

  <details>
  <summary><h3>B. Taksiran puncak maksimum dan aproksimasi Q-factor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung puncak eksak $M_{\text{max}} = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}$ dan membandingkannya dengan aproksimasi cepat $Q = \frac{1}{2\zeta}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $\zeta < 1/\sqrt{2}$ agar $M_{\text{max}}$ eksis.</li>
    <li>Faktor kualitas $Q = \frac{1}{2\zeta}$ sebagai taksiran di $u = 1$.</li>
    <li>Kesalahan aproksimasi $Q$ sangat kecil ($< 1\%$) bila $\zeta \leq 0{,}1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Puncak global faktor magnifikasi terjadi di $u_r = \sqrt{1 - 2\zeta^2}$ dengan nilai eksak $M_{\text{max}} = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}$. Untuk redaman kecil ($\zeta \leq 0{,}1$), $M_{\text{max}} \approx Q = \frac{1}{2\zeta}$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menaksir puncak:</p>
  <ul>
    <li>Hitung $\zeta$.</li>
    <li>Bila $\zeta \leq 0{,}1$, gunakan taksiran cepat $M_{\text{max}} \approx 1 / (2\zeta)$.</li>
    <li>Bila $0{,}1 < \zeta < 0{,}7071$, gunakan rumus eksak $\frac{1}{2\zeta\sqrt{1 - \zeta^2}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\zeta = 0{,}1$, rumus eksak memberi $M_{\text{max}} = \frac{1}{0{,}2\sqrt{0{,}99}} \approx 5{,}0252$, sedangkan $Q = \frac{1}{0{,}2} = 5{,}0000$ (galat hanya $0{,}5\%$!). Pada $\zeta = 0{,}01$, $M_{\text{max}} \approx 50{,}0025$ vs $Q = 50$.</p>
  <ul>
    <li>Bandingkan $M_{\text{max}}$ eksak dan $Q$ pada $\zeta = 0{,}05$, $\zeta = 0{,}2$, dan $\zeta = 0{,}5$.</li>
    <li>Tentukan nilai $\zeta$ tempat galat aproksimasi mencapai $5\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Definisi $Q$ pada sistem elektromagnetik optik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan turunan frekuensi kritis Bab 9.A menjadi alat taksir kilat.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi $Q = 1/(2\zeta)$ pada $\zeta = 0{,}6$ di mana galatnya melebihi $20\%$.</p>

  </details>

  <details>
  <summary><h3>C. Lebar pita resonansi setengah-daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan lebar zona bahaya frekuensi $\Delta u = u_2 - u_1 \approx 2\zeta$ di mana respon masih di atas $M_{\text{max}} / \sqrt{2}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik setengah-daya berada pada $M = M_{\text{max}} / \sqrt{2}$ (energi setengah puncak).</li>
    <li>Hubungan $\Delta u \approx 2\zeta = 1 / Q$.</li>
    <li>Makna: redaman makin kecil berarti puncak makin tinggi namun pita makin sempit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada redaman kecil, dua frekuensi setengah-daya $u_1, u_2$ mengapit $u = 1$ secara hampir simetris di $u_{1,2} \approx 1 \pm \zeta$, sehingga lebar pita relatif adalah $\Delta u = u_2 - u_1 \approx 2\zeta$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menandai pita bahaya:</p>
  <ul>
    <li>Hitung $\omega_0$ dan $\zeta$.</li>
    <li>Tentukan batas pita bahaya $[\omega_0(1 - \zeta), \omega_0(1 + \zeta)]$.</li>
    <li>Gunakan rentang tersebut sebagai zona larangan operasi konstan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\omega_0 = 10\,\text{rad/s}$ dan $\zeta = 0{,}05$, puncak mencapai $M \approx 10$, dan pita setengah-daya ($M \geq 7{,}07$) membentang dari $9{,}5$ hingga $10{,}5\,\text{rad/s}$.</p>
  <ul>
    <li>Tentukan rentang pita setengah-daya untuk $\omega_0 = 20\,\text{rad/s}$ dan $\zeta = 0{,}02$.</li>
    <li>Jelaskan mengapa struktur beredaman sangat rendah sangat sensitif terhadap ketidakpastian $\omega_0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Desain filter bandpass listrik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tinggi puncak (subbab B) dengan lebar puncak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahaya resonansi hanya terjadi pada satu titik eksak $\omega = \omega_0$.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan taksiran redaman nol vs redaman kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan rumus tak teredam $M = 1/|1 - u^2|$ cukup akurat dan kapan wajib memakai redaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di luar pita ($|u - 1| \gg 2\zeta$), pengaruh redaman sangat kecil.</li>
    <li>Di dalam pita ($|u - 1| \leq 2\zeta$), rumus tak teredam memberi lonjakan palsu menuju $\infty$.</li>
    <li>Aturan praktis galat $< 5\%$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $|1 - u^2| \gg 2\zeta u$, rumus sederhana tak teredam $M \approx \frac{1}{|1 - u^2|}$ memberikan aproksimasi yang sangat baik. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menguji kelayakan abaikan redaman:</p>
  <ul>
    <li>Hitung rasio suku redaman terhadap suku kekakuan-inersia: $\frac{2\zeta u}{|1 - u^2|}$.</li>
    <li>Jika rasio ini $< 0{,}3$, pengabaian redaman hanya mengubah $M$ kurang dari $4{,}5\%$.</li>
    <li>Jika lebih besar, wajib sertakan suku $(2\zeta u)^2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\zeta = 0{,}05$ di $u = 0{,}5$: $|1 - u^2| = 0{,}75$, $2\zeta u = 0{,}05$. Rumus tak teredam memberi $M = 1{,}3333$, sedangkan rumus eksak memberi $1{,}3304$ (selisih hanya $0{,}22\%$!). Di $u = 0{,}95$, perbedaannya menjadi sangat besar ($10{,}26$ vs $7{,}34$).</p>
  <ul>
    <li>Hitung selisih persen rumus tak teredam vs eksak untuk $\zeta = 0{,}05$ di $u = 0{,}8$ dan $u = 1{,}2$.</li>
    <li>Tulis batasan kapan rumus tak teredam boleh dipakai.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukan membahas estimasi parameter eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu menyederhanakan hitungan cepat di lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai rumus tak teredam di $u = 0{,}98$ saat $\zeta = 0{,}05$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menaksir cepat tanpa kalkulator kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir orde besaran $R(\omega)$ pada 4 titik strategis ($u = 0, 1, 2, \omega_r$) dalam hitungan detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$u = 0 \implies M = 1$.</li>
    <li>$u = 1 \implies M = 1 / (2\zeta)$.</li>
    <li>$u = 2 \implies M \approx 1 / 3$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat patokan $u = 0, 1, \sqrt{2}, 2$ cukup untuk menggambar sketsa akurat seluruh kurva respon magnifikasi. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa cepat:</p>
  <ul>
    <li>Tandai titik $(0, 1)$.</li>
    <li>Tandai puncak $(1, 1/(2\zeta))$ bila $\zeta < 0{,}2$ (geser sedikit kiri jika $\zeta$ lebih besar).</li>
    <li>Tandai $(\sqrt{2}, \approx 1)$ dan $(2, \approx 1/3)$ lalu hubungkan secara mulus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y_{\text{st}} = 0{,}5\,\text{mm}, \zeta = 0{,}05$: di $u = 0$, $R = 0{,}5\,\text{mm}$; di puncak $u \approx 1$, $R \approx 5\,\text{mm}$; di $u = 2$, $R \approx 0{,}17\,\text{mm}$.</p>
  <ul>
    <li>Buat sketsa 4 titik untuk $y_{\text{st}} = 1\,\text{mm}, \zeta = 0{,}25$.</li>
    <li>Bandingkan nilai $M(\sqrt{2})$ untuk $\zeta = 0{,}05$ vs $\zeta = 0{,}5$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan perangkat lunak plotting tidak diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi visual faktor $M$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva $M(u)$ kembali naik setelah $u > 2$.</p>

  </details>

  <details>
  <summary><h3>F. Uji kewajaran batas atas amplitudo pada resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah taksiran amplitudo resonansi masih konsisten dengan asumsi simpangan kecil model linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan $R_{\text{max}}$ dengan celah fisik atau batas elastis.</li>
    <li>Menyadari bahwa jika $R_{\text{max}}$ terlalu besar, pegas sudah memasuki rezim nonlinier.</li>
    <li>Checklist rekayasa sebelum mempercayai angka taksiran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model linier $my'' + cy' + ky = F_0\cos\omega t$ hanya sah selama simpangan maksimum $R_{\text{max}}$ masih berada dalam batas elastis linier pegas atau struktur. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran 2 langkah:</p>
  <ul>
    <li>Bandingkan $R_{\text{max}}$ terhadap dimensi fisik sistem (mis. panjang bebas pegas $L_0$).</li>
    <li>Jika $R_{\text{max}} / L_0 > 0{,}1$, beri catatan bahwa model linier hanya memberikan taksiran kualitatif batas bawah/atas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem dengan $y_{\text{st}} = 0{,}05\,\text{m}$ dan $\zeta = 0{,}005$, model linier memprediksi $R_{\text{max}} = 0{,}05 \times 100 = 5\,\text{m}$. Jika panjang pegas hanya $0{,}5\,\text{m}$, jelas angka $5\,\text{m}$ tidak mungkin terjadi secara fisis tanpa pegas putus atau membentur penahan.</p>
  <ul>
    <li>Lakukan uji kewajaran untuk $y_{\text{st}} = 0{,}01\,\text{m}, \zeta = 0{,}02$ pada pegas panjang $0{,}2\,\text{m}$.</li>
    <li>Tentukan $\zeta$ minimum agar $R_{\text{max}} \leq 0{,}08\,\text{m}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 menuju penerapan batas aman Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan parameter kriteria aman di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima angka resonansi raksasa secara mentah tanpa memeriksa batas fisik benda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Resonansi dan batas aman</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan batas simpangan yang diizinkan ($y_{\text{izin}}$) menjadi syarat desain: zona larangan frekuensi, nilai kekakuan minimum, atau rasio redaman minimum.</p>

  <details>
  <summary><h3>A. Menentukan batas aman amplitudo dan faktor keamanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor keamanan dinamik $\text{SF} = y_{\text{izin}} / R(\omega)$ dan memastikan $R(\omega) \leq y_{\text{izin}}$ pada seluruh rentang kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi batas tegangan/simpangan menjadi $y_{\text{izin}}$.</li>
    <li>Syarat $M(u, \zeta) \leq y_{\text{izin}} / y_{\text{st}}$.</li>
    <li>Memilih margin keamanan ($\text{SF} \geq 1{,}5$ atau $2{,}0$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dinyatakan memenuhi batas aman statik-dinamik apabila $R_{\text{max, kerja}} = y_{\text{st}} \cdot M_{\text{max, kerja}} \leq y_{\text{izin}} / \text{SF}$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan batas aman:</p>
  <ul>
    <li>Hitung batas magnifikasi diizinkan $M_{\text{izin}} = y_{\text{izin}} / (\text{SF} \cdot y_{\text{st}})$.</li>
    <li>Evaluasi $M(u, \zeta)$ di seluruh rentang frekuensi operasi $[u_{\text{min}}, u_{\text{max}}]$.</li>
    <li>Pastikan $M(u, \zeta) \leq M_{\text{izin}}$ di semua titik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $y_{\text{st}} = 2\,\text{mm}$, $y_{\text{izin}} = 12\,\text{mm}$, dan $\text{SF} = 1{,}5$, maka $M_{\text{izin}} = 12 / (1{,}5 \times 2) = 4$. Jika sistem beroperasi melewati puncak resonansi, diperlukan $\zeta$ sehingga $M_{\text{max}} \leq 4$, yakni $\zeta \gtrsim 0{,}126$.</p>
  <ul>
    <li>Tentukan $\zeta$ minimum agar $M_{\text{max}} \leq 3$.</li>
    <li>Hitung faktor keamanan aktual bila $\zeta = 0{,}2$ dan $M_{\text{izin}} = 4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis kelelahan siklus-tinggi (kurva S-N) di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 16.A–B untuk spesifikasi desain.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $y_{\text{st}} \leq y_{\text{izin}}$ saja tanpa memperhitungkan faktor pembesaran dinamik $M$.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan zona larangan frekuensi operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan pertidaksamaan $M(u, \zeta) > M_{\text{izin}}$ menjadi selang terlarang $(u_-, u_+)$ bagi putaran mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecahkan $(1 - u^2)^2 + (2\zeta u)^2 = 1 / M_{\text{izin}}^2$ terhadap $u^2$.</li>
    <li>Mengubah batas $u_-, u_+$ menjadi rpm mesin.</li>
    <li>Aturan umum menghindari pita $[0{,}8\omega_0, 1{,}2\omega_0]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika batas izin lebih kecil dari $M_{\text{max}}$, terdapat dua akar positif $u_- < u_+$ yang mendefinisikan zona larangan frekuensi tempat $M(u, \zeta) > M_{\text{izin}}$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mencari zona larangan:</p>
  <ul>
    <li>Tetapkan $C = 1 / M_{\text{izin}}^2$ dan tulis $v = u^2$.</li>
    <li>Selesaikan kuadrat $v^2 - 2(1 - 2\zeta^2)v + (1 - C) = 0$.</li>
    <li>Ambil akar kuadrat $u_- = \sqrt{v_-}$ dan $u_+ = \sqrt{v_+}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\zeta = 0$ (taksiran konservatif) dan $M_{\text{izin}} = 4$, maka $|1 - u^2| \geq 1/4 = 0{,}25$. Diperoleh $u_- = \sqrt{0{,}75} \approx 0{,}866$ dan $u_+ = \sqrt{1{,}25} \approx 1{,}118$. Mesin tidak boleh beroperasi tetap di rentang $0{,}866\omega_0$ hingga $1{,}118\omega_0$.</p>
  <ul>
    <li>Hitung zona larangan frekuensi untuk $M_{\text{izin}} = 2$ (taksiran $\zeta = 0$).</li>
    <li>Konversi zona tersebut ke rpm bila $\omega_0 = 60\,\text{rad/s}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika percepatan saat melewati resonansi (run-up transient).</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan pita setengah-daya Bab 16.C ke ambang izin arbitrer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis zona larangan simetris padahal akar $\sqrt{1 - 0{,}25}$ dan $\sqrt{1 + 0{,}25}$ tidak simetris terhadap $1$.</p>

  </details>

  <details>
  <summary><h3>C. Tiga strategi teknik menjauhkan sistem dari resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan strategi mengubah kekakuan ($k$), mengubah massa ($m$), atau menambah redaman ($c$) untuk memenuhi batas aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggeser $\omega_0$ ke atas (memperbesar $k$) agar $u < 0{,}7$.</li>
    <li>Menggeser $\omega_0$ ke bawah (memperbesar $m$) agar $u > \sqrt{2}$.</li>
    <li>Menambah redaman $c$ bila mesin harus melintasi $\omega_0$ saat start/stop.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggeser frekuensi alami $\omega_0 = \sqrt{k/m}$ memindahkan titik operasi $u$ keluar dari zona bahaya, sedangkan menambah redaman menurunkan tinggi puncak $M_{\text{max}}$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan memilih strategi:</p>
  <ul>
    <li>Bila frekuensi pemaksa $\omega$ tetap dan tunggal, geser $\omega_0$ menjauhi $\omega$ (paling efisien).</li>
    <li>Bila frekuensi pemaksa bervariasi luas melewati $\omega_0$, perbesar redaman $\zeta$.</li>
    <li>Periksa apakah mengubah $m$ atau $k$ ikut menggeser simpangan statis $y_{\text{st}} = F_0/k$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu mesin bekerja di $\omega = 10\,\text{rad/s}$ dengan $\omega_0 = 10\,\text{rad/s}$, menggandakan kekakuan ($k \to 2k$) menaikkan $\omega_0$ menjadi $14{,}14\,\text{rad/s}$ ($u = 0{,}707$) dan sekaligus membagi dua $y_{\text{st}}$, sehingga amplitudo turun drastis!</p>
  <ul>
    <li>Bandingkan efek menaikkan $k$ menjadi $4k$ vs menaikkan $m$ menjadi $4m$ terhadap $u$ dan $y_{\text{st}}$.</li>
    <li>Tentukan pilihan terbaik jika beban tetap mesin mengharuskan $y_{\text{st}}$ kecil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan material fisik struktur berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rezim kerja Bab 9.E dalam pengambilan keputusan desain.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah massa untuk menggeser $u > \sqrt{2}$ tanpa memeriksa apakah berat tambahan melebihi kapasitas tumpuan.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung waktu aman paparan pada resonansi murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir waktu maksimum $t_{\text{aman}}$ sebelum simpangan sistem tak teredam mencapai batas $y_{\text{izin}}$ saat dilalui perlahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selubung linier $|y_p(t)| \leq \frac{F_0}{2m\omega_0} t$.</li>
    <li>Memecahkan $t_{\text{aman}} = \frac{2m\omega_0 y_{\text{izin}}}{F_0}$.</li>
    <li>Makna praktis: mempercepat proses start-up melewati $\omega_0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi murni dari keadaan diam, waktu yang dibutuhkan selubung solusi khusus untuk menyentuh batas izin $y_{\text{izin}}$ adalah $t_{\text{aman}} = \frac{2m\omega_0 y_{\text{izin}}}{F_0}$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan:</p>
  <ul>
    <li>Pastikan satuan $m, \omega_0, y_{\text{izin}}, F_0$ seluruhnya dalam SI.</li>
    <li>Substitusikan ke $t_{\text{aman}} = \frac{2m\omega_0 y_{\text{izin}}}{F_0}$.</li>
    <li>Tafsirkan sebagai batas waktu maksimum sistem boleh berada di frekuensi $\omega_0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'' + 4y = 8\cos 2t$ ($F_0/m = 8, \omega_0 = 2$), bila batas aman $y_{\text{izin}} = 10\,\text{m}$ (atau skala $10\,\text{cm}$ pada model tereduksi), maka $t_{\text{aman}} = \frac{2(2)(10)}{8} = 5\,\text{s}$.</p>
  <ul>
    <li>Hitung $t_{\text{aman}}$ jika $F_0$ digandakan menjadi $16$.</li>
    <li>Hitung berapa siklus osilasi yang terjadi selama $t_{\text{aman}}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis chirp linier (sapuan frekuensi $\omega(t) = \alpha t$) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan solusi Bab 7.A dengan batas waktu operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $t_{\text{aman}}$ tanpa memeriksa apakah kondisi awal tidak nol memperpendek waktu aman tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa audit keamanan resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi skenario getaran terpaksa secara cepat dengan 5 pertanyaan audit batas aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah semua harmonik (Bab 10) sudah diperiksa?</li>
    <li>Apakah $M_{\text{max}}$ sudah dibandingkan dengan $M_{\text{izin}}$?</li>
    <li>Apakah zona larangan sudah dicatat?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit batas aman memastikan tidak ada jalur kegagalan resonansi yang terlewat dari pemodelan hingga rekomendasi akhir. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lima pertanyaan audit:</p>
  <ul>
    <li>Apakah frekuensi dasar dan harmonik ke-2/3 jauh dari $\omega_0$?</li>
    <li>Berapa nilai $\zeta$ dan $M_{\text{max}}$?</li>
    <li>Apakah $y_{\text{st}} \cdot M \leq y_{\text{izin}} / \text{SF}$?</li>
    <li>Jika melintasi $\omega_0$, apakah $t_{\text{lintas}} < t_{\text{aman}}$?</li>
    <li>Apakah asumsi linier masih sah?</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kipas industri ($\omega_0 = 50\,\text{rad/s}$, $\zeta = 0{,}04$) yang beroperasi stabil di $u = 2$ ($\omega = 100\,\text{rad/s}$) lolos audit operasi tunak ($M \approx 0{,}33$), tetapi wajib melewati $\omega_0$ dengan cepat saat start-up karena $M_{\text{max}} \approx 12{,}5$.</p>
  <ul>
    <li>Jalankan audit 5 pertanyaan pada sistem $y'' + 0{,}4y' + 16y = 8\cos 3t$ dengan $y_{\text{izin}} = 2\,\text{m}$ dan $\text{SF} = 1{,}5$.</li>
    <li>Susun satu rekomendasi perbaikan bila ada butir yang gagal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup kelompok aplikasi umum menuju kajian kasus terpadu Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan kerangka evaluasi untuk kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa frekuensi operasi penuh tanpa memperhitungkan lintasan start-up melewati $\omega_0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus beban berulang pada balok</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh konsep buku—model persamaan linier tak homogen, pemaksa harmonik, resonansi, redaman, frekuensi kritis, dan batas aman—dalam satu kajian kasus lendutan dinamik balok sederhana.</p>

  <details>
  <summary><h3>A. Membaca data balok dan reduksi model mode pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan getaran vertikal titik tengah balok sederhana akibat beban berulang $F_0\cos\omega t$ menjadi model satu derajat kebebasan $m_e y'' + c y' + k_e y = F_0\cos\omega t$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekakuan efektif balok tumpuan sederhana: $k_e = \frac{48EI}{L^3}$.</li>
    <li>Massa efektif mode pertama di tengah bentang: $m_e \approx \frac{17}{35} m_{\text{balok}}$ (atau aproksimasi $\frac{1}{2} m_{\text{balok}}$).</li>
    <li>Ekstraksi beban periodik $F_0$ dan frekuensi $\omega$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui reduksi mode tunggal di tengah bentang $y(t)$, lendutan balok sederhana akibat beban harmonik terpusat di tengah dimodelkan sebagai $m_e y'' + c y' + k_e y = F_0\cos\omega t$ dengan $k_e = 48EI / L^3$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membaca dan menyiapkan data:</p>
  <ul>
    <li>Pastikan seluruh data panjang ($L$), modulus elastisitas ($E$), momen inersia ($I$), dan massa ($m_e$) dalam satuan SI.</li>
    <li>Hitung kekakuan efektif $k_e = 48EI / L^3$.</li>
    <li>Hitung frekuensi alami dasar $\omega_0 = \sqrt{k_e / m_e}$ dan simpangan statis $y_{\text{st}} = F_0 / k_e$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan data kajian kasus balok: $k_e = 400.000\,\text{N/m}$, $m_e = 1.000\,\text{kg}$, rasio redaman struktur baja $\zeta = 0{,}02$, beban berulang $F_0 = 2.000\,\text{N}$ di tengah bentang. Diperoleh $\omega_0 = \sqrt{400} = 20\,\text{rad/s}$ ($f_0 \approx 3{,}18\,\text{Hz}$) dan $y_{\text{st}} = 2.000 / 400.000 = 0{,}005\,\text{m} = 5\,\text{mm}$.</p>
  <ul>
    <li>Hitung $\omega_0$ dalam rad/s dan Hz bila $m_e$ dinaikkan menjadi $1.600\,\text{kg}$.</li>
    <li>Hitung simpangan statis baru jika $F_0 = 3.000\,\text{N}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis distribusi lenturan penuh $EI y^{(4)} + \rho A y_{tt} = q(x,t)$ dibahas di mata kuliah getaran kontinu/rumpun 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pemodelan Bab 15.A pada struktur nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai massa total balok $m_{\text{balok}}$ penuh tanpa faktor reduksi mode pertama sehingga $\omega_0$ ditaksir terlalu rendah.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan persamaan respon balok di tiga frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $y_p(t)$, $M(u, \zeta)$, dan sudut fase $\delta$ untuk beban berulang pada frekuensi lambat ($u = 0{,}5$), resonansi ($u = 1{,}0$), dan cepat ($u = 2{,}0$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung $c = 2\zeta\sqrt{m_e k_e}$.</li>
    <li>Menyelesaikan $y'' + 2\gamma y' + \omega_0^2 y = (F_0/m_e)\cos\omega t$.</li>
    <li>Membandingkan amplitudo dinamik $R$ pada ketiga kondisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data kajian kasus subbab A, nilai redaman adalah $c = 2(0{,}02)\sqrt{1.000 \times 400.000} = 800\,\text{N}\cdot\text{s/m}$ ($\gamma = 0{,}4\,\text{s}^{-1}$), sehingga modelnya adalah $y'' + 0{,}8y' + 400y = 2\cos\omega t$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan tiga skenario:</p>
  <ul>
    <li>Evaluasi $M(u, 0{,}02) = 1 / \sqrt{(1 - u^2)^2 + (0{,}04u)^2}$ untuk $u = 0{,}5, 1{,}0, 2{,}0$.</li>
    <li>Hitung amplitudo $R = y_{\text{st}} \cdot M$ (dalam mm).</li>
    <li>Hitung sudut fase $\delta$ di ketiga frekuensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil eksak kajian kasus: (1) $u = 0{,}5$ ($\omega = 10$): $M \approx 1{,}333$, $R \approx 6{,}67\,\text{mm}$, $\delta \approx 0{,}027\,\text{rad}$. (2) $u = 1{,}0$ ($\omega = 20$, resonansi): $M = 25{,}00$, $R = 125\,\text{mm}$, $\delta = \pi/2$. (3) $u = 2{,}0$ ($\omega = 40$): $M \approx 0{,}333$, $R \approx 1{,}67\,\text{mm}$, $\delta \approx 3{,}115\,\text{rad}$.</p>
  <ul>
    <li>Hitung $R$ dan $\delta$ pada $u = 0{,}9$ ($\omega = 18\,\text{rad/s}$).</li>
    <li>Cek apakah frekuensi kritis $\omega_r = 20\sqrt{1 - 2(0{,}02)^2}$ berbeda signifikan dari $20\,\text{rad/s}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Beban bergerak (seperti kendaraan melintasi jembatan) berada di luar model titik tetap ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5, Bab 9, Bab 15, dan Bab 16 dalam satu studi numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan $25\times$ pada resonansi karena menganggap beban $2.000\,\text{N}$ tergolong ringan.</p>

  </details>

  <details>
  <summary><h3>C. Mengevaluasi batas aman lendutan dan opsi perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil lendutan dinamik terhadap batas izin (mis. $L/360$) dan merancang perbaikan teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa syarat $R \leq y_{\text{izin}}$ pada tiga skenario.</li>
    <li>Menghitung zona larangan frekuensi di sekitar $20\,\text{rad/s}$.</li>
    <li>Membandingkan opsi menaikkan $k_e$ vs menambah peredam (TMD/viscous damper).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika bentang balok $L = 6\,\text{m}$, batas izin lendutan layanan $L/360 = 6.000/360 \approx 16{,}7\,\text{mm}$. Dengan $y_{\text{st}} = 5\,\text{mm}$, maka $M_{\text{izin}} = 16{,}7 / 5 = 3{,}34$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi batas aman:</p>
  <ul>
    <li>Bandingkan $R$ di $u = 0{,}5, 1{,}0, 2{,}0$ terhadap $16{,}7\,\text{mm}$.</li>
    <li>Tandai skenario gagal dan hitung faktor keamanan aktual.</li>
    <li>Tentukan $\zeta$ minimum agar resonansi pun tetap $\leq 16{,}7\,\text{mm}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $u = 0{,}5$ ($6{,}67\,\text{mm}$) dan $u = 2{,}0$ ($1{,}67\,\text{mm}$), balok AMAN. Pada resonansi $u = 1{,}0$ ($125\,\text{mm} \gg 16{,}7\,\text{mm}$), balok GAGAL parah ($7{,}5\times$ batas izin!). Untuk lulus di seluruh frekuensi tanpa menggeser $\omega_0$, diperlukan $M_{\text{max}} \leq 3{,}34 \implies \zeta \gtrsim 0{,}152$ ($7{,}6\times$ redaman awal).</p>
  <ul>
    <li>Hitung zona larangan frekuensi pada $\zeta = 0{,}02$ agar $M \leq 3{,}34$.</li>
    <li>Taksir berapa persen $k_e$ harus dinaikkan bila beban tetap bekerja di $\omega = 20\,\text{rad/s}$ agar $M \leq 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perancangan detail peredam fisik (TMD) menjadi topik rekayasa lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh alat Bab 17 secara konkret pada hasil subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap balok baja dengan $\zeta = 0{,}02$ aman hanya karena lendutan statisnya $5\,\text{mm} < 16{,}7\,\text{mm}$.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan kajian kasus yang dapat diaudit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ringkasan eksekutif satu halaman yang memuat model, tabel perbandingan skenario, verifikasi residu, dan rekomendasi desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur standar: Tujuan $\to$ Model $\to$ Hasil Tabel $\to$ Kesimpulan.</li>
    <li>Menyertakan uji substitusi dan konsistensi dimensi.</li>
    <li>Menuliskan secara jujur asumsi dan keterbatasan model mode tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kajian kasus yang baik memisahkan fakta numerik hasil model dari asumsi penyederhanaan (mis. redaman viskos linier dan reduksi satu derajat kebebasan). <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat unsur wajib laporan:</p>
  <ul>
    <li>Daftar parameter input lengkap beserta satuan SI.</li>
    <li>Tabel hasil $u, \omega, M, R, \delta,$ dan status Aman/Gagal.</li>
    <li>Catatan uji balik residu dan waktu tunak $5\tau = 5/0{,}4 = 12{,}5\,\text{s}$.</li>
    <li>Rekomendasi tindakan mitigasi yang terukur.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan akhir kajian: pada $\omega = 20\,\text{rad/s}$, balok beresonansi dengan $R = 125\,\text{mm}$ ($\text{waktu tunak} \approx 12{,}5\,\text{s}$), melampaui batas $16{,}7\,\text{mm}$. Direkomendasikan menggeser frekuensi beban di luar zona $[16{,}7, 22{,}8]\,\text{rad/s}$ atau menambah redaman hingga $\zeta \geq 0{,}16$.</p>
  <ul>
    <li>Susun ulang laporan ringkas dengan asumsi batas izin diperketat menjadi $L/500 = 12\,\text{mm}$.</li>
    <li>Tambahkan pemeriksaan harmonik ke-3 bila beban berupa gelombang persegi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi desain struktural SNI/Eurocode resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian kajian kasus dengan dokumen siap baca.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan rekomendasi tanpa menyebutkan asumsi model mode tunggal atau batas keabsahan liniernya.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan ke buku lanjutan dan catatan refleksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum peta keterampilan yang telah dikuasai serta mengetahui ke mana harus melangkah untuk topik di luar metode koefisien tak tentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta rangkuman 3 pilar: Koefisien Tak Tentu, Resonansi, dan Frekuensi Kritis.</li>
    <li>Penunjuk arah ke Buku 05 (variasi parameter) untuk $g(x)$ non-UC.</li>
    <li>Penunjuk arah ke Buku 19 (sistem matriks) dan rumpun 09 (aplikasi sirkuit/getaran lanjutan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterampilan inti Buku 07 berlaku tepat bagi persamaan diferensial linier koefisien konstan dengan pemaksa keluarga UC. Di luar batas itu, pembaca menggunakan metode umum seperti variasi parameter (Buku 05) atau transformasi Laplace. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur keputusan memilih buku lanjutan:</p>
  <ul>
    <li>Jika $g(x) = \sec x, \tan x, \ln x,$ atau $1/x$ $\to$ gunakan variasi parameter (Buku 05).</li>
    <li>Jika melibatkan dua massa atau lebih yang saling terkopel $\to$ gunakan sistem matriks (Buku 19).</li>
    <li>Jika ingin pendalaman sirkuit RLC dan getaran teknik penuh $\to$ lanjutkan ke rumpun 09.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh klasifikasi konkret: (a) $y'' + y = \cos x$ masuk <strong>Buku 07</strong> karena koefisien konstan dan pemaksa $\cos x$ termasuk keluarga UC ($s = 1$, $y_p = \frac{1}{2}x\sin x$); (b) $y'' + y = \sec x$ masuk <strong>Buku 05</strong> (variasi parameter) karena turunan $\sec x$ tidak membentuk ruang berdimensi hingga; (c) dua massa terkopel $m_1 y_1'' + (k_1+k_2)y_1 - k_2 y_2 = F_0\cos\omega t$, $m_2 y_2'' - k_2 y_1 + k_2 y_2 = 0$ masuk <strong>Buku 19</strong> (sistem matriks).</p>
  <ul>
    <li>Tulis tiga konsep terpenting dari Buku 07 dalam kalimat sendiri.</li>
    <li>Selesaikan satu soal komprehensif buatan sendiri yang memuat pemaksa gabungan dengan satu blok resonansi dan verifikasi memakai uji substitusi langsung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup; tidak memperkenalkan teorema baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur belajar Buku 07 sekaligus menyambungkannya kembali ke peta besar Persamaan Diferensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan metode koefisien tak tentu pada seluruh persamaan tak homogen tanpa mengecek batas cakupannya.</p>

  </details>

</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). Wiley.</li>
  <li>Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning.</li>
  <li>Nagle, R. K., Saff, E. B., &amp; Snider, A. D. (2018). <em>Fundamentals of Differential Equations</em> (9th ed.). Pearson.</li>
  <li>Kreyszig, E. (2011). <em>Advanced Engineering Mathematics</em> (10th ed.). Wiley.</li>
  <li>Tenenbaum, M., &amp; Pollard, H. (1985). <em>Ordinary Differential Equations</em>. Dover Publications.</li>
  <li>Simmons, G. F. (2016). <em>Differential Equations with Applications and Historical Notes</em> (3rd ed.). CRC Press.</li>
</ul>
