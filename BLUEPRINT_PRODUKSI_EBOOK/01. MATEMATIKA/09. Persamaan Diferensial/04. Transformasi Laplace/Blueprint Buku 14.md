<h1>Transformasi Laplace: Fungsi Step, Impuls, dan Masalah Nilai Awal</h1>

<p><strong>Identitas Buku:</strong> Bidang 01 Matematika | Cabang 09. Persamaan Diferensial | Rumpun 04. Transformasi Laplace | Buku 14 | Total: 18 Bab, 91 Subbab.</p>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Blueprint ini merancang pembahasan lengkap transformasi Laplace untuk fungsi langkah satuan Heaviside $u_c(t)$, teorema pergeseran kedua (sumbu-$t$), konversi fungsi terbagi (tangga, tanjakan, trapesium, sinusoid terpotong), fungsi impuls Dirac $\delta(t-c)$ beserta sifat penyaringan, penyelesaian masalah nilai awal (MNA) orde satu hingga orde tinggi dengan pembebanan diskontinu dan impuls, penafsiran kontinuitas serta puncak solusi per selang, taksiran respon sesaat, dan kajian kasus rangkaian RLC berdenyut. Transformasi dasar, sifat linearitas, pergeseran pertama, serta invers pecahan parsial murni menjadi milik Buku 13; fungsi transfer, respon impuls $h(t)$, dan integral konvolusi menjadi milik Buku 15; sedangkan penyelesaian sistem linier berpasangan menjadi milik Buku 16.</p>

<details>
<summary><h2>Bab 1: Gagasan fungsi langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi langkah satuan Heaviside $u_c(t)$ sebagai saklar matematis untuk memodelkan aksi yang menyala pada waktu tunda $t = c$, lengkap dengan konvensi nilai di titik loncat, kombinasi jendela waktu, dan perbedaan sifat keterdiferensialan terhadap fungsi kontinu biasa.</p>

  <details>
  <summary><h3>A. Definisi saklar waktu pada satu titik tunda</h3></summary>

  <p><strong>Catatan:</strong> Memahami fungsi langkah satuan $u_c(t)$ sebagai operator penyala yang bernilai nol sebelum $t = c$ dan bernilai satu sejak $t = c$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi sepotong fungsi langkah satuan $u_c(t)$, menentukan nilainya pada sembarang titik $t \ge 0$, dan memaknai parameter tunda $c$ pada sistem fisik [S1].</p>
  <h4>Poin bahasan</h4><p>Pengertian saklar matematis; definisi $u_c(t) = 0$ untuk $t < c$ dan $1$ untuk $t \ge c$; pergeseran titik nyala ke kanan ($c > 0$); kasus dasar $u_0(t)$ pada $t \ge 0$; interpretasi tegangan atau gaya yang diaktifkan sesaat setelah $t = c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi langkah satuan (fungsi Heaviside) dengan tunda $c \ge 0$ dinotasikan $u_c(t) = u(t - c) = H(t - c)$, bernilai $0$ untuk $t < c$ dan $1$ untuk $t \ge c$. Variabel $t$ menyatakan waktu tak negatif dan $c$ menyatakan saat aktivasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_c(t) = \begin{cases} 0, & 0 \le t < c \\ 1, & t \ge c \end{cases}$ [S1]. Untuk mengevaluasi $u_c(t_0)$, bandingkan $t_0$ dengan $c$: jika $t_0 < c$ hasilnya $0$, sedangkan jika $t_0 \ge c$ hasilnya $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u_3(t)$, nilai $u_3(1{,}5) = 0$, $u_3(3) = 1$, dan $u_3(7) = 1$. Pada rangkaian listrik dengan baterai $12\text{ V}$ yang disambungkan pada $t = 3\text{ s}$, sumber dimodelkan sebagai $V(t) = 12 u_3(t)$. Latihan: hitung $u_2(0)$, $u_2(2)$, $u_5(4{,}9)$, dan $5 u_4(6) - 2 u_1(6)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada domain waktu $t \ge 0$ dan konvensi kanan-kontinu $u_c(c) = 1$ [S1]; sifat integral transformasi Laplace dari $u_c(t)$ dibahas pada Bab 2, bukan di sini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep fungsi kontinu sepotong dari Buku 13 sebagai prasyarat; menjadi fondasi penyusunan kombinasi langkah (Bab 1B), jendela waktu (Bab 1C), dan transformasi Laplace langkah (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menukar arah ketidaksamaan menjadi bernilai $1$ untuk $t < c$ atau lupa bahwa notasi $u_c(t)$ sama artinya dengan $u(t - c)$ (bukan $u(t + c)$).</p>
  </details>

  <details>
  <summary><h3>B. Konvensi nilai di titik loncat dan kekontinuannya</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan variasi konvensi nilai $u_c(c)$ ($0$, $1/2$, atau $1$) serta alasan integrasi Laplace tidak peka terhadap nilai di satu titik terisolasi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi lompatan fungsi pada $t = c$, menghitung limit kiri dan limit kanan, serta menjelaskan mengapa nilai $u_c(c)$ tidak mengubah transformasi Laplace [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Limit kiri $u_c(c^-) = 0$ dan limit kanan $u_c(c^+) = 1$; besar lompatan $[u_c]_c = 1$; perbandingan konvensi $u_c(c) = 1$ (Boyce dan Zill), $0$, dan $1/2$ (analisis Fourier); ketidakpekaan integral Riemann terhadap satu titik diskontinuitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi limit satu sisi: $f(c^-) = \lim_{t \to c^-} f(t)$ dan $f(c^+) = \lim_{t \to c^+} f(t)$. Besar lompatan di $t = c$ adalah $f(c^+) - f(c^-)$. Fungsi kontinu kanan memenuhi $f(c) = f(c^+)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_c(t)$: $u_c(c^-) = 0$, $u_c(c^+) = 1$, sehingga besar lompatan $= 1 - 0 = 1$. Pada integral $\int_0^\infty e^{-st} u_c(t)\,dt$, mengubah nilai $u_c$ di satu titik $t = c$ menghasilkan perubahan luas sebesar nol [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $g(t) = u_2(t)$ kecuali $g(2) = 1/2$. Integral $\int_0^5 g(t)\,dt = \int_2^5 1\,dt = 3$, sama persis dengan $\int_0^5 u_2(t)\,dt = 3$. Latihan: buktikan bahwa $\int_0^6 4 u_3(t)\,dt = 12$ baik dengan konvensi $u_3(3)=0$, $1/2$, maupun $1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau titik diskontinuitas lompat hingga terisolasi; teori distribusi formal dan turunan lemah dibahas secara terpisah secara intuitif pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan definisi dasar Bab 1A; menjadi alasan mengapa konvensi $u_c(c) = 1$ atau $u_c(c) = 0$ dalam [S1] dan [S2] tetap menghasilkan tabel Laplace yang identik di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua konvensi nilai $u_c(c)$ menghasilkan transformasi Laplace yang berbeda atau memperlakukan loncatan di $t = c$ sebagai titik tak terhingga.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi jendela waktu dan pulsa persegi</h3></summary>

  <p><strong>Catatan:</strong> Membentuk sinyal yang menyala pada $t = a$ lalu mati pada $t = b$ melalui selisih dua fungsi langkah satuan $u_a(t) - u_b(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun fungsi jendela waktu (pulsa persegi) dengan amplitudo $A$ pada selang $[a, b)$ dan menyatakan grafik sinyal kotak ke dalam bentuk aljabar langkah satuan [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Selisih $u_a(t) - u_b(t)$ untuk $0 \le a < b$; amplitudo $A$ dan lebar pulsa $b - a$; interpretasi penyalaan di $t = a$ dan pemadaman di $t = b$; penjumlahan beberapa pulsa tak bertumpuk menjadi tangga atau kereta pulsa berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela satuan (boxcar) pada $[a, b)$ adalah $w_{a,b}(t) = u_a(t) - u_b(t)$ dengan $a < b$. Nilainya $1$ untuk $a \le t < b$ dan $0$ di luar selang tersebut. Parameter $A$ menyatakan tinggi pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f(t) = A[u_a(t) - u_b(t)] = \begin{cases} 0, & 0 \le t < a \\ A, & a \le t < b \\ 0, & t \ge b \end{cases}$ [S2]. Luas di bawah pulsa adalah $\int_0^\infty f(t)\,dt = A(b - a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya dorong sebesar $10\text{ N}$ yang aktif dari $t = 2\text{ s}$ hingga $t = 5\text{ s}$ ditulis $F(t) = 10[u_2(t) - u_5(t)]$. Luas impuls totalnya $= 10 \times (5 - 2) = 30\text{ N}\cdot\text{s}$. Latihan: nyatakan pulsa $-6$ pada $[1, 4)$ lalu $+4$ pada $[4, 7)$ dalam bentuk $u_c(t)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kombinasi hingga pulsa persegi berhingga; kereta pulsa periodik tak hingga dibahas singkat pada Bab 9E dengan memanfaatkan rumus deret geometri dari Buku 13.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi Bab 1A untuk membangun blok penyusun gaya terbagi di Bab 3 dan studi pulsa pendek menuju impuls Dirac di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis $u_b(t) - u_a(t)$ yang bernilai negatif di $[a, b)$, atau lupa mematikan pulsa sehingga nilainya tetap $A$ untuk $t \ge b$.</p>
  </details>

  <details>
  <summary><h3>D. Operasi aljabar dan penskalaan pada fungsi langkah</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan penjumlahan, perkalian dengan skalar, perkalian antar-fungsi langkah $u_a(t) u_b(t)$, serta pencerminan dan penskalaan waktu $u_c(kt)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi aljabar yang memuat hasil kali dan pangkat fungsi langkah satuan serta menskalakan waktu pada argumen $u(kt - c)$ [S4].</p>
  <h4>Poin bahasan</h4><p>Sifat idempoten $[u_c(t)]^n = u_c(t)$ untuk $n \ge 1$; hasil kali $u_a(t) u_b(t) = u_{\max(a,b)}(t)$; penskalaan $u(kt - c) = u(t - c/k)$ untuk $k > 0$; efek pergeseran saat dikalikan dengan fungsi $g(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $\max(a, b)$ menyatakan bilangan terbesar antara $a$ dan $b$. Untuk $k > 0$, perubahan skala mempertahankan tanda ketidaksamaan $kt \ge c \iff t \ge c/k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyederhanaan: (1) $u_a(t)u_b(t) = u_{\max(a,b)}(t)$; (2) $[u_c(t)]^2 = u_c(t)$; (3) $u(kt - c) = u_{c/k}(t)$ jika $k > 0$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sederhanakan $u_2(t)u_5(t) + 3[u_4(t)]^2 - u(2t - 6)$. Karena $\max(2,5) = 5$, $[u_4]^2 = u_4$, dan $u(2t-6) = u_3(t)$, hasilnya $u_5(t) + 3u_4(t) - u_3(t)$. Pada $t = 4$, nilainya $0 + 3 - 1 = 2$. Latihan: sederhanakan $u_1(t)[u_3(t) - u_6(t)]$.</p>
  <h4>Batas Cakupan</h4><p>Penskalaan dibatasi pada $k > 0$ karena domain transformasi Laplace satu sisi hanya $t \ge 0$; kasus pencerminan $k < 0$ tidak dipakai dalam MNA kausal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi manipulasi aljabar sebelum fungsi dikalikan dengan polinomial atau sinusoid pada Bab 3 dan sebelum dikenai teorema pergeseran waktu pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $u_2(t)u_5(t) = u_{10}(t)$ atau $u(2t - 6) = u_6(t)$ karena lupa membagi konstanta tunda dengan koefisien $t$.</p>
  </details>

  <details>
  <summary><h3>E. Fungsi tangga, tanda, dan verifikasi nilai titik</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menyusun fungsi tangga bertingkat dari jumlahan $u_c(t)$ dan memverifikasi setiap ekspresi melalui evaluasi titik uji pada seluruh selang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merepresentasikan fungsi tangga (floor/staircase) berhingga dalam bentuk jumlahan langkah satuan dan melakukan uji konsistensi pada titik batas maupun titik tengah selang [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Fungsi tangga satuan $0, 1, 2, 3, \dots$ pada selang berturut-turut; fungsi loncat dua tingkat; teknik tabel uji nilai per selang; verifikasi cepat menggunakan jumlah bobot koefisien sebelum dan sesudah titik $c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi tangga berhingga bernilai $v_k$ pada $[t_k, t_{k+1})$ memiliki selisih tinggi $\Delta v_k = v_k - v_{k-1}$ yang menjadi koefisien $u_{t_k}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f(t) = v_0 + \sum_{k=1}^{m} (v_k - v_{k-1}) u_{t_k}(t)$ untuk $t \ge 0$ dengan $0 = t_0 < t_1 < \dots < t_m$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi bernilai $1$ di $[0,1)$, $3$ di $[1,2)$, dan $0$ di $[2, \infty)$ memiliki lompatan $+2$ di $t=1$ dan $-3$ di $t=2$, sehingga $f(t) = 1 + 2u_1(t) - 3u_2(t)$. Uji: $f(0{,}5)=1$, $f(1{,}5)=1+2=3$, $f(3)=1+2-3=0$. Latihan: susun $f(t)$ untuk nilai $2, 5, 1, 4$ pada $[0,1), [1,3), [3,4), [4,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan koefisien konstan per selang; penyusunan fungsi sepotong dengan potongan linier, kuadrat, atau trigonometri dikhususkan pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi konseptual Bab 1 dengan teknik uji konsistensi yang kelak wajib dipakai di setiap bab pemodelan dan MNA (Bab 6 hingga Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai mutlak $v_k$ langsung sebagai koefisien $u_{t_k}(t)$ alih-alih selisih $v_k - v_{k-1}$, sehingga nilai fungsi menumpuk secara salah pada selang berikutnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Transformasi fungsi langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan transformasi Laplace dari $u_c(t)$ langsung dari integral definisi, lalu membuktikan dan melatih teorema pergeseran kedua (pergeseran sumbu-$t$) dalam bentuk maju maupun bentuk invers.</p>

  <details>
  <summary><h3>A. Derivasi transformasi Laplace dari $u_c(t)$</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $\mathcal{L}\{u_c(t)\}$ langsung menggunakan integral tak wajar dan menentukan syarat konvergensi domain $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus $\mathcal{L}\{u_c(t)\} = e^{-cs}/s$ untuk $c \ge 0$ dan $s > 0$ secara lengkap serta membuktikan bahwa kasus $c = 0$ kembali ke $\mathcal{L}\{1\}$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pemecahan batas integral di $t = c$; evaluasi integral eksponensial $\int_c^\infty e^{-st}\,dt$; syarat $s > 0$ agar $\lim_{B\to\infty} e^{-sB} = 0$; sifat peluruhan cepat faktor eksponensial $e^{-cs}$ saat $s$ membesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Laplace satu sisi $\mathcal{L}\{f(t)\}(s) = \int_0^\infty e^{-st} f(t)\,dt$ dengan $c \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}\{u_c(t)\} = \int_c^\infty e^{-st}\,dt = \lim_{B\to\infty} \left[-\frac{e^{-st}}{s}\right]_c^B = \frac{e^{-cs}}{s}$, berlaku untuk $s > 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\mathcal{L}\{5 u_3(t)\} = \frac{5 e^{-3s}}{s}$ ($s > 0$) dan $\mathcal{L}\{u_2(t) - u_7(t)\} = \frac{e^{-2s} - e^{-7s}}{s}$ ($s > 0$). Saat $c = 0$, $e^0/s = 1/s = \mathcal{L}\{1\}$. Latihan: hitung transformasi dari $4[u_1(t) - u_4(t)] + 2 u_6(t)$ beserta domain $s$-nya.</p>
  <h4>Batas Cakupan</h4><p>Hanya menurunkan transformasi fungsi langkah murni tanpa perkalian fungsi $f(t-c)$; perkalian umum dibahas pada Bab 2B.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi integral tak wajar dari Buku 13; menjadi pasangan dasar utama pada tabel Bab 12 dan sumber awal teorema pergeseran waktu di Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda positif $e^{+cs}/s$ atau lupa bahwa faktor $e^{-cs}$ hanya berlaku bila $c \ge 0$.</p>
  </details>

  <details>
  <summary><h3>B. Teorema pergeseran kedua (sumbu-$t$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan hubungan $\mathcal{L}\{u_c(t) f(t - c)\} = e^{-cs} F(s)$ melalui substitusi peubah $\tau = t - c$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan teorema pergeseran kedua untuk mentransformasi fungsi yang sudah berada dalam bentuk tertunda $u_c(t) f(t - c)$ [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pernyataan teorema; substitusi $\tau = t - c$ ($dt = d\tau$); perubahan batas bawah dari $t = c$ menjadi $\tau = 0$; pemfaktoran $e^{-cs}$ ke luar integral; perbandingan dengan teorema pergeseran pertama (sumbu-$s$) dari Buku 13.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $F(s) = \mathcal{L}\{f(t)\}$ ada untuk $s > a$ dan $c \ge 0$, maka $\mathcal{L}\{u_c(t) f(t - c)\} = e^{-cs} F(s)$ untuk $s > a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_c^\infty e^{-st} f(t - c)\,dt = \int_0^\infty e^{-s(\tau + c)} f(\tau)\,d\tau = e^{-cs} \int_0^\infty e^{-s\tau} f(\tau)\,d\tau = e^{-cs} F(s)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung $\mathcal{L}\{u_4(t) (t - 4)^3\}$. Di sini $c = 4$ dan $f(\tau) = \tau^3$ sehingga $F(s) = 3!/s^4 = 6/s^4$. Hasilnya $\frac{6 e^{-4s}}{s^4}$ ($s > 0$). Latihan: tentukan $\mathcal{L}\{u_2(t) e^{-3(t-2)}\}$ dan $\mathcal{L}\{u_{\pi}(t) \sin(2(t-\pi))\}$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan bentuk argumen $t - c$ yang persis cocok dengan indeks $c$ pada $u_c(t)$; penyesuaian bentuk $u_c(t) g(t)$ dibahas khusus pada Bab 2C.</p>
  <h4>Keterkaitan</h4><p>Memperluas sifat pergeseran pertama (Buku 13) ke ranah waktu; langsung digunakan sebagai alat utama pemrosesan sinyal diskontinu di Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengambil transformasi dari $f(t)$ langsung alih-alih mengenali $f(t-c)$, atau mencampuradukkan pergeseran-$t$ (faktor $e^{-cs}$) dengan pergeseran-$s$ (penggantian $s \to s-a$).</p>
  </details>

  <details>
  <summary><h3>C. Bentuk alternatif $\mathcal{L}\{u_c(t) g(t)\}$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah produk $u_c(t) g(t)$ menjadi bentuk teorema pergeseran kedua dengan substitusi $g(t) = g((t - c) + c)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\mathcal{L}\{u_c(t) g(t)\} = e^{-cs} \mathcal{L}\{g(t + c)\}$ secara akurat tanpa melakukan kesalahan aljabar pergeseran [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Derivasi dari teorema pergeseran kedua dengan menetapkan $f(t - c) = g(t) \implies f(t) = g(t + c)$; aplikasi pada polinomial, eksponensial, dan fungsi trigonometri; strategi identitas sudut jumlah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $c \ge 0$ dan $g$ berorde eksponensial, bentuk alternatif menyatakan $\mathcal{L}\{u_c(t) g(t)\} = e^{-cs} \mathcal{L}\{g(t + c)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan $f(\tau) = g(\tau + c)$. Maka $f(t - c) = g(t)$, sehingga $\mathcal{L}\{u_c(t) g(t)\} = e^{-cs} \mathcal{L}\{g(t + c)\}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung $\mathcal{L}\{u_1(t) t^2\}$. Dengan $c = 1$, $g(t+1) = (t+1)^2 = t^2 + 2t + 1$. Transformasinya $e^{-s}\left(\frac{2}{s^3} + \frac{2}{s^2} + \frac{1}{s}\right)$ ($s > 0$). Uji untuk $g(t) = e^{2t}, c = 3$: $g(t+3) = e^6 e^{2t}$, menghasilkan $\frac{e^{6-3s}}{s-2}$ ($s > 2$). Latihan: hitung $\mathcal{L}\{u_{\pi/2}(t) \cos t\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian bentuk standar Bab 2B, melainkan mempercepat perhitungan ketika input tidak ditulis dalam bentuk $(t - c)$.</p>
  <h4>Keterkaitan</h4><p>Bergantung penuh pada Bab 2B dan identitas trigonometri dasar; langsung dipakai untuk mengubah fungsi terbagi umum di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $g(t)$ dengan $g(t - c)$ alih-alih $g(t + c)$ saat menerapkan bentuk alternatif, sehingga menghasilkan tanda koefisien yang terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Invers transformasi dengan faktor eksponensial $e^{-cs}$</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan bentuk invers $\mathcal{L}^{-1}\{e^{-cs} F(s)\} = u_c(t) f(t - c)$ dengan memisahkan faktor eksponensial sebelum mencari invers $F(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memulihkan fungsi ranah waktu dari ekspresi berbentuk $e^{-cs} F(s)$ termasuk yang memerlukan pecahan parsial atau melengkapi kuadrat [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pemisahan faktor $e^{-cs}$; pencarian $f(t) = \mathcal{L}^{-1}\{F(s)\}$; penggantian seluruh kemunculan $t$ menjadi $(t - c)$ lalu dikalikan $u_c(t)$; pengecekan bahwa hasil bernilai nol untuk $0 \le t < c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $F(s) = \mathcal{L}\{f(t)\}$ dan $c \ge 0$, maka $\mathcal{L}^{-1}\{e^{-cs} F(s)\} = u_c(t) f(t - c)$, di mana seluruh variabel waktu dalam $f$ digeser ke $(t - c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: (1) isolasi $e^{-cs}$; (2) tentukan $f(t) = \mathcal{L}^{-1}\{F(s)\}$; (3) tulis $u_c(t) f(t - c)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tentukan $\mathcal{L}^{-1}\left\{\frac{e^{-2s}}{s^2 + 4s + 13}\right\}$. Lengkapi kuadrat: $(s+2)^2 + 3^2$, sehingga $F(s) = \frac{1}{3}\cdot\frac{3}{(s+2)^2+9}$ dan $f(t) = \frac{1}{3} e^{-2t} \sin(3t)$. Hasil invers: $\frac{1}{3} u_2(t) e^{-2(t-2)} \sin(3(t-2))$. Latihan: cari invers dari $\frac{s e^{-3s}}{(s+1)(s+2)}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memproses satu suku eksponensial per langkah; penjumlahan banyak suku eksponensial dalam penyelesaian MNA dibahas di Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan teknik invers pecahan parsial dari Buku 13 dengan teorema pergeseran kedua Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menggeser hanya bagian trigonometri menjadi $\sin(3(t-2))$ tetapi lupa menggeser bagian eksponensial menjadi $e^{-2(t-2)}$.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi domain $s$ dan kombinasi suku eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan suku tanpa tunda dan beberapa suku bertunda $e^{-c_k s} F_k(s)$ serta memastikan irisan domain konvergensi $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan transformasi Laplace dan invers dari ekspresi campuran multi-tunda dengan domain konvergensi $s$ yang sah [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Linearitas atas suku berbeda tunda; penentuan absis konvergensi terbesar $\sigma = \max_k a_k$; pengelompokan suku menurut nilai $e^{-c_k s}$ sebelum diinvers; uji batas awal $t \to 0^+$ pada hasil invers.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain irisan untuk $\sum_{k=0}^m e^{-c_k s} F_k(s)$ adalah $s > \max(a_0, a_1, \dots, a_m)$, di mana $a_k$ adalah batas konvergensi $F_k(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}^{-1}\left\{F_0(s) + \sum_{k=1}^m e^{-c_k s} F_k(s)\right\} = f_0(t) + \sum_{k=1}^m u_{c_k}(t) f_k(t - c_k)$ dengan $c_k > 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: invers dari $\frac{1}{s+1} - \frac{e^{-2s}}{s+1} + \frac{e^{-5s}}{s^2+1}$ adalah $e^{-t} - u_2(t) e^{-(t-2)} + u_5(t) \sin(t-5)$, dengan domain transformasi awal $s > 0$ (irisan dari $s > -1$ dan $s > 0$). Latihan: kelompokkan dan invers $\frac{2 + e^{-s}(s-1) - 3e^{-4s}}{s^2 + 1}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekspresi aljabar-eksponensial terpisah; deret tak hingga suku eksponensial dibahas pada konteks fungsi periodik di Bab 9E.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan prosedur lengkap dua arah yang dipakai berulang pada seluruh contoh MNA Bab 6 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan suku dengan tunda berbeda ke dalam satu pecahan parsial atau salah menentukan batas $s$ karena mengambil nilai minimum alih-alih maksimum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menyusun fungsi terbagi dengan langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih konversi sistematis fungsi terbagi sepotong (piecewise) menjadi bentuk fungsi langkah satuan $u_c(t)$, termasuk penyusunan fungsi tanjakan, sinusoid terpotong, dan transformasi Laplace penuhnya.</p>

  <details>
  <summary><h3>A. Rumus umum konversi fungsi terbagi tiga bagian</h3></summary>

  <p><strong>Catatan:</strong> Mengubah fungsi terbagi $f(t)$ dengan dua titik transisi $a$ dan $b$ ke bentuk langkah satuan menggunakan pola aktivasi dan deaktivasi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi sembarang fungsi terbagi tiga bagian menjadi kombinasi linier $u_a(t)$ dan $u_b(t)$ tanpa melewatkan suku pengurangan potongan lama [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pola aktivasi potongan pertama $f_1(t)$; transisi di $t = a$ menambah $[f_2(t) - f_1(t)]u_a(t)$; transisi di $t = b$ menambah $[f_3(t) - f_2(t)]u_b(t)$; penyederhanaan koefisien di depan $u_a(t)$ dan $u_b(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi terbagi $f(t) = f_1(t)$ pada $[0, a)$, $f_2(t)$ pada $[a, b)$, dan $f_3(t)$ pada $[b, \infty)$ memiliki representasi langkah yang setara pada seluruh $t \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f(t) = f_1(t) + [f_2(t) - f_1(t)] u_a(t) + [f_3(t) - f_2(t)] u_b(t)$ [S1]. Bentuk ekuivalen menggunakan jendela waktu: $f_1(t)[1 - u_a(t)] + f_2(t)[u_a(t) - u_b(t)] + f_3(t) u_b(t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f(t) = 2$ pada $[0, 1)$, $t + 1$ pada $[1, 4)$, dan $0$ pada $[4, \infty)$. Konversi: $f(t) = 2 + [(t+1) - 2]u_1(t) + [0 - (t+1)]u_4(t) = 2 + (t-1)u_1(t) - (t+1)u_4(t)$. Uji: $f(0{,}5)=2$, $f(2)=2+1=3$, $f(5)=2+4-6=0$. Latihan: konversi $f(t) = t$ di $[0,2)$, $4-t$ di $[2,4)$, dan $0$ di $[4,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada jumlah potongan hingga; untuk ekspresi dengan potongan melampaui $3$ bagian, gunakan rumus penjumlahan umum di Bab 3E.</p>
  <h4>Keterkaitan</h4><p>Memperluas teknik fungsi tangga Bab 1E dari konstanta menuju fungsi analitik umum per selang; menjadi input langsung Bab 3B dan Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan fungsi potongan sebelumnya $f_1(t)$ saat berpindah ke $f_2(t)$ di $t = a$.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi tanjakan (ramp) dan trapesium beban</h3></summary>

  <p><strong>Catatan:</strong> Menyusun dan mentransformasi sinyal tanjakan linier serta beban berbentuk segitiga atau trapesium dengan teknik selisih kemiringan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan beban yang naik secara linier, bertahan datar, lalu turun secara linier ke nol memakai fungsi langkah satuan dan menghitung transformasi Laplace-nya [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Definisi tanjakan satuan $r(t - c) = (t - c)u_c(t)$; aturan perubahan kemiringan (slope) di setiap sudut; dekomposisi beban segitiga dan trapesium; perhitungan transformasi langsung lewat teorema pergeseran kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanjakan tunda $r_c(t) = (t - c)u_c(t)$ kontinu di $t = c$ namun memiliki loncatan turunan sebesar $1$. Koefisien di depan $(t - t_k)u_{t_k}(t)$ sama dengan perubahan kemiringan $\Delta m_k = m_k - m_{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kurva piecewise linier kontinu: $f(t) = f(0) + m_0 t + \sum_k (m_k - m_{k-1})(t - t_k)u_{t_k}(t)$ [S3]. Transformasi Laplace: $\mathcal{L}\{(t - c)u_c(t)\} = \frac{e^{-cs}}{s^2}$ ($s > 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beban trapesium naik dari $0$ ke $6$ di $[0, 2]$ ($m_0 = 3$), datar di $[2, 5]$ ($m_1 = 0$), turun ke $0$ di $[5, 7]$ ($m_2 = -3$), nol di $t > 7$ ($m_3 = 0$). Maka $f(t) = 3t - 3(t-2)u_2(t) - 3(t-5)u_5(t) + 3(t-7)u_7(t)$. Transformasinya $F(s) = \frac{3}{s^2}(1 - e^{-2s} - e^{-5s} + e^{-7s})$ ($s > 0$). Latihan: susun $f(t)$ dan $F(s)$ untuk pulsa segitiga puncak $4$ di $t=2$ pada $[0,4]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas fungsi kontinu sepotong linier; sinyal kuadrat atau lengkung dibahas dalam contoh transformasi Bab 3D.</p>
  <h4>Keterkaitan</h4><p>Memakai teorema pergeseran kedua Bab 2B; bentuk trapesium ini menjadi pola pembebanan standar pada latihan mekanik dan kelistrikan di Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung perubahan kemiringan di sudut puncak (misalnya memakai $-3$ padahal dari $+3$ ke $-3$ selisihnya $-6$).</p>
  </details>

  <details>
  <summary><h3>C. Gelombang sinusoid dan eksponensial terpotong</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan sinyal $\sin(\omega t)$ atau $\cos(\omega t)$ yang dihidupkan/dimatikan pada kelipatan setengah periode atau titik fase sembarang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan gelombang sinusoid terpotong ke bentuk $u_c(t)$ dan menghitung transformasi Laplace-nya menggunakan identitas sudut jumlah [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Sinyal sinusoid satu setengah periode $\sin(\omega t)[u_0(t) - u_{\pi/\omega}(t)]$; trik identitas $\sin(\omega(t - \pi/\omega)) = -\sin(\omega t)$; kasus fase umum $t = c$; eksponensial meluruh yang dimulai tertunda.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas pergeseran utama: $\sin(\omega t) = \sin(\omega(t - c) + \omega c) = \sin(\omega(t - c))\cos(\omega c) + \cos(\omega(t - c))\sin(\omega c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa setengah gelombang $\sin(t)[1 - u_\pi(t)]$: karena $\sin t = -\sin(t - \pi)$, maka $f(t) = \sin t + u_\pi(t)\sin(t - \pi)$, sehingga $F(s) = \frac{1 + e^{-\pi s}}{s^2 + 1}$ ($s > 0$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal $g(t) = \cos(2t)$ pada $[0, \pi/2)$ dan $0$ untuk $t \ge \pi/2$. Ditulis $g(t) = \cos(2t) - u_{\pi/2}(t)\cos(2t)$. Karena $\cos(2t) = \cos(2(t-\pi/2) + \pi) = -\cos(2(t-\pi/2))$, maka $g(t) = \cos(2t) + u_{\pi/2}(t)\cos(2(t-\pi/2))$, dan $G(s) = \frac{s(1 + e^{-\pi s/2})}{s^2 + 4}$ ($s > 0$). Latihan: hitung $\mathcal{L}\{u_{\pi/4}(t)\sin(2t)\}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada satu pulsa atau satu aktivasi gelombang; deretan gelombang penuh tak hingga yang berulang periodik diringkas pada Bab 9E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan bentuk alternatif Bab 2C pada fungsi periodik dasar dari Buku 13; sangat sering muncul sebagai gaya paksa pada kasus resonansi terpotong di Bab 7 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\sin(t) u_\pi(t)$ langsung memiliki transformasi $e^{-\pi s}/(s^2+1)$ tanpa membalik tanda menjadi $-\sin(t - \pi)$.</p>
  </details>

  <details>
  <summary><h3>D. Mengubah fungsi terbagi menjadi transformasi Laplace</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan alur kerja menyeluruh dari penulisan terbagi, konversi ke $u_c(t)$, penyelarasan argumen $(t - c)$, hingga transformasi akhir.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara efisien antara metode teorema pergeseran kedua (langsung atau alternatif) dan verifikasi ulang menggunakan integral potongan [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Alur tiga tahap (konversi, selaraskan, transformasi); kapan lebih cepat memakai $g(t+c)$ vs. pemfaktoran ulang; verifikasi silang pada satu contoh sederhana dengan integral definisi langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Keakuratan konversi terbagi ke domain $s$ dapat diverifikasi lewat sifat $\mathcal{L}\{f\} = \int_0^a e^{-st}f_1(t)\,dt + \int_a^b e^{-st}f_2(t)\,dt + \int_b^\infty e^{-st}f_3(t)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk polinomial $g(t) = t^2$ pada $t \ge 2$: selaraskan dengan ekspansi Taylor di $t = 2$: $t^2 = (t-2)^2 + 4(t-2) + 4$, sehingga $\mathcal{L}\{u_2(t)t^2\} = e^{-2s}\left(\frac{2}{s^3} + \frac{4}{s^2} + \frac{4}{s}\right)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f(t) = 0$ untuk $0 \le t < 2$, dan $t^2 - 2t$ untuk $t \ge 2$. Tulis $t^2 - 2t = (t-2)^2 + 2(t-2)$. Transformasi: $F(s) = e^{-2s}\left(\frac{2}{s^3} + \frac{2}{s^2}\right)$ ($s > 0$). Uji di $t = 2$: $(0)^2 + 2(0) = 0 = 2^2 - 4$. Latihan: ubah $f(t) = e^{-t}$ di $[0,1)$ dan $t$ di $[1,\infty)$ ke domain $s$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani transformasi satu arah dari waktu ke frekuensi; tidak mencakup pencarian solusi ODE.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 2 dan Bab 3A sampai 3C menjadi keterampilan operasional yang siap digunakan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji kecocokan ekspansi aljabar di $t = c$ (seharusnya $g(c)$ sama dengan suku konstanta ekspansi di $(t-c)$).</p>
  </details>

  <details>
  <summary><h3>E. Ekspresi umum multi-selang dan pemeriksaan batas</h3></summary>

  <p><strong>Catatan:</strong> Menangani fungsi terbagi dengan empat atau lebih selang, menguji kontinuitas di setiap simpul, serta memastikan tidak ada tumpang tindih selang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun representasi $u_c(t)$ untuk fungsi terbagi $n$-selang secara rapi dan mengaudit keberadaan suku sisa pada ekor $t \to \infty$ [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Notasi jumlahan umum untuk $n$ selang; penentuan apakah fungsi kembali ke nol atau tetap aktif di $t \ge t_{n-1}$; pemeriksaan titik uji di setiap selang terbuka dan simpul batas; penanganan celah antar-pulsa.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi terurut $0 = t_0 < t_1 < \dots < t_m$ mendefinisikan $m+1$ selang saling lepas $[t_k, t_{k+1})$ dengan $t_{m+1} = \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f(t) = f_1(t) + \sum_{k=1}^{m} [f_{k+1}(t) - f_k(t)] u_{t_k}(t)$ untuk $t \ge 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $f(t) = 1$ di $[0,1)$, $2$ di $[1,2)$, $0$ di $[2,3)$, $3$ di $[3,4)$, dan $0$ di $[4,\infty)$. Lompatan: $+1$ di $1$, $-2$ di $2$, $+3$ di $3$, $-3$ di $4$. Hasil: $1 + u_1(t) - 2u_2(t) + 3u_3(t) - 3u_4(t)$. Cek ekor $t \ge 4$: $1 + 1 - 2 + 3 - 3 = 0$. Latihan: susun $f(t)$ dengan nilai $t, 1, 0, t-3, 0$ pada lima selang berturut-turut panjang $1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi dengan tak hingga banyak lompatan tak periodik; analisis periodik ditangani secara ringkas di Bab 9E.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 3 sekaligus jembatan menuju gagasan pulsa sangat sempit dan fungsi impuls Dirac di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung jumlah lompatan di $t_k$ sehingga ekor fungsi untuk $t \ge t_m$ tidak kembali ke nilai yang ditentukan soal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Gagasan fungsi impuls</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun intuisi fisis dan matematis fungsi impuls Dirac $\delta(t - c)$ sebagai limit pulsa persegi berluas satuan dengan lebar menuju nol, lengkap dengan sifat penyaringan dan statusnya sebagai distribusi.</p>

  <details>
  <summary><h3>A. Gaya pukul singkat dan impuls mekanik</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan tumbukan bola, pukulan palu, atau lonjakan arus sangat singkat sebagai gaya besar yang bekerja dalam selang waktu sangat pendek.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan impuls mekanik $I = \int F(t)\,dt$, memisahkan besaran impuls dari bentuk rinci pulsa, dan menjelaskan kapan pendekatan impuls ideal layak dipakai [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Konsep impuls momentum $I = \Delta p = m(v^+ - v^-)$; durasi kontak $\tau$ jauh lebih kecil daripada konstanta waktu sistem $T$; satuan impuls ($\text{N}\cdot\text{s}$ atau $\text{V}\cdot\text{s}$); contoh fisis nyata pada pegas dan rangkaian listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Impuls total dari gaya $F(t)$ pada selang $[c - \tau, c + \tau]$ adalah $I = \int_{c-\tau}^{c+\tau} F(t)\,dt$. Satuannya adalah satuan gaya dikali satuan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurut hukum kedua Newton: $\int_{c-\tau}^{c+\tau} m x''(t)\,dt = m[x'(c+\tau) - x'(c-\tau)] = I$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola bermassa $0{,}5\text{ kg}$ menerima gaya $500\text{ N}$ selama $0{,}004\text{ s}$. Impuls total $I = 500 \times 0{,}004 = 2\text{ N}\cdot\text{s}$, sehingga kecepatan bola berubah sebesar $\Delta v = I/m = 2 / 0{,}5 = 4\text{ m/s}$. Latihan: hitung perubahan arus pada induktor $L = 2\text{ H}$ akibat pulsa tegangan $100\text{ V}$ selama $0{,}01\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada motivasi fisis dan skala waktu; formalisasi limit fungsi dilakukan pada Bab 4B dan penerapan ODE pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep pulsa persegi Bab 1C ke fenomena fisis nyata; memotivasi mengapa fungsi impuls Dirac dibutuhkan di luar fungsi biasa.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kekuatan impuls $I$ (luas) dengan tinggi maksimum gaya $F_{\max}$ (amplitudo) tanpa memperhitungkan durasi waktu $\tau$.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi limit pulsa persegi satuan $d_\tau(t)$</h3></summary>

  <p><strong>Catatan:</strong> Membentuk barisan fungsi pulsa berluas tetap $1$ dan lebar $2\tau$ (atau $\tau$) yang menyempit menuju titik $t = c$ saat $\tau \to 0^+$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi pulsa aproksimasi $d_\tau(t)$ menggunakan fungsi langkah satuan, menghitung luas integralnya sama dengan $1$, dan menjelaskan perilaku limit saat $\tau \to 0^+$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Definisi $d_\tau(t) = \frac{1}{2\tau}$ pada $[c-\tau, c+\tau]$ (atau $\frac{1}{\tau}$ pada $[c, c+\tau]$); bukti $\int_0^\infty d_\tau(t)\,dt = 1$ untuk setiap $\tau > 0$; limit titik-demi-titik $\to 0$ untuk $t \ne c$ dan $\to \infty$ untuk $t = c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pulsa pendekatan kiri-kanan di $t = c > 0$ adalah $d_\tau(t - c) = \frac{1}{2\tau}[u_{c-\tau}(t) - u_{c+\tau}(t)]$ untuk $0 < \tau < c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_0^\infty d_\tau(t - c)\,dt = \frac{1}{2\tau}[(c+\tau) - (c-\tau)] = 1$ untuk semua $\tau > 0$ [S1]. Sifat limit simbolis: $\delta(t-c) = 0$ untuk $t \ne c$ dan $\int_0^\infty \delta(t-c)\,dt = 1$ ($c > 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $c = 2$ dan $\tau = 0{,}1$, $d_{0{,}1}(t-2) = 5[u_{1{,}9}(t) - u_{2{,}1}(t)]$ dengan tinggi $5$, lebar $0{,}2$, luas $= 5 \times 0{,}2 = 1$. Saat $\tau = 0{,}01$, tinggi menjadi $50$ dan lebar $0{,}02$, luas tetap $1$. Latihan: tulis versi satu sisi di $[3, 3+\tau)$ dan verifikasi luasnya sama dengan $1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi barisan Gaussian atau Lorentzian secara mendalam; fokus pada barisan pulsa persegi yang paling langsung terhubung ke fungsi langkah.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 1C (pulsa persegi) dan Bab 4C (sifat penyaringan); menjadi dasar penurunan $\mathcal{L}\{\delta(t-c)\}$ di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $\delta(0) = 1$ atau menganggap $\delta(t-c)$ sebagai fungsi real biasa yang nilainya dapat dievaluasi di titik $t = c$.</p>
  </details>

  <details>
  <summary><h3>C. Sifat penyaringan (sifting property) impuls Dirac</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa $\int_0^\infty f(t)\,\delta(t - c)\,dt = f(c)$ untuk fungsi $f$ yang kontinu di $t = c$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sifat penyaringan menggunakan teorema nilai rata-rata integral dan mengevaluasi integral yang memuat $\delta(t - c)$ dengan cepat [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Evaluasi $\int_{c-\tau}^{c+\tau} f(t) d_\tau(t-c)\,dt = f(t^*)$ oleh teorema nilai rata-rata; limit $\tau \to 0^+$ memaksa $t^* \to c$; batas integrasi yang mencakup atau tidak mencakup $t = c$; penskalaan waktu $\delta(at)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat penyaringan menyatakan bahwa impuls Dirac mengekstrak nilai fungsi pengali $f$ tepat di lokasi impuls $c$, asalkan $c$ berada di dalam selang integrasi dan $f$ kontinu di $c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_a^b f(t)\,\delta(t - c)\,dt = \begin{cases} f(c), & a < c < b \\ 0, & c < a \text{ atau } c > b \end{cases}$ [S1]. Untuk penskalaan: $\delta(at) = \frac{1}{|a|}\delta(t)$ ($a \ne 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\int_0^5 (t^2 + 3e^{-t})\,\delta(t - 2)\,dt = 2^2 + 3e^{-2} = 4 + 3e^{-2}$. Sebaliknya, $\int_3^8 \sin(t)\,\delta(t - 2)\,dt = 0$ karena $2 \notin (3, 8)$. Latihan: hitung $\int_0^\infty (t^3 - 4t)\,\delta(t - 3)\,dt$ dan $\int_0^\infty e^{-2t}\,\delta(t + 1)\,dt$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fungsi uji $f(t)$ kontinu di $t = c$; perkalian $\delta(t-c)$ dengan fungsi yang juga loncat tepat di $t = c$ dihindari karena tidak terdefinisi secara klasik.</p>
  <h4>Keterkaitan</h4><p>Memakai konstruksi limit Bab 4B; langsung menjadi dasar langsung penurunan transformasi Laplace impuls di Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah $c$ benar-benar berada di dalam rentang batas integrasi $[a, b]$ sehingga tetap mengembalikan $f(c)$ padahal nilainya nol.</p>
  </details>

  <details>
  <summary><h3>D. Status fungsi tergeneralisasi dan hubungan dengan $u_c(t)$</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa $\delta(t - c)$ adalah distribusi (bukan fungsi klasik) dan merupakan turunan tergeneralisasi dari fungsi langkah satuan $u_c(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sifat fungsi klasik vs. distribusi, serta menjelaskan makna formal persamaan $\frac{d}{dt} u_c(t) = \delta(t - c)$ melalui integrasi parsial [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa tidak ada fungsi klasik yang bernilai $0$ hampir di mana-mana namun berintegral $1$ (paradoks integral Lebesgue); konsep fungsional linier (distribusi); bukti informal $\int_0^\infty \delta(t-c)\,dt = u_c(t)$ dan $u_c'(t) = \delta(t-c)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi langkah $u_c(t)$ disebut antiturunan dari $\delta(t - c)$ dalam arti distribusi: $\int_0^t \delta(\tau - c)\,d\tau = u_c(t)$ untuk $t \ne c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara distribusi, $\int_{-\infty}^\infty \phi(t) u_c'(t)\,dt = -\int_{-\infty}^\infty \phi'(t) u_c(t)\,dt = -\int_c^\infty \phi'(t)\,dt = \phi(c) = \int_{-\infty}^\infty \phi(t)\,\delta(t-c)\,dt$ untuk fungsi uji $\phi$ yang meluruh ke nol [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rangkaian dengan arus $i(t) = I_0 u_c(t)$, tegangan induktor ideal $v_L(t) = L i'(t) = L I_0 \delta(t - c)$ menjelaskan lonjakan tegangan sesaat saat arus melompat. Latihan: gunakan aturan ini untuk menjelaskan mengapa $g(t) = 3 u_1(t) - 5 u_4(t)$ memiliki turunan distribusi $3\delta(t-1) - 5\delta(t-4)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami ruang fungsi uji Schwartz $\mathcal{D}(\mathbb{R})$ atau teori distribusi penuh; penjelasan dijaga seperlunya untuk kebutuhan persamaan diferensial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 (lompatan $u_c$) dengan Bab 4B-4C dan menjadi landasan konsistensi sifat turunan transformasi Laplace di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $\delta(t)$ adalah fungsi terukur biasa sehingga menulis bentuk seperti $[\delta(t)]^2$ yang tidak bermakna di teori distribusi.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan impuls ideal dan pulsa nyata berdurasi singkat</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi kapan mengganti pulsa nyata berdurasi $\tau$ dengan $I\,\delta(t - c)$ masih akurat dalam pemodelan teknik dan kapan kesalahan hampiran membesar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan luas, puncak, dan respons kualitatif antara pulsa sempit nyata dan impuls Dirac serta memverifikasi rasio skala waktu $\tau / T$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Rasio durasi pulsa terhadap periode alami sistem $\tau / T_n \ll 1$; konvergensi respons sistem pegas-massa saat $\tau \to 0$; perbedaan sesaat di dalam selang $[c, c+\tau]$ vs. perilaku untuk $t > c + \tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sistem orde dua memiliki frekuensi alami $\omega_n$ dengan periode $T_n = 2\pi/\omega_n$, hampiran impuls valid bila durasi gaya $\tau \ll T_n$ (umumnya $\tau < 0{,}1 T_n$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa $F_\tau(t) = \frac{I}{\tau}[u_c(t) - u_{c+\tau}(t)]$ yang masuk ke $x'' + \omega_n^2 x = F_\tau(t)/m$, respons di $t > c+\tau$ mendekati $\frac{I}{m\omega_n}\sin(\omega_n(t-c)) u_c(t)$ saat $\omega_n \tau \to 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dengan $\omega_n = 2\text{ rad/s}$ ($T_n = \pi \approx 3{,}14\text{ s}$) diberi pulsa $I = 1$ selama $\tau = 0{,}05\text{ s}$ ($\tau/T_n \approx 0{,}016$). Pendekatan impuls Dirac memberikan hasil yang sangat dekat setelah $t = c + 0{,}05\text{ s}$. Latihan: periksa kelayakan pendekatan impuls jika $\tau = 1{,}5\text{ s}$ pada sistem yang sama.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap respons pegas terhadap impuls dan kurva osilasi dikerjakan tuntas pada Bab 10, bukan di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan kesiapan pemodelan sebelum masuk ke kalkulasi transformasi Laplace impuls di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai model $\delta(t - c)$ pada gaya berdurasi sebanding atau lebih besar daripada periode alami sistem sehingga respons puncak terestimasi terlalu tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Transformasi impuls satuan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan transformasi Laplace dari $\delta(t - c)$ secara langsung dan lewat limit pulsa persegi, mengkaji kasus khusus $c = 0$, menggabungkannya dengan fungsi $g(t)$, serta menunjukkan invers transformasi yang memuat konstanta murni dan suku eksponensial.</p>

  <details>
  <summary><h3>A. Transformasi Laplace dari $\delta(t - c)$ dan kasus $c = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan $\mathcal{L}\{\delta(t - c)\} = e^{-cs}$ baik melalui sifat penyaringan maupun melalui limit $\mathcal{L}\{d_\tau(t - c)\}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan rumus $\mathcal{L}\{\delta(t - c)\} = e^{-cs}$ untuk $c \ge 0$ serta menafsirkan kasus $c = 0$ sebagai $\mathcal{L}\{\delta(t)\} = 1$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Evaluasi via sifat penyaringan $\int_0^\infty e^{-st}\delta(t-c)\,dt = e^{-cs}$; verifikasi ulang via limit $\lim_{\tau\to 0^+} \frac{e^{-cs}(1 - e^{-s\tau})}{s\tau} = e^{-cs}$; kasus batas $c = 0^+$ yang menghasilkan $1$; domain $s \in \mathbb{R}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $c \ge 0$, transformasi Laplace impuls tunda bernilai $\mathcal{L}\{\delta(t - c)\} = e^{-cs}$ dan ada untuk semua bilangan real $s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lim_{\tau \to 0^+} \mathcal{L}\left\{\frac{u_c(t) - u_{c+\tau}(t)}{\tau}\right\} = \lim_{\tau \to 0^+} e^{-cs}\frac{1 - e^{-s\tau}}{s\tau} = e^{-cs}$ (aturan L'Hopital terhadap $\tau$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\mathcal{L}\{7\delta(t - 3)\} = 7 e^{-3s}$, $\mathcal{L}\{\delta(t)\} = 1$, dan $\mathcal{L}\{4\delta(t) - 2\delta(t - 5)\} = 4 - 2 e^{-5s}$. Latihan: buktikan limit $\lim_{\tau\to 0^+} \frac{e^{-s(c-\tau)} - e^{-s(c+\tau)}}{2s\tau} = e^{-cs}$ untuk pulsa simetris.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas impuls tunda tunggal atau kombinasi hingga; aplikasi impuls dalam ODE dibahas pada Bab 6 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memakai sifat penyaringan Bab 4C dan transformasi $u_c(t)$ Bab 2A; melengkapi tabel pasangan Laplace inti di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\mathcal{L}\{\delta(t)\} = 1$ (bukan $1/s$, karena $1/s$ adalah milik $u_0(t) = 1$) atau menganggap domain $s$ harus $s > 0$.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi perkalian $g(t)\,\delta(t - c)$</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $\mathcal{L}\{g(t)\,\delta(t - c)\} = g(c) e^{-cs}$ langsung dari sifat penyaringan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi transformasi Laplace dari impuls yang termodulasi oleh fungsi kontinu $g(t)$ tanpa melakukan integral parsial [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Substitusi $f(t) = e^{-st} g(t)$ pada sifat penyaringan; penyederhanaan menjadi konstanta $g(c)$ dikali $e^{-cs}$; perbedaan dengan $g(t) u_c(t)$; validitas bila $g$ kontinu di $t = c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila $g(t)$ kontinu di $t = c \ge 0$, maka $\mathcal{L}\{g(t)\,\delta(t - c)\} = g(c) e^{-cs}$ untuk semua $s \in \mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}\{g(t)\,\delta(t - c)\} = \int_0^\infty e^{-st} g(t)\,\delta(t - c)\,dt = g(c) e^{-cs}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\mathcal{L}\{(t^2 + 1)\delta(t - 3)\} = (3^2 + 1)e^{-3s} = 10 e^{-3s}$. Untuk $\mathcal{L}\{\cos(2t)\delta(t - \pi/2)\} = \cos(\pi)e^{-\pi s/2} = -e^{-\pi s/2}$. Latihan: hitung $\mathcal{L}\{e^{-t}\sin(t)\delta(t - \pi/2)\}$ dan $\mathcal{L}\{(t^3 - 2t)\delta(t - 2)\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila $g(t)$ tidak kontinu tepat di $t = c$ (misalnya $u_c(t)\delta(t-c)$ tanpa konvensi khusus).</p>
  <h4>Keterkaitan</h4><p>Menyatukan sifat penyaringan Bab 4C dengan Bab 5A; muncul ketika sumber impuls bergantung pada fungsi waktu eksternal.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\mathcal{L}\{g(t)\}$ dikali $\mathcal{L}\{\delta(t-c)\}$ secara keliru (sifat perkalian bukan transformasi dari perkalian).</p>
  </details>

  <details>
  <summary><h3>C. Invers transformasi fungsi konstan dan eksponensial murni</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi bahwa fungsi $F(s)$ yang tidak menuju $0$ saat $s \to \infty$ memuat suku impuls Dirac pada ranah waktu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan bagian polinomial/konstan dan bagian pecahan sejati dari fungsi rasional tak sejati maupun suku $c_k e^{-a_k s}$, lalu mencari inversnya [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Pembagian panjang polinomial untuk pecahan rasional $P(s)/Q(s)$ dengan $\deg P = \deg Q$; hubungan $\mathcal{L}^{-1}\{K\} = K\delta(t)$ dan $\mathcal{L}^{-1}\{K e^{-cs}\} = K\delta(t-c)$; uji limit $\lim_{s\to\infty} F(s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $F(s) = K + R(s)$ dengan $K$ konstanta dan $R(s) \to 0$ saat $s \to \infty$, maka inversnya adalah $K\delta(t) + \mathcal{L}^{-1}\{R(s)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}^{-1}\left\{\frac{s}{s + a}\right\} = \mathcal{L}^{-1}\left\{1 - \frac{a}{s + a}\right\} = \delta(t) - a e^{-at}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: invers dari $F(s) = \frac{2s + 5}{s + 2} + 3 e^{-4s} = 2 + \frac{1}{s + 2} + 3 e^{-4s}$ adalah $f(t) = 2\delta(t) + e^{-2t} + 3\delta(t - 4)$. Latihan: cari $\mathcal{L}^{-1}\left\{\frac{s^2}{s^2 + 4}\right\}$ dan $\mathcal{L}^{-1}\left\{\frac{s+1}{s+3} e^{-2s}\right\}$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi derajat pembilang $\deg P \le \deg Q$ agar tidak melibatkan turunan impuls $\delta'(t)$ di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperluas kemampuan invers Buku 13 (yang sebelumnya selalu mensyaratkan pecahan sejati $\deg P < \deg Q$) menggunakan hasil Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menginvers $\frac{s}{s+a}$ dengan menganggap hasilnya sama dengan $e^{-at}$ (melupakan suku konstanta $1$ hasil pembagian panjang).</p>
  </details>

  <details>
  <summary><h3>D. Konsistensi sifat turunan Laplace terhadap $\delta(t)$</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bahwa $\mathcal{L}\{u_c'(t)\} = s\mathcal{L}\{u_c(t)\} - u_c(0)$ konsisten tepat dengan $\mathcal{L}\{\delta(t - c)\} = e^{-cs}$ untuk $c > 0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek keselarasan antara rumus transformasi turunan dari Buku 13 dan pasangan $(u_c(t), \delta(t-c))$ termasuk anomali batas di $c = 0$ [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Substitusi $f = u_c$ ($c > 0$): $s(e^{-cs}/s) - 0 = e^{-cs} = \mathcal{L}\{\delta(t-c)\}$; analisis batas $c = 0$: membedakan $u_0(0^-) = 0$ vs. $u_0(0^+) = 1$; konsistensi definisi satu sisi $0^-$ pada sistem impuls di $t = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $0^-$ menyatakan batas sesaat sebelum $t = 0$, sedangkan $0^+$ sesaat setelah $t = 0$. Dalam konvensi Laplace $0^-$, impuls $\delta(t)$ ikut tercakup di dalam integral $[0^-, \infty)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $c > 0$: $\mathcal{L}\{u_c'(t)\} = s \cdot \frac{e^{-cs}}{s} - u_c(0^-) = e^{-cs} = \mathcal{L}\{\delta(t - c)\}$. Untuk $c = 0$ dengan $u_0(0^-) = 0$: $s \cdot \frac{1}{s} - 0 = 1 = \mathcal{L}\{\delta(t)\}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah sinyal $f(t) = e^{-t} u_2(t)$ memiliki lompatan sebesar $e^{-2}$ di $t = 2$, maka $f'(t) = -e^{-t} u_2(t) + e^{-2}\delta(t - 2)$. Cek via Laplace: $s\frac{e^{-2-2s}}{s+1} = \frac{(s+1-1)e^{-2-2s}}{s+1} = e^{-2-2s} - \frac{e^{-2-2s}}{s+1}$, cocok persis. Latihan: cek rumus yang sama untuk $f(t) = \cos(t) u_\pi(t)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan konsistensi konvensi $0^-$ dan $0^+$ pada satu lompatan; penerapan lengkap pada MNA dengan impuls di $t=0$ dibahas pada Bab 10C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan transformasi turunan (Buku 13) dengan teori distribusi informal Bab 4D dan mencegah paradoks pada syarat awal MNA di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi $0^-$ pada $\mathcal{L}\{\delta(t)\} = 1$ dengan syarat awal $y(0^+)$ tanpa mencatat lompatan yang terjadi tepat di $t = 0$.</p>
  </details>

  <details>
  <summary><h3>E. Transformasi kombinasi langkah dan impuls</h3></summary>

  <p><strong>Catatan:</strong> Menyusun transformasi Laplace dari input campuran $g(t)$ yang memuat pulsa persegi, tanjakan, serta satu atau lebih impuls pada waktu berbeda.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mentransformasi sinyal komposit yang menggabungkan $u_c(t)$ dan $\delta(t - d)$ secara terstruktur lalu mengidentifikasi tiap sukunya di domain $s$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Linearitas atas kombinasi $u_c(t)$ dan $\delta(t-d)$; pengenalan suku $e^{-cs}/s$ (langkah), $e^{-cs}/s^2$ (tanjakan), dan $e^{-ds}$ (impuls); pemeriksaan dimensi dan domain konvergensi $s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada persamaan gaya fisik, setiap suku impuls memiliki faktor $e^{-ds}$ berderajat $0$ dalam $1/s$, sedangkan langkah memiliki faktor $1/s$ dan tanjakan $1/s^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}\{A u_c(t) + B(t-c)u_c(t) + I\delta(t-d)\} = \frac{A e^{-cs}}{s} + \frac{B e^{-cs}}{s^2} + I e^{-ds}$ ($s > 0$) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: input beban $F(t) = 10[u_1(t) - u_3(t)] + 5\delta(t - 4)$. Transformasinya $F(s) = \frac{10(e^{-s} - e^{-3s})}{s} + 5 e^{-4s}$ ($s > 0$). Uji nilai akhir tidak bermakna bila bukan sistem stabil; fokus pada pembacaan kembali tiap komponen dari $F(s)$. Latihan: cari $\mathcal{L}\{2\delta(t-1) - 4 u_2(t) + 3(t-2)u_2(t)\}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembentukan sisi kanan (forcing function) MNA; sisi kiri persamaan diferensial mulai digabungkan pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman praktis seluruh Bab 1 sampai Bab 5 sebelum memulai penyelesaian masalah nilai awal di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Keliru membaca koefisien $5 e^{-4s}$ sebagai langkah $5 u_4(t)$ padahal tidak ada pembagi $s$ sehingga sebenarnya impuls $5\delta(t - 4)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Mengubah masalah nilai awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan alur baku mengubah masalah nilai awal (MNA) berkoefisien konstan dengan fungsi pemaksa diskontinu atau impuls menjadi persamaan aljabar di domain $s$.</p>

  <details>
  <summary><h3>A. Transformasi sisi kiri ODE dan syarat awal</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan rumus $\mathcal{L}\{y^{(n)}\}$ dari Buku 13 untuk memindahkan seluruh turunan dan syarat awal $y(0), y'(0), \dots, y^{(n-1)}(0)$ ke domain $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mentransformasi persamaan linier berkoefisien konstan orde $n$ dengan syarat awal lengkap dan mengisolasi suku polinomial karakteristik $P(s)$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi $\mathcal{L}\{y'\} = sY(s) - y(0)$ dan $\mathcal{L}\{y''\} = s^2Y(s) - sy(0) - y'(0)$; pemfaktoran $P(s)Y(s)$; pemisahan suku syarat awal $Q(s)$ ke ruas kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a_n y^{(n)} + \dots + a_1 y' + a_0 y = g(t)$, polinomial karakteristik adalah $P(s) = a_n s^n + \dots + a_1 s + a_0$ dan $Y(s) = \mathcal{L}\{y(t)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(s) Y(s) = G(s) + Q(s)$, sehingga $Y(s) = \frac{Q(s)}{P(s)} + \frac{G(s)}{P(s)}$ [S1]. Untuk orde dua $ay''+by'+cy = g(t)$: $Q(s) = (as+b)y(0) + a y'(0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $y'' + 4y' + 3y = g(t)$ dengan $y(0) = 2, y'(0) = -1$: $P(s) = s^2 + 4s + 3 = (s+1)(s+3)$ dan $Q(s) = (s+4)(2) + (-1) = 2s + 7$. Maka $Y(s) = \frac{2s+7}{(s+1)(s+3)} + \frac{G(s)}{(s+1)(s+3)}$. Latihan: tuliskan $P(s)$ dan $Q(s)$ untuk $2y'' - y' + 3y = g(t)$, $y(0) = 1$, $y'(0) = 4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas ODE linier koefisien konstan dengan syarat awal di $t = 0$; sistem koefisien variabel tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Meneruskan materi transformasi turunan dari Buku 13; membentuk struktur dasar aljabar $Y(s)$ untuk Bab 6B sampai Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku $b y(0)$ ke dalam $Q(s)$ pada persamaan orde dua atau salah tanda negatif pada syarat awal saat pindah ruas.</p>
  </details>

  <details>
  <summary><h3>B. Dekomposisi respon bebas dan respon paksa</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan $Y(s)$ menjadi respon keadaan-nol ($Y_{zs}(s) = G(s)/P(s)$) dan respon masukan-nol ($Y_{zi}(s) = Q(s)/P(s)$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan pengaruh syarat awal dan pengaruh gaya luar $g(t)$ sehingga memperjelas proses invers saat $g(t)$ memuat banyak suku $u_c(t)$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi linear pada domain $s$; $Y_{zi}(s)$ selalu tanpa faktor $e^{-cs}$; $Y_{zs}(s)$ membawa seluruh faktor tunda eksponensial dari $G(s)$; efisiensi perhitungan saat menguji berbagai input $g(t)$ untuk sistem yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Respon masukan-nol (zero-input) adalah $y_{zi}(t) = \mathcal{L}^{-1}\{Q(s)/P(s)\}$; respon keadaan-nol (zero-state) adalah $y_{zs}(t) = \mathcal{L}^{-1}\{G(s)/P(s)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y(t) = y_{zi}(t) + y_{zs}(t)$ [S3]. Sifat fisik: jika syarat awal nol ($y(0)=y'(0)=0$), maka $y_{zi}(t) = 0$ dan seluruh solusi adalah $y_{zs}(t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $y' + 2y = 6 u_3(t)$, $y(0) = 5$: $Y_{zi}(s) = \frac{5}{s+2} \implies y_{zi}(t) = 5e^{-2t}$, dan $Y_{zs}(s) = \frac{6 e^{-3s}}{s(s+2)} \implies y_{zs}(t) = 3 u_3(t)(1 - e^{-2(t-3)})$. Total: $y(t) = 5e^{-2t} + 3u_3(t)(1 - e^{-2(t-3)})$. Latihan: pisahkan $y_{zi}$ dan $y_{zs}$ untuk $y'' + y = \delta(t-2)$, $y(0)=1, y'(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan alat dekomposisi aljabar praktis; konsep formal fungsi transfer $H(s) = 1/P(s)$ adalah milik Buku 15.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6A dan langsung dipakai pada Bab 7-8 agar bagian syarat awal tidak tercampur dengan pecahan parsial suku bertunda.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan pecahan parsial syarat awal dengan suku $e^{-cs}$ menjadi satu pecahan besar sehingga memicu kesalahan aljabar saat invers.</p>
  </details>

  <details>
  <summary><h3>C. Penanganan syarat awal tak nol pada sistem bertunda</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi masalah nilai awal orde dua ketika baik $y(0), y'(0)$ maupun gaya bertunda $u_c(t)$ sama-sama hadir secara simultan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA orde satu dan dua lengkap dengan syarat awal tak nol dan input langkah tanpa mencampuradukkan nilai di $t = 0$ dan $t = c$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa $y(t)$ dan $y'(t)$ tetap memenuhi syarat awal di $t = 0$ bila $c > 0$; pengelompokan $Y(s)$ menjadi blok bebas eksponensial dan blok $e^{-cs}$; pengecekan $y(0)$ dan $y'(0)$ dari solusi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika gaya luar baru aktif pada $t = c > 0$, maka untuk seluruh $0 \le t < c$ solusi memenuhi ODE homogen sehingga $y(0^+) = y(0)$ dan $y'(0^+) = y'(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $y'' + 4y = 8 u_2(t)$ dengan $y(0)=1, y'(0)=2$: $Y(s) = \frac{s+2}{s^2+4} + e^{-2s}\frac{8}{s(s^2+4)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari persamaan di atas, $y_{zi}(t) = \cos(2t) + \sin(2t)$. Karena $\frac{8}{s(s^2+4)} = \frac{2}{s} - \frac{2s}{s^2+4}$, maka $y_{zs}(t) = 2 u_2(t)[1 - \cos(2(t-2))]$. Uji: $y(0)=1$, $y'(0)=2$, dan di $t=2^+$ nilai $y(2^+)=\cos 4 + \sin 4 + 0 = y(2^-)$. Latihan: selesaikan $y' + 3y = 9 u_1(t)$ dengan $y(0) = 4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup gaya langkah kontinu/lompat untuk $c > 0$; kasus impuls tepat di $t = 0$ diulas terpisah pada Bab 10C.</p>
  <h4>Keterkaitan</h4><p>Memakai Bab 6A-6B dan teknik invers Bab 2D; menjadi template dasar bagi soal orde dua Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyamakan $y(c)$ dengan $y(0)$ atau lupa bahwa syarat awal hanya berlaku pada waktu $t = 0$, bukan saat saklar menyala di $t = c$.</p>
  </details>

  <details>
  <summary><h3>D. Masalah nilai awal dengan syarat awal di $t_0 \ne 0$</h3></summary>

  <p><strong>Catatan:</strong> Menggeser peubah waktu $\tau = t - t_0$ agar masalah dengan syarat awal di $t = t_0 > 0$ dapat diselesaikan dengan transformasi Laplace satu sisi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan substitusi waktu $\tau = t - t_0$, menyelesaikan MNA dalam peubah $\tau$, lalu mengembalikan solusi ke peubah $t$ [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Substitusi $\tilde{y}(\tau) = y(\tau + t_0)$; perubahan syarat awal menjadi $\tilde{y}(0) = y(t_0)$ dan $\tilde{y}'(0) = y'(t_0)$; pergeseran fungsi langkah $u_c(\tau + t_0) = u_{c - t_0}(\tau)$ bila $c > t_0$; pengembalian $\tau = t - t_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $t_0 > 0$, didefinisikan $\tau = t - t_0 \ge 0$ dan $\tilde{y}(\tau) = y(\tau + t_0)$. Turunan tidak berubah: $\tilde{y}^{(k)}(\tau) = y^{(k)}(\tau + t_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$a \tilde{y}''(\tau) + b \tilde{y}'(\tau) + c \tilde{y}(\tau) = g(\tau + t_0)$, $\tilde{y}(0) = y(t_0)$, $\tilde{y}'(0) = y'(t_0)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y' + 2y = 4 u_5(t)$ dengan $y(2) = 1$. Tetapkan $\tau = t - 2$: $\tilde{y}' + 2\tilde{y} = 4 u_3(\tau)$, $\tilde{y}(0) = 1$. Solusi $\tilde{y}(\tau) = e^{-2\tau} + 2 u_3(\tau)(1 - e^{-2(\tau-3)})$. Kembalikan $\tau = t - 2$: $y(t) = e^{-2(t-2)} + 2 u_5(t)(1 - e^{-2(t-5)})$. Cek $y(2) = 1$. Latihan: selesaikan $y'' + y = \delta(t-4)$ dengan $y(1) = 0, y'(1) = 2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk ODE otonom (koefisien konstan) agar bentuk operator sisi kiri invarian terhadap pergeseran waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fleksibilitas Bab 6A-6C sehingga tidak terbatas pada syarat awal $t = 0$.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser indeks fungsi langkah $u_c(t)$ menjadi $u_{c - t_0}(\tau)$ saat melakukan substitusi $\tau = t - t_0$.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja lima langkah penyelesaian MNA diskontinu</h3></summary>

  <p><strong>Catatan:</strong> Merangkum protokol baku penyelesaian MNA dari konversi sisi kanan hingga verifikasi kontinuitas dan persamaan diferensial pada tiap selang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan daftar periksa lima langkah (konversi, transformasi, isolasi, invers, verifikasi per selang) secara konsisten untuk mencegah kesalahan berantai [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Langkah 1: tulis $g(t)$ dengan $u_c$ dan $\delta$; Langkah 2: transformasi kedua sisi; Langkah 3: isolasi $Y(s)$ dan pisahkan faktor $e^{-cs}$; Langkah 4: invers tiap blok; Langkah 5: verifikasi ODE, syarat awal, dan kontinuitas $y$ di titik $c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol pemeriksaan pasca-solusi meliputi uji syarat awal ($t = 0$), uji kontinuitas ($y(c^-) = y(c^+)$ untuk gaya berhingga), dan uji substitusi ke ODE pada setiap selang terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $g(t)$ hanya memiliki lompatan berhingga di $t = c$ pada ODE orde dua, maka wajib berlaku $y(c^-) = y(c^+)$ dan $y'(c^-) = y'(c^+)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi solusi $y(t) = 5e^{-2t} + 3u_3(t)(1 - e^{-2(t-3)})$ untuk $y' + 2y = 6u_3(t), y(0)=5$. Di $t=0$: $5$. Di $t=3^-$: $5e^{-6}$; di $t=3^+$: $5e^{-6} + 3(1-1) = 5e^{-6}$ (kontinu). Untuk $t>3$: $y'+2y = (-10e^{-2t} + 6e^{-2(t-3)}) + (10e^{-2t} + 6 - 6e^{-2(t-3)}) = 6$. Latihan: terapkan 5 langkah untuk $y' + y = 2 u_2(t)$, $y(0) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai kerangka kerja standar; eksekusi kasus orde dua dan orde tinggi khusus dikerjakan mendalam pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi SOP tetap untuk seluruh bab penyelesaian MNA dan studi kasus (Bab 7 hingga Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Berhenti tepat setelah menulis hasil invers tanpa melakukan uji kontinuitas di $t = c$ yang sering langsung mengungkap kesalahan pergeseran waktu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menyelesaikan masalah orde dua</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada penyelesaian MNA orde dua berkoefisien konstan untuk ketiga kasus akar karakteristik (real berbeda, real berulang, kompleks konjugat) dengan pembebanan langkah maupun pulsa.</p>

  <details>
  <summary><h3>A. Kasus akar real berbeda (sistem teredam lebih)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA orde dua dengan diskriminan $\Delta = b^2 - 4ac > 0$ di bawah input langkah atau pulsa persegi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pecahan parsial pada $Y(s)$ dengan dua akar real berbeda dan faktor $e^{-cs}$ lalu menafsirkan peluruhan eksponensial ganda [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran $(s + r_1)(s + r_2)$; pecahan parsial untuk $\frac{1}{s(s+r_1)(s+r_2)}$; penggeseran serentak kedua suku eksponensial pada $t - c$; penafsiran keadaan tunak $1/(r_1 r_2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar karakteristik real negatif berbeda memenuhi $P(s) = (s + r_1)(s + r_2)$ dengan $r_1, r_2 > 0$, $r_1 \ne r_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{s(s+r_1)(s+r_2)} = \frac{1}{r_1 r_2 s} + \frac{1}{r_1(r_1 - r_2)(s+r_1)} + \frac{1}{r_2(r_2 - r_1)(s+r_2)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + 3y' + 2y = 4 u_2(t)$, $y(0)=0, y'(0)=0$. $Y(s) = \frac{4 e^{-2s}}{s(s+1)(s+2)}$. Pecahan parsial: $\frac{4}{s(s+1)(s+2)} = \frac{2}{s} - \frac{4}{s+1} + \frac{2}{s+2}$ (cek di $s=1$: $4/6=2/3$; $2-2+2/3=2/3$). Solusi: $y(t) = u_2(t)[2 - 4e^{-(t-2)} + 2e^{-2(t-2)}]$. Cek $y(2^+)=0$, $y'(2^+)=4-4=0$. Latihan: selesaikan $y'' + 5y' + 6y = 6[u_1(t) - u_3(t)]$, $y(0)=y'(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem orde dua teredam lebih; perilaku resonansi dan peredaman kritis dibahas pada Bab 7B-7C.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prosedur Bab 6E dan teknik pecahan parsial Buku 13; menjadi acuan bagi kasus tangki/RC ganda teredam lebih.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti $t$ menjadi $(t-2)$ pada salah satu suku eksponensial atau salah menentukan tanda pecahan parsial saat $r_1 < r_2$.</p>
  </details>

  <details>
  <summary><h3>B. Kasus akar real kembar (teredam kritis)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA orde dua dengan diskriminan $\Delta = b^2 - 4ac = 0$ yang menghasilkan faktor $(s + r)^2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendekomposisi $\frac{1}{s(s+r)^2}$ dan $\frac{1}{(s+r)^2}$ dengan faktor tunda $e^{-cs}$ lalu menuliskan suku $(t-c)e^{-r(t-c)}$ dengan tepat [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Pecahan parsial akar berulang $\frac{A}{s} + \frac{B}{s+r} + \frac{C}{(s+r)^2}$; penggunaan sifat $\mathcal{L}^{-1}\{\frac{1}{(s+r)^2}\} = t e^{-rt}$; perilaku kembali ke setimbang tanpa osilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk persamaan $y'' + 2ry' + r^2 y = g(t)$, polinomial karakteristiknya $P(s) = (s + r)^2$ dengan akar kembar $-r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{s(s+r)^2} = \frac{1}{r^2 s} - \frac{1}{r^2(s+r)} - \frac{1}{r(s+r)^2}$, sehingga invers bertundanya $u_c(t)\left[\frac{1}{r^2} - \frac{1}{r^2}e^{-r(t-c)} - \frac{t-c}{r}e^{-r(t-c)}\right]$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + 4y' + 4y = 8 u_1(t)$, $y(0)=0, y'(0)=0$. $Y(s) = \frac{8 e^{-s}}{s(s+2)^2} = e^{-s}\left(\frac{2}{s} - \frac{2}{s+2} - \frac{4}{(s+2)^2}\right)$ (cek $s=2$: $8/32 = 1/4$; $1 - 1/2 - 4/16 = 1/4$). Solusi: $y(t) = u_1(t)[2 - 2e^{-2(t-1)} - 4(t-1)e^{-2(t-1)}]$. Cek $y(1^+)=0$, $y'(1^+)=4-4=0$. Latihan: selesaikan $y'' + 2y' + y = 3\delta(t-2)$, $y(0)=y'(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup input langkah dan impuls; input polinomial/tanjakan pada sistem teredam kritis dikerjakan dalam latihan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7A ke kasus diskriminan nol; menunjukkan konsistensi pergeseran-$s$ dan pergeseran-$t$ secara bersamaan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku orde pertama $\frac{B}{s+r}$ pada dekomposisi akar kembar $(s+r)^2$ sehingga hasil tidak memenuhi syarat $y'(c^+) = 0$.</p>
  </details>

  <details>
  <summary><h3>C. Kasus akar kompleks konjugat (sistem teredam kurang)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA orde dua dengan $\Delta < 0$ melalui pelengkapan kuadrat $(s + \alpha)^2 + \omega_d^2$ untuk gaya langkah.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan solusi osilasi teredam bertunda $u_c(t) e^{-\alpha(t-c)}[A\cos(\omega_d(t-c)) + B\sin(\omega_d(t-c))]$ dengan akurat [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Melengkapi kuadrat $s^2 + 2\alpha s + (\alpha^2 + \omega_d^2)$; pecahan parsial $\frac{A}{s} + \frac{Bs + C}{(s+\alpha)^2 + \omega_d^2}$; pemisahan suku cosinus dan sinus teredam; amplitudo puncak dan peluruhan selubung $e^{-\alpha(t-c)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter $\alpha = b/(2a)$ menyatakan laju redaman dan $\omega_d = \sqrt{c/a - \alpha^2}$ menyatakan frekuensi alami teredam.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{\omega_0^2}{s[(s+\alpha)^2 + \omega_d^2]} = \frac{1}{s} - \frac{s + \alpha}{(s+\alpha)^2 + \omega_d^2} - \frac{\alpha}{\omega_d}\frac{\omega_d}{(s+\alpha)^2 + \omega_d^2}$ dengan $\omega_0^2 = \alpha^2 + \omega_d^2$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + 2y' + 5y = 5 u_3(t)$, $y(0)=0, y'(0)=0$. Di sini $\alpha = 1, \omega_d = 2, \omega_0^2 = 5$. Pecahan parsial: $\frac{1}{s} - \frac{s+1}{(s+1)^2+4} - \frac{1}{2}\frac{2}{(s+1)^2+4}$. Solusi: $y(t) = u_3(t)\left[1 - e^{-(t-3)}\left(\cos 2(t-3) + \frac{1}{2}\sin 2(t-3)\right)\right]$. Cek $y(3^+)=0$, $y'(3^+)=1-1=0$. Latihan: selesaikan $y'' + 4y' + 13y = 13 u_1(t)$, $y(0)=y'(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembebanan langkah; analisis parameter fisik overshoot dan settling time mendalam merupakan bagian Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pelengkapan kuadrat (Buku 13) dengan pergeseran waktu Bab 2D; menjadi model inti osilator RLC dan pegas-peredam pada Bab 16-18.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{s+2}{(s+1)^2+4}$ tanpa memecahnya menjadi $(s+1) + 1$, sehingga koefisien suku sinus teredam menjadi keliru.</p>
  </details>

  <details>
  <summary><h3>D. Osilator tak teredam dan resonansi terpotong</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan $y'' + \omega_0^2 y = g(t)$ ketika gaya sinusoid berfrekuensi $\omega_0$ hanya bekerja selama durasi berhingga $[0, T)$ lalu dimatikan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pertumbuhan amplitudo resonansi selama $[0, T)$ dan transisi menuju osilasi stasioner konstan untuk $t \ge T$ menggunakan Laplace [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Transformasi $\sin(\omega_0 t)[1 - u_T(t)]$ untuk $T = 2\pi k / \omega_0$; invers $\frac{1}{(s^2+\omega_0^2)^2} \mapsto \frac{1}{2\omega_0^3}(\sin \omega_0 t - \omega_0 t \cos \omega_0 t)$; penghentian pertumbuhan amplitudo di $t = T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi sistem tak teredam adalah $\omega_0$. Gaya resonansi terpotong selama $k$ periode penuh memenuhi $T = 2k\pi/\omega_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}^{-1}\left\{\frac{2\omega_0 s}{(s^2+\omega_0^2)^2}\right\} = t \sin(\omega_0 t)$ dan $\mathcal{L}^{-1}\left\{\frac{2\omega_0^3}{(s^2+\omega_0^2)^2}\right\} = \sin(\omega_0 t) - \omega_0 t \cos(\omega_0 t)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + y = \sin(t)[1 - u_{2\pi}(t)]$, $y(0)=y'(0)=0$. Karena $\sin t = \sin(t - 2\pi)$, maka $G(s) = \frac{1 - e^{-2\pi s}}{s^2 + 1}$ dan $Y(s) = \frac{1 - e^{-2\pi s}}{(s^2 + 1)^2}$. Solusi: $y(t) = \frac{1}{2}(\sin t - t\cos t) - \frac{1}{2}u_{2\pi}(t)[\sin(t-2\pi) - (t-2\pi)\cos(t-2\pi)]$. Untuk $t \ge 2\pi$, suku $t\cos t$ saling meniadakan dan tersisa osilasi amplitudo tetap $y(t) = -\pi \cos t$. Latihan: ulangi untuk $T = \pi$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyelesaikan resonansi berdurasi hingga menggunakan Laplace; analisis resonansi kontinu tanpa transformasi milik Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memakai konsep gelombang terpotong Bab 3C dan pasangan kuadrat tak tereduksi Buku 13; memperlihatkan keunggulan Laplace atas metode koefisien tak tentu untuk gaya terputus.</p>
  <h4>Kesalahan umum</h4><p>Mengira setelah gaya dimatikan di $t = 2\pi$ sistem langsung diam, padahal energi yang terkumpul menghasilkan osilasi bebas beramplitudo $-\pi$.</p>
  </details>

  <details>
  <summary><h3>E. Pengecekan respons sesudah pulsa berakhir</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bentuk solusi setelah gaya pulsa persegi mati ($t \ge b$) dengan menyederhanakan dua suku bertunda menjadi solusi homogen tunggal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan $y(t)$ untuk $t \ge b$ menjadi osilasi bebas atau peluruhan tunggal dan memverifikasi kelanjutan $y$ serta $y'$ di $t = a$ dan $t = b$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan suku $u_a(t) - u_b(t)$ pada wilayah $t \ge b$; penentuan posisi dan kecepatan baru $(y(b), y'(b))$ yang bertindak sebagai kondisi awal gerak bebas; uji substitusi pada tiga selang $[0,a), [a,b), [b,\infty)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $t \ge b$, gaya luar sama dengan nol sehingga $y(t)$ wajib memenuhi persamaan homogen $ay'' + by' + cy = 0$ dengan syarat awal $y(b), y'(b)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $y(t) = A[u_a(t) f(t-a) - u_b(t) f(t-b)]$, maka untuk $t \ge b$: $y(t) = A[f(t-a) - f(t-b)]$, di mana konstanta tetapnya saling menghapus [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + y = 2[u_\pi(t) - u_{2\pi}(t)]$, $y(0)=y'(0)=0$. Solusi: $y(t) = 2 u_\pi(t)[1 - \cos(t-\pi)] - 2 u_{2\pi}(t)[1 - \cos(t-2\pi)]$. Untuk $t \ge 2\pi$: $y(t) = 2[1 + \cos t] - 2[1 - \cos t] = 4\cos t$ (osilasi bebas beramplitudo $4$). Cek di $t=2\pi^-$: $2(1+1)=4$; di $t=2\pi^+$: $4\cos(2\pi)=4$. Latihan: sederhanakan untuk pulsa pada $[0, \pi]$ dan cek $y(\pi), y'(\pi)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi matematis solusi pulsa persegi orde dua; perbandingan sistematis ketiga selang diperluas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan teknik verifikasi analitik lengkap yang mempermudah pembacaan solusi Bab 11 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa suku tetap $+1$ di $u_a(t)$ dan $-1$ di $-u_b(t)$ saling menghapus untuk $t \ge b$ sehingga menyisakan konstanta palsu pada gerak bebas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Menyelesaikan masalah orde tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas penyelesaian MNA diskontinu dan impuls ke persamaan diferensial linier orde tiga dan orde empat, menekankan pemfaktoran aljabar, pecahan parsial rapi, dan verifikasi syarat awal.</p>

  <details>
  <summary><h3>A. Struktur transformasi persamaan orde tiga</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan persamaan aljabar domain $s$ dari $y''' + a_2 y'' + a_1 y' + a_0 y = g(t)$ beserta tiga syarat awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis transformasi lengkap $\mathcal{L}\{y'''\}$ dan menyusun $Y(s) = Q(s)/P(s) + G(s)/P(s)$ dengan ketiga syarat awal pada posisi yang benar [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Rumus $\mathcal{L}\{y'''\} = s^3 Y - s^2 y(0) - s y'(0) - y''(0)$; penyusunan $Q(s)$ berderajat paling tinggi $2$; pemfaktoran polinomial kubik $P(s)$ menggunakan uji akar rasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial karakteristik orde tiga berbentuk $P(s) = s^3 + a_2 s^2 + a_1 s + a_0$ dan suku syarat awal $Q(s) = s^2 y(0) + s[y'(0) + a_2 y(0)] + [y''(0) + a_2 y'(0) + a_1 y(0)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Y(s) = \frac{Q(s) + G(s)}{s^3 + a_2 s^2 + a_1 s + a_0}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' - y'' - y' + y = 2 u_1(t)$ dengan $y(0)=1, y'(0)=0, y''(0)=0$. $P(s) = (s-1)^2(s+1)$ dan $Q(s) = s^2 - s - 1$. Maka $Y(s) = \frac{s^2-s-1}{(s-1)^2(s+1)} + \frac{2e^{-s}}{s(s-1)^2(s+1)}$. Latihan: tuliskan $P(s)$ dan $Q(s)$ untuk $y''' + 6y'' + 11y' + 6y = \delta(t-2)$, semua syarat awal nol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan $Y(s)$ orde tiga; strategi dekomposisi dan pemfaktoran lanjut dikerjakan pada Bab 8B-8D.</p>
  <h4>Keterkaitan</h4><p>Memperluas kerangka orde dua Bab 6A ke orde tiga; menjadi fondasi perhitungan Balok/Sirkuit orde tiga.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan suku silang $a_2 y'(0)$ atau $a_1 y(0)$ pada konstanta $Q(s)$ ketika syarat awal $y(0)$ atau $y'(0)$ tidak nol.</p>
  </details>

  <details>
  <summary><h3>B. Akar campuran real dan kompleks pada orde tiga</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA orde tiga ketika $P(s)$ terfaktor menjadi satu faktor linier dan satu faktor kuadrat tak tereduksi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dekomposisi pecahan parsial campuran $(s + r)(s^2 + \omega^2)$ pada input langkah atau impuls secara tepat [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran $(s+1)(s^2+1)$; penentuan koefisien $A, B, C$ menggunakan campuran metode tutup (Heaviside cover-up) dan evaluasi nilai $s$; invers gabungan eksponensial dan sinusoid bertunda.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi baku: $\frac{N(s)}{(s+r)(s^2 + \omega^2)} = \frac{A}{s+r} + \frac{Bs + C}{s^2 + \omega^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y''' + y' = g(t)$: $P(s) = s(s^2 + 1)$, sehingga input langkah $u_c(t)$ menghasilkan $G(s)/P(s) = \frac{e^{-cs}}{s^2(s^2+1)} = e^{-cs}\left(\frac{1}{s^2} - \frac{1}{s^2+1}\right)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' + y' = 3 u_2(t)$, semua syarat awal nol. $Y(s) = \frac{3 e^{-2s}}{s^2(s^2+1)} = 3e^{-2s}\left(\frac{1}{s^2} - \frac{1}{s^2+1}\right)$. Solusi: $y(t) = 3 u_2(t)[(t-2) - \sin(t-2)]$. Cek di $t=2^+$: $y=0$, $y'=3(1-1)=0$, $y''=3\sin(0)=0$, $y'''+y' = 3\cos(t-2) + 3(1-\cos(t-2)) = 3$. Latihan: selesaikan $y''' + 4y' = 4\delta(t-1)$, syarat awal nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas orde tiga dengan satu akar real dan sepasang akar kompleks; kasus akar berulang orde tiga diulas pada Bab 8D.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan metode tutup dan aljabar pecahan parsial dari Buku 13; menunjukkan kemudahan Laplace pada orde tiga dengan gaya diskontinu.</p>
  <h4>Kesalahan umum</h4><p>Menulis konstanta tunggal $B$ alih-alih $Bs + C$ pada pembilang pecahan berpenyebut kuadrat tak tereduksi $(s^2 + \omega^2)$.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan orde empat dengan gaya langkah dan impuls</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan ODE orde empat berkoefisien sederhana seperti $y^{(4)} - y = g(t)$ atau $y^{(4)} + 4y = g(t)$ yang memiliki simetri faktorisasi rapi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan polinomial orde empat khas ($s^4 - a^4$ atau $s^4 + 4a^4$) dan memulihkan fungsi waktu kombinasi hiperbolik serta trigonometri bertunda [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran $s^4 - a^4 = (s-a)(s+a)(s^2+a^2)$; penggunaan fungsi $\sinh$ dan $\cosh$ pada invers $\frac{a}{s^2-a^2}$ dan $\frac{s}{s^2-a^2}$; identitas Sophie Germain $s^4 + 4a^4 = (s^2+2as+2a^2)(s^2-2as+2a^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan hiperbolik: $\mathcal{L}\{\sinh(at)\} = \frac{a}{s^2 - a^2}$ dan $\mathcal{L}\{\cosh(at)\} = \frac{s}{s^2 - a^2}$ ($s > |a|$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{2a^2}{s^4 - a^4} = \frac{1}{s^2 - a^2} - \frac{1}{s^2 + a^2}$, sehingga $\mathcal{L}^{-1}\left\{\frac{2a^3 e^{-cs}}{s^4 - a^4}\right\} = u_c(t)[\sinh(a(t-c)) - \sin(a(t-c))]$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y^{(4)} - y = 2\delta(t - 1)$ dengan $y(0)=y'(0)=y''(0)=y'''(0)=0$. $Y(s) = \frac{2e^{-s}}{s^4 - 1} = e^{-s}\left(\frac{1}{s^2-1} - \frac{1}{s^2+1}\right)$. Solusi: $y(t) = u_1(t)[\sinh(t-1) - \sin(t-1)]$. Cek lompatan di $t=1^+$: $y=y'=y''=0$, $y'''(1^+) = \cosh(0) + \cos(0) = 2$ (cocok dengan koefisien impuls!). Latihan: selesaikan $y^{(4)} - 16y = 32\delta(t-2)$, syarat awal nol.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada polinomial orde empat yang dapat difaktorkan secara analitik tanpa metode numerik akar polinomial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kemampuan invers fungsi hiperbolik Buku 13 dengan respon impuls orde empat; menguatkan intuisi lompatan turunan tertinggi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan tanda $\sinh(t) - \sin(t)$ atau lupa bahwa pada impuls orde $n$, turunan ke-$(n-1)$ yang melompat sebesar $I$.</p>
  </details>

  <details>
  <summary><h3>D. Akar real berulang orde tinggi $(s + r)^k$</h3></summary>

  <p><strong>Catatan:</strong> Menangani persamaan seperti $y''' + 3y'' + 3y' + y = g(t)$ yang menghasilkan faktor pangkat tiga $(s + 1)^3$ pada penyebut.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pasangan $\mathcal{L}^{-1}\{\frac{k!}{(s+r)^{k+1}}\} = t^k e^{-rt}$ dan pergeseran waktu pada input langkah atau impuls [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Ekspansi pecahan parsial untuk $\frac{1}{s(s+r)^3}$; penggunaan pergeseran-$s$ pada suku $1/(s+r)^k$; pola umum respons untuk $y^{(n)} + \dots = I\delta(t-c)$ dengan akar tunggal $r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $k = 0, 1, 2, \dots$: $\mathcal{L}^{-1}\left\{\frac{1}{(s+r)^{k+1}}\right\} = \frac{t^k}{k!} e^{-rt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{s(s+1)^3} = \frac{1}{s} - \frac{1}{s+1} - \frac{1}{(s+1)^2} - \frac{1}{(s+1)^3}$ [S2]. Cek samakan penyebut: $(s+1)^3 - s(s+1)^2 - s(s+1) - s = (s^3+3s^2+3s+1) - (s^3+2s^2+s) - (s^2+s) - s = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' + 3y'' + 3y' + y = 2 u_3(t)$, syarat awal nol. Solusi langsung: $y(t) = 2 u_3(t)\left[1 - e^{-(t-3)} - (t-3)e^{-(t-3)} - \frac{(t-3)^2}{2}e^{-(t-3)}\right]$. Cek di $t=3^+$: $y=0$, $y'=2(1-1)=0$, $y''=2(1-1)=0$. Latihan: selesaikan $y''' + 6y'' + 12y' + 8y = 4\delta(t-1)$, syarat awal nol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu akar berulang hingga multiplisitas $3$ atau $4$; metode matriks/ruang keadaan untuk sistem orde tinggi menjadi milik Buku 16.</p>
  <h4>Keterkaitan</h4><p>Memperluas kasus akar kembar orde dua Bab 7B ke orde tiga dan empat dengan verifikasi identitas aljabar.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi koefisien $\frac{1}{(s+r)^3}$ dengan $2!$ saat mencari invers sehingga menghasilkan $t^2 e^{-rt}$ alih-alih $\frac{1}{2}t^2 e^{-rt}$.</p>
  </details>

  <details>
  <summary><h3>E. Strategi verifikasi solusi orde tinggi</h3></summary>

  <p><strong>Catatan:</strong> Merancang protokol uji cepat untuk memverifikasi solusi ODE orde $n \ge 3$ tanpa harus menghitung semua turunan pada setiap kasus.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek syarat awal $y(0), \dots, y^{(n-1)}(0)$, kontinuitas di $t = c$, lompatan turunan ke-$(n-1)$ untuk impuls, dan batas tunak $t \to \infty$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Uji derajat awal ekspansi deret Taylor $y(t)$ di $t = c^+$; hubungan $\Delta y^{(n-1)}(c) = I/a_n$ untuk gaya $I\delta(t-c)$; uji keseimbangan konstanta $a_0 y_{ss} = g_{ss}$ bila seluruh akar di separuh bidang kiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ODE $a_n y^{(n)} + \dots + a_0 y = I\delta(t - c)$ dengan $c > 0$, turunan $y, y', \dots, y^{(n-2)}$ kontinu di $t = c$, sementara $y^{(n-1)}(c^+) - y^{(n-1)}(c^-) = I/a_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji nilai tunak untuk gaya langkah $A u_c(t)$ (jika seluruh akar memiliki bagian real negatif): $\lim_{t\to\infty} y(t) = A / a_0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 8D ($y'''+3y''+3y'+y = 2u_3(t)$), $a_0 = 1$ dan $A = 2$, sehingga batas tunak harus $2/1 = 2$ (cocok dengan $2(1 - 0) = 2$). Pada Contoh 8C ($y^{(4)}-y = 2\delta(t-1)$), $n=4, a_4=1, I=2$, sehingga $y'''(1^+)-y'''(1^-) = 2$ (terbukti). Latihan: lakukan uji serupa pada hasil Latihan 8B.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfungsi sebagai alat verifikasi mandiri solusi analitik; uji kestabilan kutub umum dibahas pada Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mempersiapkan analisis pembebanan diskontinu bertahap (Bab 9) serta sifat lompatan impuls (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\lim_{t\to\infty} y(t) = A/a_0$ pada sistem yang memiliki akar di sumbu imajiner atau separuh bidang kanan (seperti $y^{(4)} - y$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pembebanan diskontinu bertahap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji MNA dengan lebih dari satu waktu transisi ($c_1 < c_2 < \dots$), termasuk beban bertangga naik-turun, pulsa ganda berjarak, beban trapesium, dan pengantar fungsi periodik persegi.</p>

  <details>
  <summary><h3>A. Prinsip superposisi untuk multi-waktu tunda</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan respons sistem terhadap gaya $g(t) = \sum_{k=1}^m g_k(t) u_{c_k}(t)$ menjadi penjumlahan respons masing-masing komponen bertunda.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun solusi sistem terhadap input multi-tahap dengan memanfaatkan respons satuan (step response) sekali hitung lalu menggesernya ke tiap $c_k$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Linearitas dan invarian waktu (LTI); menghitung respons dasar $s(t) = \mathcal{L}^{-1}\{\frac{1}{s P(s)}\}$ hanya satu kali; menyusun $y(t) = \sum_k \Delta A_k s(t - c_k) u_{c_k}(t)$ untuk gaya tangga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $s(t)$ adalah solusi keadaan-nol untuk input $u_0(t) = 1$, maka untuk $g(t) = \sum_{k=1}^m \Delta A_k u_{c_k}(t)$ solusinya adalah jumlah geser $s(t - c_k) u_{c_k}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y(t) = \sum_{k=1}^m \Delta A_k\, u_{c_k}(t)\, s(t - c_k)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem $y' + 2y = g(t)$ memiliki respons langkah satuan $s(t) = \frac{1}{2}(1 - e^{-2t})$. Jika diberi tangga $g(t) = 4 u_1(t) + 6 u_3(t) - 10 u_5(t)$, langsung diperoleh $y(t) = 2 u_1(t)(1 - e^{-2(t-1)}) + 3 u_3(t)(1 - e^{-2(t-3)}) - 5 u_5(t)(1 - e^{-2(t-5)})$. Cek ekor $t \ge 5$: $2 + 3 - 5 = 0$. Latihan: susun solusi untuk $g(t) = 2 - 2u_2(t) + 4u_4(t)$ pada sistem yang sama.</p>
  <h4>Batas Cakupan</h4><p>Prinsip superposisi ini berlaku khusus untuk persamaan linier koefisien konstan (invarian waktu); sistem nonlinier di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3E (tangga multi-selang) dengan Bab 6B (respon keadaan-nol); menghemat waktu hitung dibanding mengerjakan pecahan parsial berulang.</p>
  <h4>Kesalahan umum</h4><p>Melakukan dekomposisi pecahan parsial berulang untuk tiap suku $e^{-c_k s}$ secara terpisah padahal struktur $\frac{1}{s P(s)}$ identik.</p>
  </details>

  <details>
  <summary><h3>B. Beban tangga naik lalu turun bertahap</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan skenario pengisian atau pembebanan bertingkat (misalnya beban listrik atau gaya mekanik naik di $t=1$, naik lagi di $t=2$, lalu turun ke nol di $t=4$).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung profil respon $y(t)$ pada empat selang berturut-turut dan menemukan selang di mana keluaran mencapai nilai puncak [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Konstruksi gaya tangga naik-turun; komputasi respon via Bab 9A; identifikasi apakah keluaran sempat mendekati keadaan tunak di tiap selang dibanding konstanta waktu $\tau = 1/a$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu sistem orde satu $y' + ay = g(t)$ adalah $\tau = 1/a$. Pada durasi selang $\Delta t$, respon menempuh $(1 - e^{-\Delta t / \tau})$ dari selisih menuju nilai tunak baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $t \in [c_k, c_{k+1})$ untuk beban tangga konstan, respon bersifat eksponensial menuju nilai target $g(c_k)/a$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y' + y = 2 u_0(t) + 3 u_2(t) - 5 u_4(t)$, $y(0)=0$. Solusi $y(t) = 2(1-e^{-t}) + 3u_2(t)(1-e^{-(t-2)}) - 5u_4(t)(1-e^{-(t-4)})$. Evaluasi: $y(2) = 2(1-e^{-2}) \approx 1{,}729$; $y(4) = 2(1-e^{-4}) + 3(1-e^{-2}) \approx 4{,}557$ (puncak); untuk $t > 4$, $y(t)$ meluruh eksponensial $4{,}557 e^{-(t-4)}$. Latihan: hitung $y(1), y(3), y(5)$ jika beban diubah menjadi $4 u_1(t) - 4 u_3(t)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi bertahap di tiap simpul waktu; perbandingan lengkap antara selang dilakukan sistematis di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung rumus superposisi Bab 9A pada profil beban teknik dasar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran langsung meloncat instan ke nilai tunak baru tanpa mempertimbangkan peluruhan eksponensial $e^{-a(t-c_k)}$.</p>
  </details>

  <details>
  <summary><h3>C. Pulsa ganda berjarak (double pulse)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis efek dua pulsa persegi yang terpisah waktu istirahat $T_d$ terhadap respons sisa dari pulsa pertama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ekspresi gaya pulsa ganda, menghitung responsnya, dan menentukan apakah pulsa kedua memperkuat atau meredam simpangan sistem [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Definisi $g(t) = A[u_0(t)-u_w(t)] + A[u_d(t)-u_{d+w}(t)]$ dengan $d > w$; superposisi dengan sistem orde satu (selalu menumpuk) vs. orde dua tak teredam (bisa saling menghilangkan jika tepat fase!).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua pulsa berlebar $w$ dan jarak awal-ke-awal $d > w$, total energi yang masuk sangat bergantung pada fase osilator $\omega_0 d$ saat pulsa kedua tiba.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada osilator $y'' + \omega_0^2 y = A[u_0 - u_w + u_d - u_{d+w}]$, faktor penguat atau peredam bergantung pada selisih sudut $d$ terhadap kelipatan setengah periode $\pi/\omega_0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + y = [u_0(t) - u_\pi(t)] + [u_{2\pi}(t) - u_{3\pi}(t)]$ (dua pulsa positif pada $[0,\pi)$ dan $[2\pi, 3\pi)$). Untuk pulsa pertama pada $[0,\pi)$ saja: $y_1(t) = (1-\cos t) - u_\pi(t)(1+\cos t)$, yang bernilai $-2\cos t$ untuk $t \ge \pi$. Jika pulsa positif kedua datang di $[2\pi, 3\pi]$, untuk $t\ge 3\pi$ ia menambah $-2\cos(t-2\pi) = -2\cos t$, sehingga total menjadi $-4\cos t$ (amplitudo berlipat ganda). Latihan: uji bila pulsa kedua datang di $[\pi, 2\pi]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau dua pulsa; deretan pulsa berulang tak hingga dibahas pada Bab 9E.</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil Bab 7E tentang penghentian pulsa tunggal menuju penumpukan dua pulsa berfase.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa tanda fase $\cos(t - 2\pi)$ atau $\cos(t - \pi)$ saat menjumlahkan respon pulsa kedua di atas sisa respon pulsa pertama.</p>
  </details>

  <details>
  <summary><h3>D. Beban trapesium dan segitiga pada MNA orde dua</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA yang sisi kanannya berbentuk pulsa trapesium atau segitiga menggunakan respons tanjakan satuan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan solusi respon paksa terhadap beban berbentuk trapesium/segitiga dengan hanya menghitung satu respons tanjakan $r_s(t) = \mathcal{L}^{-1}\{\frac{1}{s^2 P(s)}\}$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Penggunaan ulang bentuk gaya trapesium dari Bab 3B; komputasi respon tanjakan dasar $r_s(t)$; superposisi empat suku bertunda; pengecekan kelanjutan $y, y', y''$ di setiap sudut beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila input $g(t)$ berupa fungsi kontinu (tanjakan/segitiga) pada ODE orde dua, maka $y, y'$, dan bahkan $y''$ seluruhnya kontinu di titik sudut $t_k$ (hanya $y'''$ yang melompat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $r_s(t) = \mathcal{L}^{-1}\left\{\frac{1}{s^2 P(s)}\right\}$, maka untuk $g(t) = \sum_k \Delta m_k (t - t_k) u_{t_k}(t)$ berlaku $y(t) = \sum_k \Delta m_k u_{t_k}(t) r_s(t - t_k)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + y = t - 2(t-1)u_1(t) + (t-2)u_2(t)$ (pulsa segitiga tinggi $1$ pada $[0,2]$), syarat awal nol. Respons tanjakan dasar: $\mathcal{L}^{-1}\{\frac{1}{s^2(s^2+1)}\} = t - \sin t$. Solusi: $y(t) = (t - \sin t) - 2u_1(t)[(t-1)-\sin(t-1)] + u_2(t)[(t-2)-\sin(t-2)]$. Untuk $t \ge 2$, bagian linier $t - 2(t-1) + (t-2) = 0$ saling meniadakan, menyisakan osilasi bebas murni. Latihan: selesaikan $y' + y = t - (t-1)u_1(t) - u_2(t)$, $y(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada beban kontinu piecewise linier; beban dengan lompatan tajam dibahas di Bab 9A-9C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung konstruksi trapesium Bab 3B dengan konsep respon superposisi Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung koefisien sudut $(m_k - m_{k-1})$ sehingga suku linier $t$ tidak saling meniadakan setelah beban kembali ke nol.</p>
  </details>

  <details>
  <summary><h3>E. Deretan pulsa persegi periodik hingga dan tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Memakai rumus fungsi periodik dari Buku 13 bersama fungsi langkah $u_c(t)$ untuk menulis transformasi gelombang kotak dan membandingkannya dengan deret pulsa berhingga.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\mathcal{L}\{g(t)\} = \frac{1}{1 - e^{-sT}} \int_0^T e^{-st} g(t)\,dt$ untuk gelombang kotak dan menguraikannya menjadi penjumlahan eksponensial tergeser [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Gelombang kotak bernilai $A$ di $[0, T/2)$ dan $0$ di $[T/2, T)$; pemfaktoran $\frac{A(1 - e^{-sT/2})}{s(1 - e^{-sT})} = \frac{A}{s(1 + e^{-sT/2})}$; ekspansi deret geometri $1/(1+e^{-sT/2}) = \sum_{n=0}^\infty (-1)^n e^{-nsT/2}$ untuk invers per selang.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $T$ menyatakan periode gelombang dan $\frac{1}{1 - e^{-sT}}$ adalah faktor pengulangan periodik pada domain $s$ ($s > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gelombang kotak (meander) periode $T$: $G(s) = \frac{A(1 - e^{-sT/2})}{s(1 - e^{-sT})} = \frac{A}{s(1 + e^{-sT/2})}$, dengan ekspansi invers $\sum_{n=0}^\infty (-1)^n A u_{nT/2}(t)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $y' + y = g(t)$ ($y(0)=0$) dengan gelombang kotak $A=1, T=2$: $Y(s) = \frac{1}{s(s+1)(1+e^{-s})} = \left(\frac{1}{s} - \frac{1}{s+1}\right)\sum_{n=0}^\infty (-1)^n e^{-ns}$. Maka $y(t) = \sum_{n=0}^\infty (-1)^n u_n(t)(1 - e^{-(t-n)})$. Untuk sembarang $t$ berhingga, jumlahan ini selalu berhingga. Latihan: tuliskan 3 suku pertama untuk $y'' + 4y = g(t)$ dengan $A=2, T=2\pi$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami deret Fourier atau analisis harmonik; fokus pada representasi deret langkah Laplace untuk waktu $t$ berhingga.</p>
  <h4>Keterkaitan</h4><p>Menjembatani materi fungsi periodik Buku 13 dengan teknik pulsa ganda Bab 9C serta mempersiapkan kajian rangkaian saklar berdenyut di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ekspansi deret geometri tidak konvergen padahal untuk setiap $s > 0$ berlaku $|e^{-sT/2}| < 1$ dan pada ranah waktu hanya suku dengan $nT/2 \le t$ yang aktif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pembebanan impuls pada sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji penyelesaian MNA dengan gaya impuls Dirac $\delta(t - c)$ pada sistem orde satu maupun orde dua, membuktikan hubungan impuls dengan lompatan kecepatan sesaat, serta membedakan kasus $c > 0$ dan $c = 0$.</p>

  <details>
  <summary><h3>A. Respon impuls pada sistem orde satu</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan $y' + ay = I\,\delta(t - c)$ dan menafsirkan lonjakan instan nilai $y(t)$ sebesar $I$ tepat di $t = c$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan solusi sistem orde satu berinput impuls dan memverifikasi bahwa besar lompatan $y(c^+) - y(c^-)$ tepat sama dengan kekuatan impuls $I$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Transformasi $Y(s) = \frac{y(0) + I e^{-cs}}{s + a}$; invers langsung $y(t) = y(0)e^{-at} + I u_c(t) e^{-a(t-c)}$; lompatan diskontinu pada $y$ (berbeda dari orde dua yang kontinu).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ODE orde satu $y' + ay = I\,\delta(t-c)$ dengan $c > 0$, solusi $y(t)$ mengalami lompatan sebesar $I$ di $t = c$ lalu meluruh dengan konstanta waktu $\tau = 1/a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y(t) = y(0) e^{-at} + I u_c(t) e^{-a(t-c)}$, dengan $y(c^+) - y(c^-) = I e^0 = I$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y' + 3y = 5\delta(t - 2)$ dengan $y(0) = 1$. Solusi: $y(t) = e^{-3t} + 5 u_2(t) e^{-3(t-2)}$. Cek: $y(2^-) = e^{-6}$, $y(2^+) = e^{-6} + 5$, sehingga lompatan $= 5$. Untuk $t > 2$, $y(t)$ meluruh menuju $0$. Latihan: selesaikan $2y' + y = 6\delta(t-4)$ dengan $y(0) = 3$ dan hitung besar lompatan $y$ di $t = 4$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada respon orde satu langsung; interpretasi impuls dalam rangkaian RC/RL dikerjakan lebih lanjut pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pasangan Bab 5A pada kerangka MNA Bab 6; menjadi kontras langsung dengan kontinuitas posisi pada orde dua Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $I$ dengan koefisien $a_1$ bila persamaan berbentuk $a_1 y' + a_0 y = I\delta(t-c)$ (lompatan seharusnya $I/a_1$).</p>
  </details>

  <details>
  <summary><h3>B. Respon impuls pada sistem orde dua dan lompatan kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan $m y'' + b y' + k y = I\,\delta(t - c)$ serta membuktikan bahwa posisi $y$ tetap kontinu sementara kecepatan $y'$ melompat sebesar $I/m$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung solusi orde dua berinput impuls untuk ketiga kasus redaman dan menafsirkan impuls sebagai pemberian kecepatan awal baru $\Delta y'(c) = I/m$ [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Transformasi $Y(s) = Q(s)/P(s) + I e^{-cs}/P(s)$; bukti kontinuitas $y(c^-) = y(c^+)$; bukti lompatan $y'(c^+) - y'(c^-) = I/m$; ekivalensi fisik dengan syarat awal kecepatan pada $t = c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m y'' + b y' + k y = I\,\delta(t-c)$ ($c > 0$), berlaku $\Delta y(c) = 0$ dan $\Delta y'(c) = I/m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Y(s) = \frac{(ms+b)y(0) + my'(0) + I e^{-cs}}{ms^2 + bs + k}$ [S1]. Khusus untuk pegas tak teredam $y'' + \omega_0^2 y = I\delta(t-c)$ (syarat awal nol): $y(t) = \frac{I}{\omega_0} u_c(t) \sin(\omega_0(t-c))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + 4y = 6\delta(t - \pi)$, $y(0)=1, y'(0)=0$. $Y(s) = \frac{s}{s^2+4} + \frac{6 e^{-\pi s}}{s^2+4}$. Solusi: $y(t) = \cos(2t) + 3 u_\pi(t) \sin(2(t-\pi))$. Cek di $t=\pi$: $y(\pi^-)=1, y(\pi^+)=1$ (kontinu); $y'(\pi^-)=0, y'(\pi^+)=0 + 6\cos(0) = 6$ (melompat sebesar $I/m = 6/1$). Latihan: selesaikan $y'' + 2y' + 5y = 4\delta(t-2)$, syarat awal nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas impuls tunggal $c > 0$; impuls di $t = 0$ dan rangkaian impuls ganda diulas pada Bab 10C-10D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 10A ke orde dua; membuktikan secara analitik argumen impuls momentum yang diperkenalkan secara fisis di Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan posisi $y(t)$ ikut melompat di $t = c$ pada sistem orde dua, padahal hanya kecepatan $y'(t)$ yang melompat.</p>
  </details>

  <details>
  <summary><h3>C. Kasus khusus impuls di $t = 0$</h3></summary>

  <p><strong>Catatan:</strong> Membedakan konvensi syarat awal $0^-$ dan $0^+$ saat gaya $I\,\delta(t)$ bekerja tepat pada waktu awal $t = 0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA dengan $g(t) = I\,\delta(t)$ secara konsisten baik dengan syarat awal pra-impuls ($0^-$) maupun syarat awal pasca-impuls ($0^+$) [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Konvensi $0^-$: masukkan $I\delta(t)$ di ruas kanan ($\mathcal{L}\{\delta(t)\}=1$) dan pakai $y(0^-), y'(0^-)$; konvensi $0^+$: abaikan $\delta(t)$ di ruas kanan tetapi naikkan $y'(0^+) = y'(0^-) + I/m$; pembuktian kedua cara identik untuk $t > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $y(0^-), y'(0^-)$ adalah kondisi sistem sesaat sebelum pukulan di $t = 0$, sedangkan $y(0^+), y'(0^+)$ adalah kondisi sesaat setelah pukulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $y'' + \omega_0^2 y = I\delta(t)$ dengan $y(0^-)=0, y'(0^-)=0$: metode $0^-$ memberi $Y(s) = \frac{I}{s^2+\omega_0^2} \implies y(t) = \frac{I}{\omega_0}\sin(\omega_0 t)$. Metode $0^+$ memberi ODE homogen dengan $y(0^+)=0, y'(0^+)=I$, hasil identik [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $2y'' + 8y = 6\delta(t)$, $y(0^-)=1, y'(0^-)=0$. Metode $0^-$: $(2s^2+8)Y - 2s = 6 \implies Y(s) = \frac{s+3}{s^2+4} \implies y(t) = \cos(2t) + \frac{3}{2}\sin(2t)$ ($t > 0$). Cek pasca-impuls: $y(0^+)=1, y'(0^+)=3 = 0 + 6/2$. Latihan: ulangi untuk $y' + 4y = 10\delta(t)$ dengan $y(0^-)=2$ dan temukan $y(0^+)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas turunan impuls $\delta'(t)$ di $t = 0$ yang menghasilkan lompatan posisi pada orde dua.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan penjelasan konsistensi konvensi $0^-$ yang dibuka pada Bab 5D; sangat penting saat membaca definisi respon impuls $h(t)$ di Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan impuls $I\delta(t)$ di ruas kanan sekaligus menambahkan $I/m$ ke syarat awal $y'(0^+)$, yang menyebabkan efek impuls terhitung dua kali.</p>
  </details>

  <details>
  <summary><h3>D. Kombinasi beberapa impuls pada waktu berbeda</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA yang menerima pukulan beruntun $I_1\delta(t-c_1) + I_2\delta(t-c_2) + \dots$, termasuk kasus impuls kedua yang menghentikan osilasi secara total.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi waktu dan besar impuls kedua yang tepat untuk memperkuat atau mematikan gerak sistem osilator [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Superposisi respon impuls bertunda; penghentian osilasi (deadbeat/canceling impulse) pada $t = \pi/\omega_0$ atau $2\pi/\omega_0$; analisis tiga selang pada dua impuls.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem tak teredam $y'' + \omega_0^2 y = I_1\delta(t-c_1) + I_2\delta(t-c_2)$, impuls kedua mematikan gerak bila ia tiba saat $y(c_2)=0$ dan tepat membatalkan kecepatan $y'(c_2^-)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y'' + \omega_0^2 y = I\delta(t) - I\delta(t - 2\pi/\omega_0)$: untuk $t > 2\pi/\omega_0$, $\sin(\omega_0 t) - \sin(\omega_0 t - 2\pi) = 0$ sehingga sistem berhenti diam total [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + 4y = 2\delta(t) + 2\delta(t - \pi/2)$, $y(0^-)=y'(0^-)=0$. Solusi: $y(t) = \sin(2t) + u_{\pi/2}(t)\sin(2(t-\pi/2)) = \sin(2t) - u_{\pi/2}(t)\sin(2t)$. Untuk $t > \pi/2$, $y(t) = 0$ (berhenti total!). Cek di $t=\pi/2$: $y=\sin\pi=0$, $y'((\pi/2)^-)=2\cos\pi=-2$, impuls $+2$ menaikkan $y'$ menjadi $0$. Latihan: tentukan $I_2$ agar impuls di $t = \pi/4$ mematikan gerak pada kasus yang berbeda.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada jumlah impuls berhingga; pembebanan impuls periodik tak hingga dibahas singkat hanya sebagai konsep pengayaan pada soal.</p>
  <h4>Keterkaitan</h4><p>Memakai Bab 10B dan Bab 10C bersama prinsip superposisi Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menulis $I_2 = -I_1$ untuk menghentikan osilator pada $t = \pi/\omega_0$ padahal di setengah periode kecepatan sudah berbalik tanda sehingga dibutuhkan $I_2 = +I_1$.</p>
  </details>

  <details>
  <summary><h3>E. Campuran gaya langkah dan impuls sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA yang menerima pembebanan gabungan $A u_a(t) + I\,\delta(t - b)$ (seperti pegas yang diberi beban tetap lalu dipukul sesaat).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani kedua jenis ketakmulusan dalam satu persamaan dan mengaudit kontinuitas maupun lompatan di kedua titik transisi $a$ dan $b$ [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pemisahan $Y(s)$ menjadi blok $Q(s)$, blok $e^{-as}/(sP(s))$, dan blok $e^{-bs}/P(s)$; uji kontinuitas $y$ dan $y'$ di $t = a$ (langkah) vs. uji lompatan $y'$ di $t = b$ (impuls).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ODE orde dua, di titik gaya langkah ($t = a$) berlaku $\Delta y = 0, \Delta y' = 0$, sedangkan di titik impuls ($t = b$) berlaku $\Delta y = 0, \Delta y' = I/m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Y(s) = \frac{Q(s)}{P(s)} + \frac{A e^{-as}}{s P(s)} + \frac{I e^{-bs}}{P(s)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + y = u_1(t) + 2\delta(t - 3)$, $y(0)=y'(0)=0$. $Y(s) = \frac{e^{-s}}{s(s^2+1)} + \frac{2e^{-3s}}{s^2+1}$. Solusi: $y(t) = u_1(t)[1 - \cos(t-1)] + 2 u_3(t)\sin(t-3)$. Cek di $t=1$: $y, y'$ kontinu. Cek di $t=3$: $y$ kontinu, $\Delta y' = 2\cos(0) = 2$. Latihan: selesaikan $y'' + 2y' + y = 4 u_0(t) - 3\delta(t-2)$, syarat awal nol.</p>
  <h4>Batas Cakupan</h4><p>Mencakup kasus $a \ne b$; apabila $a = b$, perubahan $\Delta y'$ tetap murni akibat komponen impuls karena komponen langkah tidak menyumbang lompatan kecepatan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh hasil Bab 7 (langkah) dan Bab 10 (impuls); menjadi acuan langsung untuk soal latihan Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan salah satu syarat uji di titik berbeda atau menerapkan pecahan parsial $\frac{A}{sP(s)}$ pada suku impuls $\frac{I}{P(s)}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Menafsirkan solusi di tiap selang</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan ulang solusi berbentuk $u_c(t)$ ke dalam notasi fungsi terbagi per selang, memverifikasi kehalusan ($C^0, C^1$), serta mendeteksi nilai ekstrem dan batas waktu fisik.</p>

  <details>
  <summary><h3>A. Mengembalikan bentuk $u_c(t)$ ke definisi sepotong</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan ekspresi Laplace panjang yang memuat beberapa $u_{c_k}(t)$ menjadi potongan eksplisit $y_1(t), y_2(t), \dots$ di setiap selang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang solusi berbentuk $u_c(t)$ menjadi fungsi terbagi yang rapi tanpa kesalahan pengaktifan atau penjumlahan suku [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Pengurutan titik transisi $0 < c_1 < c_2 < \dots$; evaluasi nilai tiap $u_{c_k}(t)$ ($0$ atau $1$) pada setiap selang; penggabungan suku-suku eksponensial atau trigonometri yang sejenis.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi dalam bentuk langkah selalu dapat dikembalikan ke bentuk sepotong: pada selang $[c_k, c_{k+1})$, aktifkan hanya seluruh $u_{c_j}(t)$ dengan $j \le k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $y(t) = y_0(t) + \sum_{j=1}^m u_{c_j}(t) w_j(t)$, maka untuk $t \in [c_k, c_{k+1})$ berlaku $y(t) = y_0(t) + \sum_{j=1}^k w_j(t)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y(t) = 2(1-e^{-t}) + 3u_1(t)(1-e^{-(t-1)}) - 5u_3(t)(1-e^{-(t-3)})$. Untuk $[0,1)$: $2 - 2e^{-t}$; untuk $[1,3)$: $5 - (2 + 3e)e^{-t}$; untuk $[3,\infty)$: $(5e^3 - 3e - 2)e^{-t}$. Bentuk sepotong ini jauh lebih mudah digambar dan ditafsirkan. Latihan: tulis bentuk sepotong untuk $y(t) = \sin t + u_\pi(t)\sin(t-\pi) - u_{2\pi}(t)\sin(t-2\pi)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengembalian representasi dan penyederhanaan aljabar; analisis grafik numerik detail bukan tujuan utama.</p>
  <h4>Keterkaitan</h4><p>Kebalikan langsung dari proses konversi di Bab 3; sangat dibutuhkan untuk menginterpretasikan hasil Bab 7 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku $u_1(t) w_1(t)$ otomatis mati saat memasuki selang $[3, \infty)$ padahal $u_1(t)$ tetap bernilai $1$ untuk semua $t \ge 1$.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan kontinuitas fungsi dan turunannya di simpul</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan tingkat kehalusan solusi ($C^{-1}$, $C^0$, $C^1$, $C^2$) di setiap titik waktu transisi berdasarkan orde ODE dan jenis gaya luar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi sebelum menghitung dan memeriksa sesudah menghitung apakah $y, y', y''$ kontinu atau melompat di titik $t = c$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Aturan kehalusan: gaya tanjakan kontinu ($C^0$) pada ODE orde $n$ memberi $y \in C^n$; gaya langkah ($C^{-1}$) memberi $y \in C^{n-1}$; gaya impuls $\delta$ memberi $y \in C^{n-2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika fungsi $y$ memiliki turunan hingga orde $p$ yang kontinu di $t = c$, maka $y$ bertipe $C^p$ di $c$. Nilai lompatan $\Delta y^{(p+1)}(c) = y^{(p+1)}(c^+) - y^{(p+1)}(c^-)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a_n y^{(n)} + \dots + a_0 y = g(t)$: bila $g$ punya lompatan $\Delta g$ di $c$, maka $\Delta y^{(n)}(c) = \Delta g / a_n$. Bila $g$ memuat $I\delta(t-c)$, maka $\Delta y^{(n-1)}(c) = I / a_n$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $y'' + 3y' + 2y = 4u_2(t)$, $n=2$ dan gaya berupa langkah. Maka $y(2)$ kontinu, $y'(2)$ kontinu, tetapi $y''(2^+) - y''(2^-) = 4/1 = 4$. Verifikasi dari Contoh 7A ($y = u_2[2 - 4e^{-(t-2)} + 2e^{-2(t-2)}]$): $y''(2^+) = -4 + 8 = 4$ dan $y''(2^-) = 0$. Latihan: tentukan turunan pertama mana yang melompat dan berapa besarnya untuk $2y''' + y = 6 u_1(t) + 4\delta(t-3)$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada ODE linier dengan koefisien konstan dan gaya berhingga atau impuls Dirac tunggal.</p>
  <h4>Keterkaitan</h4><p>Memperluas uji verifikasi Bab 6E dan Bab 8E menjadi aturan klasifikasi kehalusan yang menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menuntut $y''$ ikut kontinu di $t = c$ ketika gaya luar berupa fungsi langkah $u_c(t)$ pada persamaan orde dua.</p>
  </details>

  <details>
  <summary><h3>C. Mencari waktu dan nilai maksimum respon antar-selang</h3></summary>

  <p><strong>Catatan:</strong> Menentukan titik stasioner $y'(t) = 0$ di dalam setiap selang terbuka maupun nilai batas di simpul $c_k$ untuk menemukan simpangan maksimum global.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu puncak $t_{\max}$ dan amplitudo puncak $y_{\max}$ dari solusi sepotong dengan memeriksa setiap selang satu per satu [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Uji turunan $y'(t) = 0$ per selang dan saring hanya akar yang jatuh di dalam selang tersebut; evaluasi titik batas $0, c_1, c_2, \dots$; bandingkan semua kandidat ekstrem; cek batas $t \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekstrem global dari fungsi kontinu pada $[0, \infty)$ dapat terjadi di titik kritis dalam selang terbuka, di titik simpul $c_k$, atau di batas $t = 0$ dan $t \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem orde dua teredam kurang dengan langkah $A u_0(t)$: puncak pertama terjadi saat $\omega_d t_p = \pi$, yaitu $t_p = \pi/\omega_d$ dengan $y_{\max} = y_{ss}(1 + e^{-\alpha \pi/\omega_d})$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Contoh 7C ($y'' + 2y' + 5y = 5 u_3(t)$), $\alpha = 1, \omega_d = 2, y_{ss} = 1$. Cek turunan untuk $t > 3$: $y'(t) = \frac{5}{2} e^{-(t-3)} \sin(2(t-3)) = 0$ di $t = 3 + \pi/2 \approx 4{,}571$. Nilai puncak $y(3+\pi/2) = 1 - e^{-\pi/2}(-1) = 1 + e^{-\pi/2} \approx 1{,}208$. Latihan: cari nilai puncak untuk $y' + y = 3[u_0(t) - u_2(t)]$, $y(0) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekstraksi kuantitatif puncak dari solusi tertutup; optimasi parameter desain kontrol merupakan bagian Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menggunakan bentuk sepotong Bab 11A; sering dipakai untuk memverifikasi batas tegangan/simpangan aman pada studi kasus Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil akar dari $y'(t) = 0$ pada potongan $y_2(t)$ yang justru berada di luar selang $[c_1, c_2)$ sehingga bukan titik stasioner fungsi yang sebenarnya.</p>
  </details>

  <details>
  <summary><h3>D. Perilaku jangka panjang dan keadaan tunak</h3></summary>

  <p><strong>Catatan:</strong> Menentukan apakah respon akhir $y(t)$ menuju nol, konstanta tetap, osilasi periodik, atau membesar tak terbatas saat $t \to \infty$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi sifat asimtotik dari potongan terakhir ($t \ge c_m$) hanya dari akar $P(s)$ dan ekor gaya luar $g(t)$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Kasus pulsa berhingga ($g = 0$ untuk $t \ge c_m$): meluruh ke $0$ bila semua akar di kiri, berosilasi tetap bila akar di sumbu imajiner; kasus beban langkah akhir $A_{\text{akhir}}$: menuju $A_{\text{akhir}}/a_0$ bila sistem stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai akhir tunak ada dan sama dengan $\lim_{t\to\infty} y(t) = \lim_{s\to 0^+} s Y(s)$ hanya jika semua kutub $s Y(s)$ memiliki bagian real negatif (kecuali kutub tunggal di $s = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada gaya akhir tetap $g(t) = A_{\text{akhir}}$ ($t \ge c_m$) dan semua akar $P(s)$ berbagian real negatif: $\lim_{t\to\infty} y(t) = A_{\text{akhir}}/a_0$, dengan catatan $\lim_{s\to 0} e^{-cs} = 1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $y'' + 3y' + 2y = 5u_1(t) - 2u_4(t)$, $A_{\text{akhir}} = 5 - 2 = 3$ dan $a_0 = 2$, sehingga $y(\infty) = 3/2$. Pada $y'' + 4y = 2[u_0(t)-u_\pi(t)]$, akar $\pm 2i$ di sumbu imajiner dan $A_{\text{akhir}} = 0$, sehingga tidak ada batas tunak tunggal (berosilasi atau diam sesuai fase). Latihan: tentukan perilaku $t \to \infty$ untuk $y' + 2y = 4u_1(t) + 3\delta(t-5)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai alat pembacaan kualitatif solusi yang sudah diperoleh; teorema stabilitas kutub lengkap dipelajari di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Teorema Nilai Akhir dari Buku 13 dengan kasus faktor eksponensial $e^{-cs}$ pada buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor $e^{-cs}$ sebagai $0$ alih-alih $1$ saat mengambil limit $s \to 0^+$.</p>
  </details>

  <details>
  <summary><h3>E. Sketsa kualitatif grafik lintas titik transisi</h3></summary>

  <p><strong>Catatan:</strong> Membuat panduan menggambar sketsa kurva $y(t)$ dari informasi titik awal, nilai di simpul $c_k$, kemiringan $y'(c_k)$, titik puncak, dan asimtot ekor.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sketsa kurva yang akurat secara kualitatif (sudut tajam, loncatan tegak, selubung peluruhan) langsung dari analisis analitik tanpa kalkulator grafik [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Menandai garis vertikal putus-putus di $t = c_k$; membedakan loncatan (titik penuh/kosong), patahan (sudut pada $y'$), dan sambungan halus ($C^1$); menggambar selubung eksponensial atau garis tunak putus-putus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sketsa solusi: titik loncat ditandai bulatan kosong dan penuh; sudut tajam menunjukkan $\Delta y' \ne 0$ (impuls orde dua); perubahan kelengkungan mendadak menunjukkan $\Delta y'' \ne 0$ (langkah orde dua).</p>
  <h4>Rumus &amp; prosedur</h4><p>Data wajib sketsa per selang: $(c_k, y(c_k))$, tanda $y'(t)$ (naik/turun), tanda $y''(t)$ (cekung atas/bawah), serta asimtot $y = y_{ss}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $y(t) = e^{-3t} + 5u_2(t)e^{-3(t-2)}$ (Contoh 10A): mulai di $(0, 1)$, meluruh cekung atas ke $(2, e^{-6} \approx 0{,}0025)$, melompat tegak ke $(2, 5{,}0025)$, lalu meluruh cepat menuju sumbu-$t$. Latihan: buat tabel data sketsa untuk solusi $y(t) = u_1(t)[1 - \cos(t-1)] + 2u_3(t)\sin(t-3)$ pada $t = 0, 1, 2, 3, 4$.</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan data kurva dan panduan sketsa teks, bukan berkas gambar raster.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 11A sampai 11D menjadi keterampilan komunikasi visual-analitik bagi bab soal cerita (Bab 16 dan Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menggambar sambungan halus di titik $t = c$ padahal gaya berupa impuls orde dua yang seharusnya menghasilkan patahan tajam pada grafik $y(t)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel pasangan langkah dan impuls</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengonsolidasikan seluruh pasangan transformasi Laplace yang khusus melibatkan $u_c(t)$, $\delta(t - c)$, pergeseran waktu, dan respon dasar dalam satu tabel referensi terverifikasi.</p>

  <details>
  <summary><h3>A. Pasangan fungsi langkah, jendela, dan tanjakan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum pasangan dasar untuk $u_c(t)$, pulsa persegi $[a, b)$, dan tanjakan pangkat $(t - c)^n u_c(t)$ beserta domain $s$-nya.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pasangan waktu-ke-frekuensi dan frekuensi-ke-waktu untuk blok langkah dan tanjakan dengan cepat serta tanpa salah pangkat $s$ [S1, S2, S4].</p>
  <h4>Poin bahasan</h4><p>Tabel $u_c(t) \leftrightarrow e^{-cs}/s$; $u_a(t)-u_b(t) \leftrightarrow (e^{-as}-e^{-bs})/s$; $(t-c)^n u_c(t) \leftrightarrow n! e^{-cs}/s^{n+1}$; $e^{a(t-c)} u_c(t) \leftrightarrow e^{-cs}/(s-a)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh entri mengasumsikan $c \ge 0$, $0 \le a < b$, dan $n$ bilangan bulat tak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan inti: (1) $u_c(t) \leftrightarrow \frac{e^{-cs}}{s}$ ($s > 0$); (2) $u_a(t)-u_b(t) \leftrightarrow \frac{e^{-as}-e^{-bs}}{s}$ ($s > 0$); (3) $(t-c)^n u_c(t) \leftrightarrow \frac{n! e^{-cs}}{s^{n+1}}$ ($s > 0$); (4) $e^{a(t-c)} u_c(t) \leftrightarrow \frac{e^{-cs}}{s-a}$ ($s > a$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan balik dari $\frac{12 e^{-4s}}{s^4}$ segera mengenali $n=3$ ($3! = 6$), sehingga hasilnya $2(t-4)^3 u_4(t)$. Latihan: cari pasangan balik dari $\frac{5 e^{-2s}}{s+3}$ dan $\frac{3(e^{-s} - e^{-5s})}{s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat pasangan berindeks $u_c(t)$ dan tunda; pasangan dasar tanpa $u_c(t)$ merujuk pada tabel Buku 13.</p>
  <h4>Keterkaitan</h4><p>Meringkas hasil Bab 2 dan Bab 3B sebagai rujukan kerja cepat saat menyelesaikan soal Bab 14-18.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara $n!$ di pembilang dan pangkat $s^{n+1}$ di penyebut pada transformasi tanjakan pangkat tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Pasangan trigonometri dan teredam bertunda</h3></summary>

  <p><strong>Catatan:</strong> Merangkum pasangan sinus, cosinus, sinus hiperbolik, dan versi teredamnya yang dimulai pada $t = c$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan bentuk pecahan kuadrat yang dikalikan $e^{-cs}$ langsung ke fungsi osilasi bertunda dengan benar [S2, S3, S4].</p>
  <h4>Poin bahasan</h4><p>Pasangan $\sin(b(t-c)) u_c(t)$; $\cos(b(t-c)) u_c(t)$; $e^{a(t-c)}\sin(b(t-c)) u_c(t)$; $e^{a(t-c)}\cos(b(t-c)) u_c(t)$; serta $\sinh$ dan $\cosh$ bertunda.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta $b > 0$ adalah frekuensi sudut dan $a \in \mathbb{R}$ adalah parameter geser sumbu-$s$ (laju tumbuh/luruh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan: $e^{a(t-c)}\sin(b(t-c)) u_c(t) \leftrightarrow \frac{b e^{-cs}}{(s-a)^2 + b^2}$ ($s > a$) dan $e^{a(t-c)}\cos(b(t-c)) u_c(t) \leftrightarrow \frac{(s-a)e^{-cs}}{(s-a)^2 + b^2}$ ($s > a$) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $\frac{4 e^{-2s}}{(s+1)^2 + 16}$, kenali $a=-1, b=4, c=2$, maka inversnya $e^{-(t-2)}\sin(4(t-2)) u_2(t)$. Latihan: cari pasangan balik dari $\frac{(s-2)e^{-s}}{(s-2)^2 + 9}$ dan $\frac{3 e^{-4s}}{s^2 - 9}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk ekspresi $u_c(t)\sin(bt)$ yang belum tergeser, gunakan aturan sudut jumlah Bab 3C.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan tabel dasar Buku 13 dengan teorema pergeseran kedua Bab 2B-2D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti $a$ dengan tanda yang benar pada $(s - a)$ (misalnya untuk $s+1$ seharusnya $a = -1$ sehingga eksponensialnya $e^{-(t-c)}$).</p>
  </details>

  <details>
  <summary><h3>C. Pasangan impuls Dirac dan turunannya yang relevan</h3></summary>

  <p><strong>Catatan:</strong> Mengumpulkan pasangan $\delta(t)$, $\delta(t-c)$, dan $g(t)\delta(t-c)$ beserta penekanan pada sifat domain $s \in \mathbb{R}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara instan pasangan impuls dari pasangan langkah dan mengenali ekspresi terfaktor di domain $s$ [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Tabel $\delta(t) \leftrightarrow 1$; $\delta(t-c) \leftrightarrow e^{-cs}$; $g(t)\delta(t-c) \leftrightarrow g(c)e^{-cs}$; catatan pembeda terhadap pasangan turunan impuls $\delta'(t-c) \leftrightarrow s e^{-cs}$ (sekadar catatan peringatan batas cakupan).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $\delta(t - c)$ mewakili impuls satuan di $t = c \ge 0$ dengan konvensi integral $[0^-, \infty)$ untuk $c = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan inti: (1) $\delta(t) \leftrightarrow 1$; (2) $\delta(t-c) \leftrightarrow e^{-cs}$; (3) $g(t)\delta(t-c) \leftrightarrow g(c) e^{-cs}$ untuk semua $s \in \mathbb{R}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $5 - 3e^{-2s} + 7e^{-4s}$, inversnya langsung $5\delta(t) - 3\delta(t-2) + 7\delta(t-4)$. Latihan: cari transformasi $2e^{-t}\delta(t-3) - 4\cos(t)\delta(t-\pi)$.</p>
  <h4>Batas Cakupan</h4><p>Turunan impuls $\delta'(t-c)$ tidak digunakan dalam soal MNA buku ini dan hanya dicatat untuk menjelaskan mengapa derajat pembilang dibatasi.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 4 dan Bab 5 menjadi daftar referensi siap pakai untuk Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan invers dari $e^{-cs}$ dengan $u_c(t)$ (padahal $u_c(t)$ adalah invers dari $e^{-cs}/s$).</p>
  </details>

  <details>
  <summary><h3>D. Pasangan bentuk gabungan $g(t) u_c(t)$ yang sering muncul</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan rumus jadi siap pakai untuk $t u_c(t)$, $t^2 u_c(t)$, $e^{at} u_c(t)$, $\sin(bt) u_c(t)$, dan $\cos(bt) u_c(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rumus langsung saat fungsi tidak tertulis dalam format tergeser $(t - c)$ lalu mengecek kebenarannya melalui Bab 2C [S2, S4].</p>
  <h4>Poin bahasan</h4><p>Derivasi ringkas menggunakan $g(t+c)$: $t u_c(t) \leftrightarrow e^{-cs}(1/s^2 + c/s)$; $e^{at} u_c(t) \leftrightarrow e^{ac - cs}/(s-a)$; $\sin(bt) u_c(t)$ dan $\cos(bt) u_c(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Formula bentuk alternatif $g(t)u_c(t)$ selalu menyertakan faktor nilai awal di $t = c$ seperti $e^{ac}$, $\sin(bc)$, atau $c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathcal{L}\{t u_c(t)\} = e^{-cs}\left(\frac{1}{s^2} + \frac{c}{s}\right)$; $\mathcal{L}\{\sin(bt) u_c(t)\} = e^{-cs}\frac{b\cos(bc) + s\sin(bc)}{s^2 + b^2}$ ($s > 0$) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji $c = 2$ pada $t u_2(t)$: $e^{-2s}(1/s^2 + 2/s)$. Cek: $t u_2(t) = (t-2)u_2(t) + 2u_2(t)$, yang transformasinya identik. Untuk $\sin(t)u_{\pi/2}(t)$: $e^{-\pi s/2}\frac{0 + s}{s^2+1}$. Latihan: verifikasi rumus $\cos(bt) u_c(t) \leftrightarrow e^{-cs}\frac{s\cos(bc) - b\sin(bc)}{s^2+b^2}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan rumus yang sering dipakai pada MNA; kasus polinomial orde tinggi tetap disarankan memakai ekspansi Taylor $(t-c)$.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2C dan Bab 3C; sangat mempercepat langkah transformasi fungsi terbagi pada Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda $+$ dan $-$ pada suku $s\sin(bc)$ atau $b\sin(bc)$ dalam rumus sinus/cosinus tak tergeser.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur verifikasi pasangan dengan uji batas</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cara cepat menguji tabel atau hasil transformasi sendiri menggunakan substitusi $s = 1$, $c = 0$, dan limit $s \to \infty$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan tanda, faktor skala, atau koefisien yang hilang pada pasangan tabel dalam hitungan detik [S3, S4].</p>
  <h4>Poin bahasan</h4><p>Uji kasus $c = 0$ (harus kembali ke pasangan Buku 13); uji limit $s \to \infty$ ($F(s) \to 0$ kecuali impuls); uji tanda positif untuk fungsi tak negatif $f(t) \ge 0$ ($F(s) > 0$ untuk $s > a$).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap fungsi tak negatif tak identik nol $f(t) \ge 0$ wajib memiliki transformasi Laplace $F(s) > 0$ untuk semua $s > a$ di domain konvergensinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: (1) tetapkan $c = 0$; (2) periksa dimensi/satuan $[F(s)] = [f(t)] \cdot [t]$; (3) periksa perilaku $s \to \infty$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji rumus $\mathcal{L}\{t u_c(t)\} = e^{-cs}(1/s^2 + c/s)$. Saat $c=0$: $1/s^2$ (benar). Untuk $s > 0, c > 0$: keduanya positif (benar karena $t u_c(t) \ge 0$). Saat $s \to \infty$: menuju $0$ (benar). Latihan: gunakan uji $c=0$ dan $s=1$ untuk mendeteksi kesalahan pada kandidat palsu $\mathcal{L}\{\cos(t) u_c(t)\} = e^{-cs}\frac{s\cos c + \sin c}{s^2+1}$.</p>
  <h4>Batas Cakupan</h4><p>Uji batas ini adalah syarat perlu (menangkap kesalahan jelas), bukan pengganti pembuktian integral penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebagai jaring pengaman sebelum memasuki katalog kesalahan umum di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus dari hafalan tanpa menjalankan uji cepat $c = 0$ yang seketika mengungkap kesalahan koefisien.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum pembebanan diskontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit secara terstruktur lima kelas kesalahan paling sering dalam penggunaan fungsi langkah, impuls Dirac, dan MNA diskontinu, lengkap dengan contoh salah, perbaikan, dan cara mendeteksinya.</p>

  <details>
  <summary><h3>A. Lupa menggeser seluruh $t$ saat invers $e^{-cs} F(s)$</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahaya pergeseran parsial di mana faktor $e^{-cs}$ sudah berubah menjadi $u_c(t)$, tetapi salah satu kemunculan $t$ dalam $f(t)$ dibiarkan tidak bergeser.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan memperbaiki kesalahan pergeseran parsial pada suku eksponensial, polinomial, maupun trigonometri [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Contoh salah: $\mathcal{L}^{-1}\{\frac{e^{-2s}}{(s+1)^2+4}\} = \frac{1}{2} u_2(t) e^{-t} \sin(2(t-2))$; bentuk benar $e^{-(t-2)}$; cara mendeteksi lewat uji syarat $y'(2^+) = \frac{1}{2} \cdot 2 = 1$ (bukan $e^{-2}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip penggantian menyeluruh: operator $f(t) \mapsto f(t - c)$ berlaku sebagai satu kesatuan pada setiap simbol variabel bebas $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Benar: $\mathcal{L}^{-1}\{e^{-cs} F(s)\} = \left. f(t) \right|_{t \to t-c} u_c(t)$. Salah: membiarkan sebagian faktor tetap memakai $t$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaiki $\mathcal{L}^{-1}\{\frac{e^{-3s}}{s(s+2)}\} = \frac{1}{2} u_3(t)(1 - e^{-2t})$. Di $t = 3^+$, hasil salah memberi $\frac{1}{2}(1 - e^{-6}) \ne 0$, padahal wajib $0$. Perbaikan: $\frac{1}{2} u_3(t)(1 - e^{-2(t-3)})$. Latihan: temukan dan perbaiki kesalahan serupa pada $u_1(t) t e^{-2(t-1)}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran waktu saat invers; kesalahan transformasi maju $g(t) u_c(t)$ dibahas khusus pada Bab 13B.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali aturan Bab 2D dan uji simpul Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya kemunculan $t$ di dalam fungsi trigonometri dan mengabaikan faktor $t$ atau $e^{-at}$ di depannya.</p>
  </details>

  <details>
  <summary><h3>B. Salah menyelaraskan argumen saat transformasi maju</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekeliruan saat langsung menerapkan $\mathcal{L}\{g(t) u_c(t)\} = e^{-cs}\mathcal{L}\{g(t)\}$ atau salah tanda menjadi $g(t - c)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki transformasi maju produk $u_c(t) g(t)$ dan memverifikasinya memakai substitusi titik uji [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Contoh salah: $\mathcal{L}\{t^2 u_3(t)\} = e^{-3s} \frac{2}{s^3}$ (sebenarnya ini milik $(t-3)^2 u_3(t)$); contoh salah kedua memakai $(t-3)^2$ alih-alih $(t+3)^2$; prosedur koreksi via $g(t+c)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ingat rumus jangkar: maju dengan $g(t) u_c(t)$ menggeser <strong>maju</strong> menjadi $g(t + c)$; mundur (invers) dari $e^{-cs} F(s)$ menggeser <strong>mundur</strong> menjadi $f(t - c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: $\mathcal{L}\{u_c(t)(t-c)^2\} = \frac{2 e^{-cs}}{s^3}$, sedangkan $\mathcal{L}\{u_c(t) t^2\} = e^{-cs}\left(\frac{2}{s^3} + \frac{2c}{s^2} + \frac{c^2}{s}\right)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaiki $\mathcal{L}\{e^{2t} u_4(t)\} = \frac{e^{-4s}}{s-2}$. Uji $t=4^+$: fungsi bernilai $e^8$, bukan $1$. Perbaikan: $e^{2(t+4)} = e^8 e^{2t}$, sehingga transformasi benarnya $\frac{e^{8-4s}}{s-2}$ ($s > 2$). Latihan: koreksi $\mathcal{L}\{\sin(t) u_\pi(t)\} = \frac{e^{-\pi s}}{s^2+1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesalahan konversi terbagi sebelumnya (dibahas pada Bab 13C).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengawal praktis untuk Bab 2C dan Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor $u_c(t)$ hanya menempelkan $e^{-cs}$ di depan transformasi biasa $\mathcal{L}\{g(t)\}$.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan konversi fungsi terbagi (lupa mengurangkan)</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi cacat penulisan fungsi terbagi ketika potongan baru $f_2(t) u_a(t)$ ditambahkan tanpa mengurangkan potongan lama $f_1(t) u_a(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi tumpang tindih potongan dalam fungsi $f(t)$ menggunakan uji titik tengah pada setiap selang [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Contoh salah: menulis $f(t) = 3 + 5u_2(t)$ untuk fungsi bernilai $3$ di $[0,2)$ dan $5$ di $[2,\infty)$ (seharusnya $3 + 2u_2(t)$); pengecekan nilai di setiap selang.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip koreksi: koefisien pengali $u_a(t)$ selalu berupa <strong>selisih</strong> $f_{\text{baru}}(t) - f_{\text{lama}}(t)$, bukan $f_{\text{baru}}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk salah: $f_1 + f_2 u_a + f_3 u_b$. Bentuk benar: $f_1 + (f_2 - f_1)u_a + (f_3 - f_2)u_b$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f(t) = t$ di $[0, 3)$ dan $2t$ di $[3, \infty)$, versi salah $t + 2t u_3(t)$ bernilai $3t$ di $t \ge 3$ (salah). Versi benar: $t + (2t - t)u_3(t) = t + t u_3(t)$, uji $t = 4 \implies 4 + 4 = 8 = 2(4)$. Latihan: koreksi $f(t) = 1 + t^2 u_1(t) + 0\cdot u_4(t)$ untuk fungsi bernilai $1, t^2, 0$ pada $[0,1), [1,4), [4,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan konversi sebelum masuk ke domain $s$.</p>
  <h4>Keterkaitan</h4><p>Mengawal Bab 1E dan Bab 3A agar input MNA benar sejak langkah paling pertama.</p>
  <h4>Kesalahan umum</h4><p>Mengira tanda $u_a(t)$ mematikan suku $f_1(t)$ secara otomatis saat $t \ge a$.</p>
  </details>

  <details>
  <summary><h3>D. Mencampuradukkan impuls $\delta(t-c)$ dengan langkah $u_c(t)$</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekeliruan antara transformasi $e^{-cs}$ (impuls) dan $e^{-cs}/s$ (langkah) serta kebingungan saat menerapkan sifat penyaringan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara tegas makna fisik, satuan, dan hasil invers dari kedua suku eksponensial tersebut [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Perbandingan tabel $\delta(t-c) \leftrightarrow e^{-cs}$ vs. $u_c(t) \leftrightarrow e^{-cs}/s$; perbedaan dimensi fisik ($[\delta] = 1/\text{waktu}$, $[u_c] = 1$); kesalahan menghitung $\mathcal{L}\{\delta(t)\} = 1/s$; kesalahan menghitung impuls di $t = 0$ dua kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara dimensional, jika $t$ bersatuan detik ($\text{s}$), maka $u_c(t)$ tak berdimensi ($1$) sedangkan $\delta(t-c)$ bersatuan $\text{s}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Benar: $\mathcal{L}\{I\delta(t-c)\} = I e^{-cs}$ dan $\mathcal{L}\{A u_c(t)\} = \frac{A e^{-cs}}{s}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $Y(s) = \frac{2e^{-3s}}{s+1}$, salah bila menyebut inversnya impuls; karena ada penyebut $(s+1)$, inversnya adalah langkah teredam $2 u_3(t) e^{-(t-3)}$. Sebaliknya, pada $Y(s) = 2e^{-3s}$ tanpa penyebut, inversnya impuls $2\delta(t-3)$. Latihan: pilah suku mana yang menghasilkan impuls dan mana yang menghasilkan fungsi biasa pada $\frac{3s+1}{s+2} + 4e^{-s} - \frac{2e^{-s}}{s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas impuls orde lebih tinggi $\delta'(t)$ di luar peringatan singkat.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian konsep dari Bab 4, Bab 5, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melihat simbol $e^{-cs}$ langsung mengira pasti menghasilkan impuls atau pasti menghasilkan fungsi langkah tanpa melihat derajat penyebut $s$.</p>
  </details>

  <details>
  <summary><h3>E. Salah mengelola pecahan parsial dan syarat awal MNA</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi cacat mencampurkan $e^{-cs}$ ke dalam satu pecahan parsial bersama syarat awal serta lupa mengecek kontinuitas dan orde $s$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan blok domain $s$ dengan disiplin sebelum melakukan pecahan parsial dan memverifikasi solusi melalui uji batas [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Menghindari penjumlahan $\frac{Q(s) + e^{-cs} G_0(s)}{P(s)}$ saat melakukan dekomposisi tutup Heaviside; kewaspadaan terhadap tanda negatif di depan $Q(s)$ saat pemindahan ruas; daftar periksa anti-kesalahan sebelum finalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode tutup Heaviside hanya berlaku untuk fungsi rasional murni $N(s)/D(s)$ tanpa faktor transendental $e^{-cs}$ di pembilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib pisahkan: $Y(s) = \underbrace{\frac{Q(s)}{P(s)}}_{\text{pecahan parsial 1}} + \sum_k e^{-c_k s} \underbrace{\frac{G_k(s)}{P(s)}}_{\text{pecahan parsial } k+1}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $Y(s) = \frac{s + 2e^{-s}}{s(s+2)}$, salah jika langsung menutup $s = -2$ dengan menyubstitusikan $e^{-(-2)} = e^2$ ke konstanta pecahan! Cara benar: pisah menjadi $\frac{1}{s+2} + e^{-s}\left(\frac{1}{s} - \frac{1}{s+2}\right)$, sehingga $y(t) = e^{-2t} + u_1(t)(1 - e^{-2(t-1)})$. Latihan: pecah dengan benar $Y(s) = \frac{s + 1 - 3e^{-2s}}{s(s+1)^2}$.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai daftar audit diri terakhir sebelum masuk ke rangkaian bab latihan (Bab 14-15).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok teori utama (Bab 1-13) dan menjadi gerbang mutu untuk seluruh latihan dan studi kasus (Bab 14-18).</p>
  <h4>Kesalahan umum</h4><p>Mengsubstitusikan akar $s = -r$ ke dalam faktor $e^{-cs}$ saat menerapkan metode tutup Heaviside sehingga memunculkan faktor pengali palsu $e^{+cr}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan fungsi langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan terstruktur bertingkat tentang fungsi langkah satuan $u_c(t)$: konversi fungsi terbagi, transformasi maju, invers dengan faktor $e^{-cs}$, sinyal trigonometri terpotong, serta pembuktian sifat.</p>

  <details>
  <summary><h3>A. Paket konversi grafik dan fungsi terbagi</h3></summary>

  <p><strong>Catatan:</strong> Kumpulan soal latihan mengonversi deskripsi verbal, grafik kotak, trapesium, dan fungsi terbagi ke bentuk langkah satuan beserta kunci uji.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengerjakan konversi tiga hingga lima selang secara mandiri dan memverifikasi hasilnya di titik simpul maupun titik tengah [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Soal konversi pulsa tunggal; soal fungsi tangga naik-turun; soal potongan linier dan kuadrat; soal pembacaan titik balik dari bentuk $u_c(t)$ ke sepotong.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap soal memiliki kunci verifikasi berupa daftar nilai fungsi pada minimal satu titik uji per selang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola pemeriksaan: $f(t_k) = f_k(t_k)$ pada setiap titik tengah selang $[t_{k-1}, t_k)$ dan ekor $t \ge t_m$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: nyatakan $f(t) = 0$ di $[0,1)$, $t-1$ di $[1,3)$, $5-t$ di $[3,5)$, $0$ di $[5,\infty)$. Jawaban: $(t-1)u_1(t) - 2(t-3)u_3(t) + (t-5)u_5(t)$. Uji: $f(2)=1$, $f(3)=2$, $f(4)=1$, $f(6)=0$. Latihan lanjutan: (1) nilai $2, -1, 3, 0$ pada $[0,1), [1,2), [2,4), [4,\infty)$; (2) $t^2$ di $[0,2)$ dan $4$ di $[2,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada manipulasi domain waktu $t$; tidak meminta perhitungan transformasi Laplace.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 1 dan Bab 3A-3B.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hasil konversi tanpa mencantumkan uji nilai titik pada tiap selang.</p>
  </details>

  <details>
  <summary><h3>B. Paket transformasi maju fungsi bertunda</h3></summary>

  <p><strong>Catatan:</strong> Latihan menghitung $\mathcal{L}\{f(t)\}$ dari ekspresi yang sudah tergeser $(t - c)$ maupun ekspresi mentah $g(t) u_c(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan mengeksekusi teknik transformasi maju yang tepat dengan menyebutkan domain konvergensi $s$ di tiap jawaban [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Transformasi bentuk standar $(t-c)^n e^{a(t-c)} u_c(t)$; transformasi bentuk mentah $t u_c(t)$, $t^2 u_c(t)$, $e^{-2t} u_3(t)$; penyederhanaan hasil gabungan beberapa suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh jawaban wajib menyertakan syarat absis konvergensi $s > a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\mathcal{L}\{u_c(t) g(t)\} = e^{-cs}\mathcal{L}\{g(t+c)\}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: hitung $\mathcal{L}\{u_2(t)(t^2 - 1)\}$. Ubah $g(t+2) = (t+2)^2 - 1 = t^2 + 4t + 3$. Hasil: $e^{-2s}\left(\frac{2}{s^3} + \frac{4}{s^2} + \frac{3}{s}\right)$ ($s > 0$). Latihan lanjutan: (1) $\mathcal{L}\{u_3(t)e^{2t}\}$; (2) $\mathcal{L}\{(t^2 - 4t + 4)u_2(t)\}$; (3) $\mathcal{L}\{(t+1)u_1(t)\}$.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup fungsi trigonometri dan impuls; dikhususkan pada Bab 14D dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 2B, Bab 2C, dan Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat domain konvergensi $s > a$ atau lupa mengalikan faktor $e^{ac}$ pada transformasi eksponensial tak tergeser.</p>
  </details>

  <details>
  <summary><h3>C. Paket invers transformasi dengan faktor $e^{-cs}$</h3></summary>

  <p><strong>Catatan:</strong> Latihan memulihkan $f(t)$ dari ekspresi $e^{-cs} F(s)$ yang menuntut pecahan parsial dan pelengkapan kuadrat.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginvers fungsi frekuensi multi-tunda dengan seluruh kemunculan variabel waktu bergeser tepat ke $(t - c)$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Invers tunggal $\frac{e^{-cs}}{s^n}$; invers kuadrat terfaktor $\frac{e^{-cs}}{(s+a)(s+b)}$; invers pelengkapan kuadrat $\frac{(s+p)e^{-cs}}{s^2+2\alpha s+\omega_0^2}$; invers gabungan dua tunda.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap suku dengan faktor $e^{-cs}$ wajib menghasilkan pengali $u_c(t)$ dan argumen waktu $(t - c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan untuk setiap hasil invers $f(t)$, nilai potongan bertunda tepat saat $t = c^+$ sesuai dengan limit nilai awal dari $F(s)$: $\lim_{s\to\infty} s F(s)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $\mathcal{L}^{-1}\left\{\frac{(s+1)e^{-2s}}{s^2+2s+5}\right\}$. Kenali $(s+1)^2 + 4$, sehingga $f(t) = e^{-t}\cos(2t)$. Geser: $u_2(t) e^{-(t-2)}\cos(2(t-2))$. Cek: di $t=2^+$, nilainya $1 = \lim_{s\to\infty} \frac{s(s+1)}{s^2+2s+5}$. Latihan lanjutan: (1) $\frac{e^{-s}}{s(s+4)}$; (2) $\frac{3e^{-4s}}{s^2-2s-3}$; (3) $\frac{2+e^{-3s}}{s^2+4}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada invers aljabar murni tanpa konteks ODE.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 2D, Bab 2E, dan Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek nilai $f(c^+)$ melalui $\lim_{s\to\infty} s F(s)$ sehingga melewatkan kesalahan faktor skala.</p>
  </details>

  <details>
  <summary><h3>D. Paket sinyal trigonometri dan eksponensial terpotong</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyusun serta mentransformasi pulsa setengah sinus, gelombang cosinus tertunda, dan eksponensial yang dipotong pada waktu $T$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan identitas sudut jumlah untuk mengubah fungsi trigonometri terpotong menjadi transformasi Laplace tertutup [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pulsa $\sin(kt)[1-u_{\pi/k}(t)]$; gelombang $\cos(t) u_{\pi/2}(t)$; pulsa teredam $e^{-t}\sin(t)[u_0(t)-u_\pi(t)]$; verifikasi lewat integral langsung satu periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh sudut dinyatakan dalam radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\cos(\omega t) = \cos(\omega(t-c))\cos(\omega c) - \sin(\omega(t-c))\sin(\omega c)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: hitung $\mathcal{L}\{e^{-t}\sin(2t)[1 - u_{\pi/2}(t)]\}$. Karena $\sin(2t) = -\sin(2(t-\pi/2))$, tulis $e^{-t}\sin(2t) + e^{-\pi/2} u_{\pi/2}(t) e^{-(t-\pi/2)}\sin(2(t-\pi/2))$. Transformasinya $\frac{2(1 + e^{-\pi(s+1)/2})}{(s+1)^2 + 4}$ ($s > -1$). Latihan lanjutan: (1) $\cos(2t)[1-u_\pi(t)]$; (2) $\sin(3t) u_{\pi/3}(t)$; (3) $e^{-2t} u_1(t)\cos(t-1)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pulsa terpotong tunggal, bukan deret gelombang periodik tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 3C dan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan derajat alih-alih radian saat mengevaluasi $\sin(\omega c)$ dan $\cos(\omega c)$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan konseptual dan pembuktian sifat</h3></summary>

  <p><strong>Catatan:</strong> Latihan membuktikan identitas aljabar langkah satuan, ketergantungan konvensi $u_c(c)$, dan pergeseran ulang dengan substitusi integral.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun argumen pembuktian singkat berbasis definisi integral dan sifat ketidaksamaan untuk fungsi langkah [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Buktikan $u_0(t) = 1 - u_0(-t)$ untuk $t \ne 0$ (atau versi umum $u_c(t) = 1 - u_{-c}(-t)$ untuk $t \ne c$); buktikan $\mathcal{L}\{u_a(t) - u_b(t)\} = \frac{e^{-as}-e^{-bs}}{s}$; buktikan $\mathcal{L}\{t u_c(t)\}$ langsung lewat integral parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembuktian wajib mencantumkan domain $s$ dan syarat batas limit tak hingga secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada uji integral langsung: $\int_c^\infty t e^{-st}\,dt = \left[-\frac{t e^{-st}}{s} - \frac{e^{-st}}{s^2}\right]_c^\infty = e^{-cs}\left(\frac{c}{s} + \frac{1}{s^2}\right)$ ($s > 0$) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: buktikan bahwa $\mathcal{L}\{u_c(t) f(t)\} = e^{-cs}\mathcal{L}\{f(t+c)\}$ untuk $c > 0$. Bukti: substitusi $v = t - c \implies t = v + c, dt = dv$, batas $[c, \infty) \to [0, \infty)$, menghasilkan $\int_0^\infty e^{-s(v+c)} f(v+c)\,dv = e^{-cs}\mathcal{L}\{f(t+c)\}$. Latihan lanjutan: buktikan $\mathcal{L}\{[u_a(t)]^2 f(t-a)\} = e^{-as}F(s)$.</p>
  <h4>Batas Cakupan</h4><p>Tetap berada pada kalkulus elementer tanpa teori ukuran Lebesgue.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketelitian analitik sebelum paket latihan MNA penuh di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan langkah pemeriksaan $\lim_{t\to\infty} t e^{-st} = 0$ untuk $s > 0$ pada bukti integral parsial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan masalah nilai awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun soal latihan MNA lengkap dengan input langkah, tanjakan, impuls, campuran keduanya, dan ODE orde tinggi hingga verifikasi akhir.</p>

  <details>
  <summary><h3>A. MNA orde satu dengan langkah, pulsa, dan impuls</h3></summary>

  <p><strong>Catatan:</strong> Kumpulan soal MNA orde satu dengan syarat awal nol maupun tak nol serta variasi fungsi pemaksa diskontinu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA orde satu lengkap dalam waktu singkat lalu memverifikasi nilai di $t = 0$, kontinuitas langkah, dan besar lompatan impuls [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Soal $y' + ay = A u_c(t)$; soal pulsa persegi $[a, b)$; soal impuls tunggal $I\delta(t-c)$; soal campuran $u_a(t) + \delta(t-b)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya menggunakan ODE linier koefisien konstan orde satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan template $Y(s) = \frac{y(0) + G(s)}{s + a}$ dan periksa $\Delta y(c) = I$ khusus di titik impuls [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $y' + 2y = 4[u_1(t) - u_3(t)] + 3\delta(t-4)$, $y(0) = 1$. Solusi: $y(t) = e^{-2t} + 2u_1(t)(1-e^{-2(t-1)}) - 2u_3(t)(1-e^{-2(t-3)}) + 3u_4(t)e^{-2(t-4)}$. Cek: $y(0)=1$, kontinu di $t=1$ dan $t=3$, melompat $+3$ di $t=4$. Latihan lanjutan: (1) $y' - y = u_2(t)$, $y(0)=0$; (2) $2y' + 6y = 4\delta(t-1)$, $y(0)=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan Bernoulli atau nonlinier orde satu.</p>
  <h4>Keterkaitan</h4><p>Menguji gabungan Bab 6 dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi konstanta impuls dengan $a_1 = 2$ pada soal seperti $2y' + 6y = 4\delta(t-1)$.</p>
  </details>

  <details>
  <summary><h3>B. MNA orde dua ketiga kasus redaman</h3></summary>

  <p><strong>Catatan:</strong> Paket soal seimbang yang mencakup sistem teredam lebih, teredam kritis, dan teredam kurang dengan input langkah atau pulsa.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi tipe redaman dari diskriminan $P(s)$ dan menuntaskan pecahan parsial serta invers pergeseran waktu tanpa kesalahan [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Satu soal real berbeda; satu soal real kembar; satu soal kompleks konjugat; satu soal tak teredam dengan syarat awal tak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembaca wajib mencantumkan uji $y(0)$, $y'(0)$, dan $y(c^+) = y(c^-)$ untuk setiap jawaban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi akar dari $\Delta = b^2 - 4ac$: $> 0$ (lebih), $= 0$ (kritis), $< 0$ (kurang) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $y'' + 6y' + 9y = 9 u_2(t)$, $y(0)=1, y'(0)=0$. $P(s)=(s+3)^2$, $Q(s)=s+6$. Solusi: $y(t) = (1+3t)e^{-3t} + u_2(t)[1 - e^{-3(t-2)} - 3(t-2)e^{-3(t-2)}]$. Cek $y(0)=1, y'(0)=3-3=0, y(2^+)=y(2^-), y'(2^+)=y'(2^-)$. Latihan lanjutan: (1) $y'' + 3y' + 2y = 2\delta(t-1)$, nol; (2) $y'' + 2y' + 2y = 2 u_\pi(t)$, nol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada input langkah dan impuls tunggal; input sinusoid resonansi di Bab 15C.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 7A-7C dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku $3t e^{-3t}$ dalam respons bebas $y_{zi}(t)$ saat syarat awal $y(0) = 1$.</p>
  </details>

  <details>
  <summary><h3>C. MNA orde dua berinput sinusoid terpotong dan tanjakan</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan MNA ketika gaya luar berbentuk setengah sinus, resonansi terputus, atau segitiga berbatas.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan identitas sudut jumlah (Bab 3C) dan dekomposisi kuadrat berulang dengan rapi dalam penyelesaian MNA [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Gaya $\sin(t)[1-u_\pi(t)]$ pada $y'' + 4y$; gaya resonansi $\sin(2t)[1-u_\pi(t)]$ pada $y'' + 4y$; gaya tanjakan $t - (t-2)u_2(t)$ pada $y'' + 2y' + y$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan semua faktor $\sin$ dan $\cos$ sudah dinyatakan dalam argumen $(t - c)$ sebelum mencari invers.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada resonansi $y'' + \omega_0^2 y = \sin(\omega_0 t)$, suku solusi khusus selalu memuat $t\cos(\omega_0 t)$ atau $t\sin(\omega_0 t)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $y'' + 4y = 4\sin(t)[1-u_\pi(t)]$, syarat awal nol. Karena $\sin t = -\sin(t-\pi)$, $G(s) = \frac{4(1+e^{-\pi s})}{s^2+1}$. Pecahan parsial $\frac{4}{(s^2+1)(s^2+4)} = \frac{4}{3}\left(\frac{1}{s^2+1} - \frac{1}{s^2+4}\right)$. Solusi: $y(t) = \frac{4}{3}(\sin t - \frac{1}{2}\sin 2t) + \frac{4}{3}u_\pi(t)(\sin(t-\pi) - \frac{1}{2}\sin 2(t-\pi))$. Untuk $t \ge \pi$: $y(t) = -\frac{4}{3}\sin(2t)$. Latihan lanjutan: selesaikan $y'' + 4y = \cos(2t)[1 - u_\pi(t)]$, nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan teknik transformasi Laplace; perbandingan dengan variasi parameter tidak diperlukan di sini.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 3C, Bab 7D, dan Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Salah mengganti tanda $\sin(2(t-\pi)) = +\sin(2t)$ dengan tanda negatif saat menyederhanakan wilayah $t \ge \pi$.</p>
  </details>

  <details>
  <summary><h3>D. MNA orde dua berinput impuls di $t = 0$ dan multi-impuls</h3></summary>

  <p><strong>Catatan:</strong> Latihan menyelesaikan kasus $I\,\delta(t)$ pada $t = 0$, dua impuls berurutan, dan campuran langkah dengan impuls.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konvensi $0^-$ atau $0^+$ secara konsisten dan memverifikasi besar lompatan kecepatan di setiap titik impuls [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Soal $y'' + 9y = 6\delta(t)$ dengan $y(0^-)=1, y'(0^-)=0$; soal dua impuls pembatal; soal $y'' + y = 2u_1(t) - 3\delta(t-2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib menyebutkan apakah syarat awal yang diberikan adalah nilai $0^-$ (pra-impuls) atau $0^+$ (pasca-impuls).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konvensi $0^-$: $Y(s) = \frac{Q(0^-) + I}{P(s)}$ memberi solusi langsung untuk semua $t > 0$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $y'' + 9y = 6\delta(t)$, $y(0^-)=1, y'(0^-)=0$. $Y(s) = \frac{s + 6}{s^2 + 9} \implies y(t) = \cos(3t) + 2\sin(3t)$ ($t > 0$). Cek $y(0^+)=1, y'(0^+)=6$. Latihan lanjutan: (1) $y'' + 4y = 4\delta(t) + 4\delta(t - \pi/2)$, nol; (2) $y'' + 4y' + 4y = 2u_1(t) + 5\delta(t-3)$, nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian listrik secara spesifik (kajian khusus di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 10C-10E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah $y'(0)$ menjadi $6$ sambil tetap memasukkan $6$ di pembilang $Y(s)$ sehingga menghasilkan $4\sin(3t)$ yang salah.</p>
  </details>

  <details>
  <summary><h3>E. MNA orde tiga dan orde empat diskontinu</h3></summary>

  <p><strong>Catatan:</strong> Paket soal penutup yang menguji pemfaktoran kubik/kuartik dan verifikasi lompatan turunan tertinggi pada orde $n \ge 3$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan orde tiga dan empat dengan gaya langkah atau impuls serta melakukan cek mandiri batas tunak dan lompatan [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Soal $y''' - y' = u_2(t)$; soal $y''' + y'' - 2y = u_1(t)$; soal $y''' + 3y'' + 3y' + y = \delta(t-1)$; soal $y^{(4)} - y = u_1(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya memilih polinomial yang terfaktor rapi dengan akar bulat atau imajiner murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib verifikasi $\Delta y^{(n-1)}(c) = I/a_n$ untuk impuls dan $\Delta y^{(n)}(c) = A/a_n$ untuk langkah [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: $y''' - y' = 2\delta(t-1)$, semua syarat awal nol. $P(s) = s(s^2-1) \implies \frac{2}{s(s^2-1)} = -\frac{2}{s} + \frac{1}{s-1} + \frac{1}{s+1}$. Solusi: $y(t) = u_1(t)[-2 + 2\cosh(t-1)]$. Cek di $t=1^+$: $y=0$, $y'=0$, $y''=2\cosh(0)=2$ (cocok dengan $I/a_3 = 2/1$). Latihan lanjutan: (1) $y''' + y' = u_1(t)$, nol; (2) $y^{(4)} + 4y = 0$ dengan syarat impuls $8\delta(t-1)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ODE tunggal orde tinggi; sistem matriks orde pertama menjadi milik Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 8 dan Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa untuk impuls orde tiga, turunan $y$ dan $y'$ tetap kontinu dan hanya $y''$ yang melompat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita beban dinyalakan lalu dimatikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah fisik nyata dengan siklus penyalaan dan pemadaman beban (mekanik pegas-peredam, pendinginan termal, pengisian tangki, dan saklar rangkaian) ke dalam MNA fungsi langkah.</p>

  <details>
  <summary><h3>A. Pegas-massa dengan gaya dorong berdurasi terbatas</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan sistem massa-pegas-peredam yang diberi gaya dorong konstan $F_0$ selama $[t_1, t_2)$ lalu dilepas.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan gerak beserta satuan SI lengkap, menyelesaikannya dengan Laplace, dan menafsirkan posisi serta kecepatan saat gaya dilepas [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Model $m x'' + c x' + k x = F_0[u_{t_1}(t) - u_{t_2}(t)]$; satuan ($\text{kg}, \text{N}\cdot\text{s/m}, \text{N/m}, \text{m}$); analisis dua kondisi (saat gaya aktif vs. setelah dilepas).</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan gaya $F_0$ dalam Newton ($\text{N}$), massa $m$ dalam $\text{kg}$, konstanta pegas $k$ dalam $\text{N/m}$, redaman $c$ dalam $\text{N}\cdot\text{s/m}$, dan simpangan $x$ dalam meter ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$m x'' + c x' + k x = F_0[u_{t_1}(t) - u_{t_2}(t)]$, $x(0) = x_0, x'(0) = v_0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: massa $m = 1\text{ kg}$, $c = 2\text{ N}\cdot\text{s/m}$, $k = 5\text{ N/m}$ diberi gaya $F_0 = 10\text{ N}$ pada $[0, 2)$ lalu dilepas ($x(0)=x'(0)=0$). $X(s) = \frac{10(1-e^{-2s})}{s[(s+1)^2+4]}$. Menggunakan hasil Contoh 7C: $x(t) = 2[1 - e^{-t}(\cos 2t + \frac{1}{2}\sin 2t)] - 2u_2(t)[1 - e^{-(t-2)}(\cos 2(t-2) + \frac{1}{2}\sin 2(t-2))]$. Latihan: hitung $x(2)$ dan jelaskan perilaku $x(t)$ untuk $t > 2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau satu derajat kebebasan (satu massa); sistem dua massa tergandeng menjadi milik Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 7C dan Bab 7E pada pemodelan mekanika klasik.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan gram atau sentimeter tanpa mengonversinya terlebih dahulu ke satuan SI ($\text{kg}$ dan $\text{m}$).</p>
  </details>

  <details>
  <summary><h3>B. Tangki fluida dengan katup dibuka lalu ditutup</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan ketinggian air atau konsentrasi zat terlarut dalam tangki teraduk saat aliran masuk dinyalakan pada $t = a$ dan dimatikan pada $t = b$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ODE neraca massa orde satu berinput pulsa persegi, menyelesaikannya, dan menghitung volume atau konsentrasi puncak saat katup ditutup [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Neraca laju $V \frac{dC}{dt} = q_{\text{in}} C_{\text{in}}(t) - q_{\text{out}} C(t)$ dengan $q_{\text{in}} = q_{\text{out}} = q$; konstanta waktu tinggal $\tau = V/q$; penyelesaian untuk $C_{\text{in}}(t) = C_0[u_a(t) - u_b(t)]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume tangki $V$ ($\text{L}$), laju alir $q$ ($\text{L/menit}$), konsentrasi $C$ ($\text{g/L}$), dan waktu tinggal $\tau = V/q$ ($\text{menit}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{dC}{dt} + \frac{1}{\tau} C = \frac{C_0}{\tau}[u_a(t) - u_b(t)]$, dengan $C(t) = C_0 u_a(t)(1 - e^{-(t-a)/\tau}) - C_0 u_b(t)(1 - e^{-(t-b)/\tau})$ bila $C(0)=0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki $V = 100\text{ L}$, laju alir $q = 20\text{ L/menit}$ ($\tau = 5\text{ menit}$). Zat $C_0 = 10\text{ g/L}$ dialirkan pada $[0, 10)$ menit lalu air murni masuk. Maka $C(t) = 10(1-e^{-t/5}) - 10 u_{10}(t)(1-e^{-(t-10)/5})$. Konsentrasi puncak terjadi saat $t = 10$: $C(10) = 10(1 - e^{-2}) \approx 8{,}647\text{ g/L}$. Latihan: hitung kapan konsentrasi turun kembali di bawah $1\text{ g/L}$ setelah $t = 10$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada satu tangki dengan volume konstan; sistem dua tangki terhubung adalah milik Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menerapkan model orde satu Bab 6 dan Bab 9B pada sistem proses kimia/lingkungan sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menulis koefisien $C_0$ tanpa membaginya dengan waktu tinggal $\tau$ di ruas kanan persamaan diferensial.</p>
  </details>

  <details>
  <summary><h3>C. Pendinginan dan pemanasan ruang dengan pemanas berjadwal</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan perubahan suhu ruangan menggunakan hukum pendinginan Newton ketika pemanas menyala pada $[t_1, t_2)$ lalu mati.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan deviasi suhu $\theta(t) = T(t) - T_{\text{ling}}$, menyelesaikannya dengan fungsi langkah, dan menentukan suhu maksimum ruangan [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Model $C_th \frac{dT}{dt} = -h(T - T_a) + P_0[u_{t_1}(t) - u_{t_2}(t)]$; pergeseran variabel deviasi $\theta = T - T_a$; interpretasi kurva naik lalu turun kembali ke suhu lingkungan $T_a$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas panas $C_{th}$ ($\text{J/K}$), koefisien pindah panas $h$ ($\text{W/K}$), daya pemanas $P_0$ ($\text{W}$), suhu lingkungan $T_a$ ($^\circ\text{C}$), konstanta waktu termal $\tau = C_{th}/h$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\theta' + \frac{1}{\tau}\theta = \frac{P_0}{C_{th}}[u_{t_1}(t) - u_{t_2}(t)]$, dengan kenaikan suhu tunak bila terus menyala adalah $\Delta T_{ss} = P_0 / h$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang bersuhu awal $20^\circ\text{C}$ ($= T_a$), $\tau = 2\text{ jam}$, $\Delta T_{ss} = 15^\circ\text{C}$. Pemanas menyala $t \in [1, 5)$ jam. Maka $\theta(t) = 15 u_1(t)(1 - e^{-(t-1)/2}) - 15 u_5(t)(1 - e^{-(t-5)/2})$. Suhu maksimum di $t = 5$: $T(5) = 20 + 15(1 - e^{-2}) \approx 32{,}97^\circ\text{C}$. Latihan: ubah daya pemanas menjadi dua tahap ($P_0$ di $[0,2)$, $2P_0$ di $[2,4)$, lalu mati).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan suhu ruang seragam (model parameter terkonsentrasi); perpindahan panas spasial (PDE) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menggunakan struktur matematis yang sama dengan Bab 16B namun dalam konteks termal dan satuan daya SI.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kembali suhu lingkungan $T_a$ saat mengonversi solusi deviasi $\theta(t)$ menjadi suhu aktual $T(t)$.</p>
  </details>

  <details>
  <summary><h3>D. Rangkaian RC dan RL dengan tegangan pulsa</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan rangkaian seri RC (untuk tegangan kapasitor $v_C$) dan RL (untuk arus induktor $i_L$) yang diberi pulsa tegangan kotak.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ODE orde satu dari hukum tegangan Kirchhoff, menyelesaikan respons pengisian-pengosongan, dan memverifikasi kontinuitas $v_C$ serta $i_L$ [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Rangkaian RC: $RC v_C' + v_C = V_s[u_a(t) - u_b(t)]$; rangkaian RL: $L i_L' + R i_L = V_s[u_a(t) - u_b(t)]$; syarat kontinuitas variabel energi ($v_C$ dan $i_L$) saat saklar berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi $R$ ($\Omega$), kapasitansi $C$ ($\text{F}$), induktansi $L$ ($\text{H}$), tegangan $V_s$ ($\text{V}$), arus $i$ ($\text{A}$). Konstanta waktu $\tau_{RC} = RC$ dan $\tau_{RL} = L/R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk RL berarus awal $i_L(0)=0$: $i_L(t) = \frac{V_s}{R} u_a(t)(1 - e^{-R(t-a)/L}) - \frac{V_s}{R} u_b(t)(1 - e^{-R(t-b)/L})$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangkaian RL dengan $R = 10\,\Omega$, $L = 2\text{ H}$ ($\tau = 0{,}2\text{ s}$) diberi pulsa $V_s = 50\text{ V}$ selama $[0, 0{,}4)$ s. Arus puncak di $t = 0{,}4\text{ s}$: $i_L(0{,}4) = 5(1 - e^{-2}) \approx 4{,}323\text{ A}$. Setelah $t = 0{,}4\text{ s}$, arus meluruh sebagai $4{,}323 e^{-5(t-0{,}4)}\text{ A}$. Latihan: kerjakan rangkaian RC ($R = 100\,\Omega, C = 0{,}01\text{ F}$) dengan pulsa $20\text{ V}$ di $[0, 2)$ s.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup rangkaian orde satu RC/RL pulsa tunggal; rangkaian RLC berdenyut dibahas mendalam sebagai kajian kasus di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memakai model orde satu Bab 6 dan Bab 11; menyiapkan dasar konteks kelistrikan untuk Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis tegangan resistor $v_R$ tetap kontinu saat saklar dibuka-tutup (padahal $v_R$ boleh melompat; hanya $v_C$ dan $i_L$ yang kontinu).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan respon energi terhadap impuls dan pulsa</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif respons akhir sistem pegas-massa terhadap pulsa $F_0 = I/w$ selama $w$ detik versus impuls ideal $I\,\delta(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi kinetik/potensial yang tersimpan sesaat sesudah beban selesai dan mengevaluasi galat relatif hampiran impuls [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Membandingkan $x_{\text{pulsa}}(t)$ dan $x_{\text{impuls}}(t)$ untuk $t \ge w$ pada $m x'' + k x = g(t)$; perhitungan galat puncak untuk $w = 0{,}5 T_n$, $0{,}2 T_n$, dan $0{,}05 T_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo respons impuls tak teredam adalah $A_{\text{imp}} = I / (m\omega_0)$; amplitudo pulsa berlebar $w$ adalah $A_{\text{pulsa}} = \frac{2 I}{m\omega_0^2 w}\sin(\omega_0 w / 2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio amplitudo: $\frac{A_{\text{pulsa}}}{A_{\text{imp}}} = \frac{\sin(\omega_0 w / 2)}{\omega_0 w / 2} = \operatorname{sinc}\left(\frac{\omega_0 w}{2}\right)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\omega_0 = 2\text{ rad/s}$ ($T_n = \pi \approx 3{,}14\text{ s}$): bila $w = 0{,}2\text{ s}$, sudut $\theta = \omega_0 w / 2 = 0{,}2\text{ rad}$, rasio $= \sin(0{,}2)/0{,}2 \approx 0{,}9933$ (galat $< 0{,}7\%$). Bila $w = 1\text{ s}$, $\theta = 1$, rasio $= \sin(1)/1 \approx 0{,}8415$ (galat hampir $16\%$). Latihan: hitung galat relatif untuk $w = 0{,}5\text{ s}$ dan $w = \pi\text{ s}$ (kasus khusus nol!).</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami analisis Fourier dari fungsi $\operatorname{sinc}$; cukup sebagai uji kelayakan pendekatan impuls.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan bukti numerik tepat atas klaim pendekatan impuls di Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pendekatan impuls selalu aman tanpa memeriksa besarnya sudut $\omega_0 w / 2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir respon sesaat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan teknik taksiran cepat perilaku transien sesaat setelah waktu tunda $t = c$ (kemiringan awal, kelengkungan awal, waktu naik, dan waktu menetap) tanpa harus menginvers penuh.</p>

  <details>
  <summary><h3>A. Teorema nilai awal lokal di $t = c^+$</h3></summary>

  <p><strong>Catatan:</strong> Mengadaptasi Teorema Nilai Awal dari Buku 13 untuk menaksir $y(c^+)$ dan $y'(c^+)$ langsung dari koefisien $e^{-cs} F_c(s)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai dan turunan sesaat sesudah gaya bertunda aktif pada $t = c$ hanya dengan mengambil limit $s \to \infty$ pada faktor rasionalnya [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Pengeluaran faktor $e^{-cs}$; penerapan $\lim_{s\to\infty} s F_c(s) = \Delta y(c^+)$; penerapan $\lim_{s\to\infty} s[s F_c(s) - \Delta y(c^+)] = \Delta y'(c^+)$; syarat tidak adanya suku impuls di $t > c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk suku bertunda $e^{-cs} F_c(s)$ (di mana $F_c(s)$ adalah fungsi rasional murni), perubahan nilai sesaat di $t = c^+$ adalah $\Delta y(c) = \lim_{s\to\infty} s F_c(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta y(c) = \lim_{s\to\infty} s F_c(s)$ dan $\Delta y'(c) = \lim_{s\to\infty} s[s F_c(s) - \Delta y(c)]$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari blok bertunda $e^{-3s}\frac{6}{s(s+2)(s+3)}$, $\Delta y(3) = \lim \frac{6}{(s+2)(s+3)} = 0$, $\Delta y'(3) = \lim \frac{6s}{(s+2)(s+3)} = 0$, dan $\Delta y''(3) = \lim \frac{6s^2}{(s+2)(s+3)} = 6$ (cocok dengan lompatan percepatan ODE). Latihan: taksir $\Delta y(2)$ dan $\Delta y'(2)$ dari $e^{-2s}\frac{4s+1}{s^2+3s+2}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada fungsi rasional sejati di belakang $e^{-cs}$ tanpa osilasi tak teredam murni di batas tak hingga.</p>
  <h4>Keterkaitan</h4><p>Memperluas Teorema Nilai Awal Buku 13 ke domain waktu tunda; langsung mempermudah uji mandiri hasil Bab 7 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasukkan faktor $e^{-cs}$ ke dalam limit $s \to \infty$ sehingga selalu mendapatkan hasil nol yang tidak informatif.</p>
  </details>

  <details>
  <summary><h3>B. Ekspansi pangkat $1/s$ untuk perilaku dini</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan $F_c(s)$ dalam deret kuasa $1/s$ (melalui pembagian panjang) untuk memperoleh hampiran Taylor solusi tepat di dekat $t = c^+$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dua atau tiga suku pertama ekspansi waktu $(t - c)^k/k!$ langsung dari ekspansi frekuensi tanpa mencari akar $P(s)$ [S4].</p>
  <h4>Poin bahasan</h4><p>Pembagian panjang terurut pangkat menurun $s$; invers suku per suku $1/s^{k+1} \mapsto (t-c)^k/k!$; membandingkan hampiran dini dengan solusi eksak pada selang kecil $[c, c + \Delta t]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $F_c(s) = \frac{a_1}{s} + \frac{a_2}{s^2} + \frac{a_3}{s^3} + \dots$ konvergen untuk $|s| > R$, maka untuk $t$ dekat $c^+$ berlaku $\Delta y(t) = a_1 + a_2(t-c) + a_3\frac{(t-c)^2}{2!} + \dots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Invers suku-per-suku: $\mathcal{L}^{-1}\left\{e^{-cs}\sum_{k=0}^\infty \frac{a_{k+1}}{s^{k+1}}\right\} = u_c(t)\sum_{k=0}^\infty a_{k+1} \frac{(t-c)^k}{k!}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $F_c(s) = \frac{5}{s(s^2+2s+5)} = \frac{5}{s^3} - \frac{10}{s^4} + \dots$. Maka dekat $t = c^+$, $\Delta y(t) \approx \frac{5}{2}(t-c)^2 - \frac{5}{3}(t-c)^3$. Uji banding dengan Contoh 7C pada $t - c = 0{,}1$: eksak $1 - e^{-0{,}1}(\cos 0{,}2 + 0{,}5\sin 0{,}2) \approx 0{,}0234$; hampiran $0{,}025 - 0{,}00167 = 0{,}0233$. Latihan: cari 3 suku pertama dekat $t = 1^+$ untuk $e^{-s}\frac{4}{s(s+2)^2}$.</p>
  <h4>Batas Cakupan</h4><p>Hampiran hanya akurat untuk $(t - c)$ kecil dan tidak menggantikan invers penuh untuk analisis jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17A dengan informasi kelengkungan dan arah awal kurva di titik nyala $t = c$.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan ekspansi Taylor ini untuk menaksir perilaku di $t \to \infty$ di mana suku $(t-c)^k$ justru divergen.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir waktu naik dan waktu menetap orde satu</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan konstanta waktu $\tau = 1/a$ untuk memperkirakan secara cepat durasi respon mencapai $63{,}2\%$, $90\%$, dan $98\%$ dari perubahan akhir.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir durasi transien pada setiap segmen beban tangga orde satu hanya dari nilai $\tau$ tanpa menghitung logaritma atau grafik [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Patokan standar $1\tau \approx 63{,}2\%$, $2\tau \approx 86{,}5\%$, $3\tau \approx 95{,}0\%$, $4\tau \approx 98{,}2\%$, $5\tau \approx 99{,}3\%$; taksiran waktu naik $t_r$ ($10\%\to 90\%$) $\approx 2{,}2\tau$; kriteria apakah pulsa lebih pendek atau lebih panjang dari $5\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu $\tau$ adalah waktu yang dibutuhkan respon langkah orde satu untuk mencapai $(1 - e^{-1}) \approx 63{,}2\%$ dari perubahan totalnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(t) = y_{ss}(1 - e^{-(t-c)/\tau})$: waktu menuju fraksi $p$ adalah $t_p - c = -\tau \ln(1 - p)$; khususnya $t_{90\%} - t_{10\%} = \tau\ln 9 \approx 2{,}197\tau$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tangki Bab 16B ($\tau = 5\text{ menit}$), waktu untuk mencapai $95\%$ konsentrasi akhir adalah sekitar $3\tau = 15\text{ menit}$, dan waktu menetap ($98\%$) sekitar $4\tau = 20\text{ menit}$. Karena katup hanya dibuka $10\text{ menit}$ ($2\tau$), wajar ia hanya mencapai $\approx 86{,}5\%$. Latihan: hitung taksiran waktu menetap $2\%$ untuk rangkaian RL dengan $R = 25\,\Omega$ dan $L = 0{,}5\text{ H}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku tepat untuk sistem orde satu murni; analisis transien orde dua lengkap (termasuk spesifikasi desain kontrol) dibahas pada Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara cepat perilaku angka-angka pada soal cerita Bab 16B-16D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem sudah tunak tepat pada $t = \tau$ padahal pada $t = \tau$ masih tersisa $36{,}8\%$ selisih menuju nilai akhir.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir waktu menetap dan selubung orde dua</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan bagian real akar $-\alpha$ untuk menaksir selubung peluruhan $e^{-\alpha(t-c)}$ dan waktu menetap $t_s \approx 4/\alpha$ pada respon langkah maupun impuls.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan seberapa cepat osilasi teredam mereda dan berapa kali osilasi terjadi sebelum tenang tanpa menyelesaikan ODE penuh [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Selubung $\pm A e^{-\alpha(t-c)}$; waktu menetap kriteria $2\%$: $t_s \approx 4/\alpha$; kriteria $5\%$: $t_s \approx 3/\alpha$; perkiraan jumlah siklus osilasi dalam $t_s$ melalui $N \approx \frac{\omega_d t_s}{2\pi}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter $\alpha$ adalah laju peluruhan eksponensial (kebalikan konstanta waktu selubung $\tau_e = 1/\alpha$) dan $\omega_d$ adalah frekuensi teredam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu menetap kriteria $2\%$ diaproksimasi sebagai $t_s - c \approx 4/\alpha$ dan jumlah siklus tampak selama transien adalah $N \approx \frac{2\omega_d}{\pi \alpha}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem Bab 16A ($x'' + 2x' + 5x = 10u_0(t)$), $\alpha = 1, \omega_d = 2$. Waktu menetap $2\%$: $t_s \approx 4/1 = 4\text{ s}$. Periode teredam $T_d = 2\pi/2 = \pi \approx 3{,}14\text{ s}$, sehingga dalam $4\text{ s}$ hanya terjadi sekitar $1{,}3$ siklus osilasi. Latihan: taksir $t_s$ dan jumlah siklus untuk $y'' + 4y' + 40y = 40 u_1(t)$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $t_s \approx 4/\alpha$ adalah pendekatan praktis (bukan batas atas mutlak karena faktor $\cos$ dan $\sin$); kajian formal pole-zero berada di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17C untuk sistem orde dua dan membantu pemeriksaan kelayakan grafik Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi alami tak teredam $\omega_0$ untuk menghitung periode osilasi padahal redaman besar menggesernya ke $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$.</p>
  </details>

  <details>
  <summary><h3>E. Taksiran cepat efek lebar pulsa terhadap puncak</h3></summary>

  <p><strong>Catatan:</strong> Membedakan rezim pulsa pendek ($w \ll \tau$ atau $w \ll T_n$), pulsa menengah, dan pulsa panjang ($w \ge 4\tau$) untuk memprediksi puncak tanpa kalkulasi penuh.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan durasi pulsa terhadap skala waktu sistem dan menaksir apakah puncak mendekati nilai tunak langkah atau respon impuls [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Rezim pulsa panjang ($w \ge 4\tau$): puncak $\approx y_{ss}$; rezim pulsa pendek ($w \ll \tau$): puncak $\approx (w/\tau) y_{ss}$ (orde satu) atau respon impuls $I/(m\omega_0)$ (orde dua); transisi rezim menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tanpa dimensi $\rho = w / \tau$ (orde satu) atau $\rho = w / T_n$ (orde dua) menentukan rezim dinamika respon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk orde satu: $y_{\max} = y_{ss}(1 - e^{-\rho})$. Bila $\rho \ll 1$, $1 - e^{-\rho} \approx \rho$, sehingga $y_{\max} \approx \frac{F_0 w}{a_1} = \frac{I}{a_1}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada RC dengan $\tau = 1\text{ s}$ dan $V_s = 10\text{ V}$: jika lebar pulsa $w = 0{,}05\text{ s}$ ($\rho = 0{,}05$), $v_{C,\max} \approx 0{,}05 \times 10 = 0{,}5\text{ V}$ (tepatnya $0{,}488\text{ V}$). Jika $w = 5\text{ s}$ ($\rho = 5$), $v_{C,\max} \approx 10\text{ V}$ (tepatnya $9{,}93\text{ V}$). Latihan: taksir $v_{C,\max}$ untuk $w = 0{,}1\text{ s}$ dan $w = 4\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prediksi urutan besar dan intuisi fisis; untuk nilai eksak tetap gunakan rumus tertutup Bab 7-10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum masuk ke kajian kasus terpadu rangkaian saklar berdenyut di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pulsa sangat pendek selalu cukup untuk membawa sistem mencapai tegangan/posisi puncak penuh $y_{ss}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus saklar rangkaian berdenyut</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh teknik Buku 14 dalam satu kajian kasus utuh: rangkaian seri RLC yang disambungkan ke pulsa tegangan berdenyut, ditambah perbandingan rezim redaman, impuls tegangan, dan jembatan batas menuju Buku 15 dan 16.</p>

  <details>
  <summary><h3>A. Model rangkaian seri RLC dengan tegangan saklar</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial orde dua untuk muatan $q(t)$ dan arus $i(t)$ pada rangkaian seri RLC saat saklar menutup di $t = t_1$ dan membuka di $t = t_2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan integro-diferensial Kirchhoff dan mengubahnya menjadi MNA orde dua dalam $q(t)$ beserta satuan SI lengkap [S1, S2].</p>
  <h4>Poin bahasan</h4><p>Hukum tegangan Kirchhoff $L i' + R i + \frac{1}{C}\int i\,dt = v_s(t)$; hubungan $i = dq/dt$; konversi ke ODE $L q'' + R q' + \frac{1}{C} q = v_s(t)$; syarat awal $q(0) = 0, i(0) = 0$; pemodelan $v_s(t) = V_0[u_{t_1}(t) - u_{t_2}(t)]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan kapasitor $q$ ($\text{C}$), arus $i = q'$ ($\text{A}$), $L$ ($\text{H}$), $R$ ($\Omega$), $C$ ($\text{F}$), tegangan sumber $v_s$ ($\text{V}$). Parameter redaman $\alpha = R/(2L)$ dan frekuensi alami $\omega_0 = 1/\sqrt{LC}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$q'' + \frac{R}{L} q' + \frac{1}{LC} q = \frac{V_0}{L}[u_{t_1}(t) - u_{t_2}(t)]$, dengan $q(0) = q_0$ dan $q'(0) = i_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh spesifikasi kasus: $L = 1\text{ H}$, $R = 2\,\Omega$, $C = 0{,}2\text{ F}$ ($1/C = 5\text{ F}^{-1}$), pulsa $V_0 = 10\text{ V}$ pada $[0, 2)$ s, kondisi awal nol. Persamaan: $q'' + 2q' + 5q = 10[u_0(t) - u_2(t)]$, sehingga $\alpha = 1\text{ s}^{-1}, \omega_0 = \sqrt{5}\text{ rad/s}, \omega_d = 2\text{ rad/s}$ (teredam kurang). Latihan: tuliskan persamaan jika $R$ dinaikkan menjadi $6\,\Omega$ (cek tipe redamannya).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu loop RLC seri; rangkaian dua loop tergandeng diselesaikan dengan sistem persamaan di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pemodelan saklar Bab 1C, Bab 3A, dan Bab 16D ke persamaan orde dua lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menulis sumber tegangan $V_0$ tanpa membaginya dengan $L$ setelah menormalkan koefisien $q''$ menjadi $1$.</p>
  </details>

  <details>
  <summary><h3>B. Penyelesaian muatan dan arus terhadap pulsa tunggal</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan MNA RLC dari Bab 18A dengan transformasi Laplace untuk memperoleh ekspresi tertutup $q(t)$ dan $i(t) = q'(t)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $Q(s)$ dan $I(s) = s Q(s)$, menginvers keduanya secara tepat, dan memastikan kontinuitas muatan $q$ serta arus $i$ di $t = 2$ [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Transformasi $Q(s) = \frac{10(1-e^{-2s})}{s[(s+1)^2+4]}$; invers $q(t)$; penurunan $I(s) = \frac{10(1-e^{-2s})}{(s+1)^2+4}$; invers $i(t)$; verifikasi bahwa $i(t) = q'(t)$ dan kedua variabel kontinu di $t = 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $q(0) = 0$, arus di domain $s$ memenuhi $I(s) = s Q(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I(s) = \frac{5 \cdot 2}{(s+1)^2 + 4}(1 - e^{-2s}) \implies i(t) = 5 e^{-t}\sin(2t) - 5 u_2(t) e^{-(t-2)}\sin(2(t-2))$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari Bab 18A, $q(t) = 2[1 - e^{-t}(\cos 2t + \frac{1}{2}\sin 2t)] - 2u_2(t)[1 - e^{-(t-2)}(\cos 2(t-2) + \frac{1}{2}\sin 2(t-2))]$. Cek turunan pertama untuk $0 < t < 2$: $q'(t) = 2e^{-t}(\cos 2t + \frac{1}{2}\sin 2t + 2\sin 2t - \cos 2t) = 5e^{-t}\sin(2t) = i(t)$ (cocok!). Uji kontinuitas di $t=2$: $q(2^+) = q(2^-)$ dan $i(2^+) = i(2^-)$. Latihan: hitung nilai $q(2)$ dan $i(2)$ secara numerik.</p>
  <h4>Batas Cakupan</h4><p>Hanya memproses pulsa tunggal pada $[0, 2)$; respon terhadap tegangan berdenyut ganda dibahas pada Bab 18C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 7C dan Bab 11B pada studi kasus fisika-listrik.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $q(t)$ dengan aturan rantai tanpa memasukkan suku turunan dari faktor eksponensial $e^{-t}$ sehingga $q'(t) \ne i(t)$.</p>
  </details>

  <details>
  <summary><h3>C. Rangkaian berdenyut dua pulsa berturut-turut</h3></summary>

  <p><strong>Catatan:</strong> Mengulangi pulsa tegangan $10\text{ V}$ pada $[0, 2)$ dan $[4, 6)$ lalu menganalisis penumpukan arus dan tegangan kapasitor pada pulsa kedua.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan superposisi waktu-tunda dari Bab 9C untuk menemukan respon dua pulsa tanpa mengulangi dekomposisi pecahan parsial [S2, S3].</p>
  <h4>Poin bahasan</h4><p>Input $v_s(t) = 10[u_0(t) - u_2(t) + u_4(t) - u_6(t)]$; pemanfaatan ulang solusi dasar $i_p(t)$ dari Bab 18B; evaluasi $i(4), i(5), i(6)$; perbandingan puncak pulsa kedua vs. puncak pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem RLC linier, arus total dua pulsa adalah $i(t) = i_p(t) + u_4(t) i_p(t - 4)$, di mana $i_p(t)$ adalah arus respon pulsa tunggal $[0, 2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$i(t) = 5\left[e^{-t}\sin 2t - u_2(t)e^{-(t-2)}\sin 2(t-2) + u_4(t)e^{-(t-4)}\sin 2(t-4) - u_6(t)e^{-(t-6)}\sin 2(t-6)\right]$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perhatikan waktu menetap Bab 17D untuk $\alpha = 1$: $t_s \approx 4\text{ s}$. Artinya saat pulsa kedua tiba di $t = 4\text{ s}$, sisa transien pulsa pertama baru menyisakan $\sim e^{-4} \approx 1{,}8\%$ energi, sehingga puncak pulsa kedua hampir identik dengan pulsa pertama. Cek $i(4^-) = 5e^{-4}\sin 8 - 5e^{-2}\sin 4 \approx 0{,}090 + 0{,}512 = 0{,}603\text{ A}$ (relatif kecil dibanding puncak pertama $i(\pi/4) \approx 2{,}28\text{ A}$). Latihan: ubah jarak jeda menjadi pulsa kedua di $[2{,}5, 4{,}5)$ dan lihat apakah arus puncak membesar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua pulsa berjarak; deretan pulsa tak hingga dianalisis dengan konsep Bab 9E.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Bab 9C, taksiran waktu menetap Bab 17D, dan model RLC Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rangkaian sudah benar-benar kosong ($i=0, q=0$) saat pulsa kedua tiba di $t = 4\text{ s}$ tanpa menghitung sisa eksponensialnya.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan tiga rezim redaman rangkaian RLC</h3></summary>

  <p><strong>Catatan:</strong> Menvariasikan resistansi $R$ pada rangkaian $L = 1\text{ H}, C = 0{,}2\text{ F}$ dari $2\,\Omega$ (kurang), $2\sqrt{5}\,\Omega$ (kritis), hingga $6\,\Omega$ (lebih).</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan bentuk respon arus $i(t)$ terhadap pulsa tegangan yang sama di ketiga rezim redaman serta mengidentifikasi keuntungan teknis masing-masing [S1, S3].</p>
  <h4>Poin bahasan</h4><p>Redaman kritis $R_c = 2\sqrt{L/C} = 2\sqrt{5} \approx 4{,}472\,\Omega$; solusi $i(t)$ teredam kritis; solusi $i(t)$ teredam lebih ($R=6\,\Omega$); perbandingan waktu naik, overshoot muatan $q$, dan sisa arus di $t = 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi kritis seri RLC adalah $R_c = 2\sqrt{L/C}$ (terjadi saat $\alpha = \omega_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $R = R_c$: $I_p(s) = \frac{10(1-e^{-2s})}{(s+\sqrt{5})^2} \implies i(t) = 10 t e^{-\sqrt{5}t} - 10 u_2(t)(t-2)e^{-\sqrt{5}(t-2)}$. Untuk $R = 6$: $I_p(s) = \frac{10(1-e^{-2s})}{(s+1)(s+5)} \implies i(t) = \frac{5}{2}[(e^{-t}-e^{-5t}) - u_2(t)(e^{-(t-2)}-e^{-5(t-2)})]$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan kecepatan pulsa di $t = 1\text{ s}$: teredam kurang ($R=2$): $5e^{-1}\sin 2 \approx 1{,}67\text{ A}$; teredam kritis ($R\approx 4{,}47$): $10 e^{-2{,}236} \approx 1{,}07\text{ A}$; teredam lebih ($R=6$): $2{,}5(e^{-1}-e^{-5}) \approx 0{,}90\text{ A}$. Terlihat kenaikan $R$ meredam osilasi sekaligus mengecilkan puncak arus. Latihan: tentukan nilai $t$ saat arus mencapai puncak di masing-masing rezim.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan variasi $R$; perancangan filter frekuensi aktif/pasif dan fungsi transfer merupakan bagian Buku 15.</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung ketiga kasus Bab 7A-7C di dalam satu skenario perangkat fisik nyata.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung nilai resistansi kritis dengan melupakan faktor $2$ pada rumus $R_c = 2\sqrt{L/C}$.</p>
  </details>

  <details>
  <summary><h3>E. Lonjakan tegangan impuls pada rangkaian RLC</h3></summary>

  <p><strong>Catatan:</strong> Menguji respons rangkaian RLC Bab 18A ketika sumber pulsa diganti lonjakan tegangan petir/switching $v_s(t) = V_I\,\delta(t - 1)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus sesaat setelah lonjakan impuls tegangan, membuktikan kontinuitas muatan $q(1)$ dan lompatan arus $i(1^+)-i(1^-) = V_I/L$ [S1, S4].</p>
  <h4>Poin bahasan</h4><p>Model $q'' + 2q' + 5q = V_I\delta(t-1)$ dengan $V_I = 4\text{ V}\cdot\text{s}$ ($L = 1\text{ H}$); solusi $q(t)$ dan $i(t)$; pemeriksaan fisik bahwa arus induktor dapat melompat jika ada impuls tegangan ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks magnetik $\lambda = L i$ berubah secara instan sebesar $\Delta \lambda = \int v_s(t)\,dt = V_I$ ketika dikenai impuls tegangan $V_I\delta(t-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Q(s) = \frac{4 e^{-s}}{(s+1)^2 + 4} \implies q(t) = 2 u_1(t) e^{-(t-1)}\sin(2(t-1))$ dan $i(t) = q'(t) = 2 u_1(t) e^{-(t-1)}[2\cos 2(t-1) - \sin 2(t-1)]$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji nilai tepat di $t = 1^+$: muatan $q(1^+) = 2\sin(0) = 0$ (kontinu dengan $q(1^-)=0$), sedangkan arus $i(1^+) = 2[2\cos(0) - 0] = 4\text{ A} = V_I/L$ (lompatan arus instan akibat tegangan impuls tak hingga). Energi magnetik awal sesaat pasca-impuls: $\frac{1}{2} L i^2 = 8\text{ J}$. Latihan: selesaikan lonjakan yang sama pada rangkaian teredam kritis $R = 2\sqrt{5}\,\Omega$ dan cek $i(1^+)$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan model ideal untuk memahami respon sesaat; lonjakan tegangan nyata memiliki durasi mikrodetik dan tegangan batas tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10B pada model kelistrikan untuk melengkapi perbandingan pulsa vs. impuls.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus induktor tetap nol di $t = 1^+$ karena mengacu aturan pulsa berhingga, lupa bahwa impuls tegangan ideal menghasilkan $\Delta i = V_I/L$.</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan buku dan jembatan ke Buku 15 serta Buku 16</h3></summary>

  <p><strong>Catatan:</strong> Menutup Buku 14 dengan peta batas cakupan tegas yang memisahkan materi transformasi diskontinu/impuls dari fungsi transfer, konvolusi, dan sistem persamaan diferensial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan soal lanjutan yang melampaui Buku 14 ke rujukan yang tepat dalam Rumpun 04 (Buku 15 atau Buku 16) [S1, S2, S3].</p>
  <h4>Poin bahasan</h4><p>Ringkasan kompetensi tuntas Buku 14 (langkah, pergeseran-$t$, impuls Dirac, MNA orde dua/tinggi diskontinu); batas ke Buku 15 (fungsi transfer $H(s) = Y(s)/U(s)$, respon impuls $h(t)$, konvolusi); batas ke Buku 16 (sistem 2-3 peubah linier).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan masalah: (1) satu ODE dengan input $u_c, \delta$ milik Buku 14; (2) analisis rasio keluaran/masukan, integral konvolusi, dan respon masukan sembarang milik Buku 15; (3) beberapa ODE terkopel $x(t), y(t)$ milik Buku 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta navigasi Rumpun 04: $\text{Buku 13 (dasar)} \to \text{Buku 14 (step, impuls, MNA)} \to \text{Buku 15 (transfer, konvolusi)} \to \text{Buku 16 (sistem linier)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasifikasi soal: (a) $y'' + 4y = 3u_2(t) - \delta(t-5)$ termasuk cakupan Buku 14; (b) cari respon $y'' + 4y = f(t)$ melalui $\int_0^t h(t-\tau)f(\tau)\,d\tau$ untuk masukan sembarang $f(t)$ diarahkan ke Buku 15; (c) selesaikan sistem dua loop rangkaian $L_1 i_1' + R(i_1-i_2) = v(t)$ dan $L_2 i_2' + R(i_2-i_1) = 0$ diarahkan ke Buku 16. Latihan: klasifikasikan tiga soal berikut ke Buku 14, 15, atau 16 sesuai ciri input dan jumlah peubah terikatnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperkenalkan rumus baru atau menurunkan teorema konvolusi; murni menjadi penutup struktural dan jembatan kurikulum Rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 14 dan langsung mengantar pembaca ke Buku 15 (Fungsi Transfer, Respon Impuls, dan Konvolusi).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan teknik invers parsial berulang untuk masukan sembarang yang belum teridentifikasi, padahal seharusnya dialihkan ke teorema konvolusi di Buku 15.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). John Wiley &amp; Sons. Chapter 6 (Sections 6.3-6.5: Step Functions, Differential Equations with Discontinuous Forcing Functions, and Impulse Functions). ePub ISBN 978-1-119-37792-4; BRV ISBN 978-1-119-25600-7.</li>
  <li><strong>[S2]</strong> Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning. Chapter 7 (Sections 7.3 and 7.5: Operational Properties I and The Dirac Delta Function). ISBN 978-1-305-96572-0.</li>
  <li><strong>[S3]</strong> Kreyszig, E., Kreyszig, H., &amp; Norminton, E. J. (2011). <em>Advanced Engineering Mathematics</em> (10th ed.). John Wiley &amp; Sons. Chapter 6 (Sections 6.3-6.4: Unit Step Function, t-Shifting, and Short Impulses, Dirac's Delta Function). ISBN 978-0-470-45836-5.</li>
  <li><strong>[S4]</strong> Spiegel, M. R. (1965). <em>Schaum's Outline of Laplace Transforms</em>. McGraw-Hill. ISBN 0-070-60231-X.</li>
</ul>
