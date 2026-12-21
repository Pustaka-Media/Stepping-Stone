<h1>Sebaran Kontinu sebagai Alat Inferensi</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Sebaran kontinu (Normal, Eksponensial, Gamma, Beta, dan Seragam) beserta sifat, pemeriksaan kesesuaian, transformasi, peluang melewati batas, kapabilitas mutu, dan pemakaiannya pada data. Kalkulus penyusun densitas menjadi milik cabang Kalkulus, teori densitas umum menjadi milik cabang Probabilitas, dan sebaran uji sampel ($t$, $\chi^2$, $F$) menjadi milik Buku 09.</p>
<p><strong>Catatan:</strong> Seluruh angka contoh terhitung dalam cetak biru ini memakai dua kasus berjalan utama: ketepatan pengisian botol ($N(500, 4^2)$ mL dan $N(501{,}5, 3{,}5^2)$ mL pada spesifikasi $[492, 508]$ mL) serta waktu tunggu/masa pakai ($\mathrm{Exp}(0{,}2)$/menit, $\mathrm{Exp}(1/800)$/jam, dan $\mathrm{Gamma}(3, 4)$ menit) yang diverifikasi secara eksak hingga empat desimal.</p>

<details>
<summary><h2>Bab 1: Gagasan sebaran kontinu sebagai alat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara memodelkan data ukur kontinu sebagai peluang di bawah kurva kepekatan (PDF) dengan contoh utama volume pengisian botol dan waktu tunggu layanan.</p>

<details>
  <summary><h3>A. Model data ukur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali ciri peubah acak kontinu dan alasan peluang pada satu titik tepat selalu bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah ukur fisik seperti volume, waktu, panjang, dan berat pada rentang real.</li>
    <li>Perbedaan antara frekuensi histogram data sampel dan kurva fungsi kepekatan peluang $f(x)$.</li>
    <li>Konsep peluang sebagai luas daerah di antara dua batas $a$ dan $b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak kontinu $X$ mempunyai fungsi kepekatan peluang (PDF) $f(x) \ge 0$ dengan integral total $\int_{-\infty}^{\infty} f(x)\,dx = 1$ serta peluang selang $P(a \le X \le b) = \int_a^b f(x)\,dx$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi domain data ukur $D \subseteq \mathbb{R}$, verifikasi $f(x) \ge 0$ pada $D$, pastikan luas total sama dengan $1$, lalu baca $P(X = c) = 0$ untuk setiap titik tunggal $c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin pengisian botol ($X$ dalam mL), peluang volume tepat $500{,}000\text{ mL}$ adalah $0$, tetapi peluang pada selang $499{,}5 \le X \le 500{,}5\text{ mL}$ bernilai positif. Latihan: sebutkan tiga data ukur industri lain beserta selang toleransinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi statistik terapan; pembuktian teori ukuran dan integral Lebesgue tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan untuk seluruh sebaran kontinu pada Bab 2 sampai Bab 7 serta kajian botol pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tinggi kurva $f(x)$ langsung sebagai nilai peluang sehingga bingung bila $f(x) \gt 1$ pada selang sempit.</p>
  <p><strong>Catatan:</strong> Data ukur kontinu selalu perlu dinyatakan sebagai selang pengamatan, bukan titik tunggal.</p>
</details>

<details>
  <summary><h3>B. Contoh data ukur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan lima data ukur nyata ke domain, satuan, dan dugaan awal bentuk sebarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume pengisian botol air mineral (target $500\text{ mL}$).</li>
    <li>Waktu tunggu loket layanan pelanggan (dalam menit).</li>
    <li>Proporsi produk cacat per lot produksi (selang $[0,1]$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi distribusi kumulatif (CDF) didefinisikan sebagai $F(x) = P(X \le x) = \int_{-\infty}^{x} f(t)\,dt$ yang monoton tak turun dari $0$ hingga $1$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat satuan fisik data, tentukan apakah domain dua arah tak terbatas, nonnegatif ($x \ge 0$), atau terbatas ($0 \le x \le 1$), lalu pasang dugaan awal keluarga sebaran yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Volume botol $X \in (480, 520)$ mL cocok didekati Normal, waktu tunggu $T \ge 0$ cocok didekati Eksponensial atau Gamma, dan proporsi cacat $P \in [0,1]$ cocok didekati Beta. Latihan: klasifikasikan lima data ukur di kampus atau kantor Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan domain dan satuan; penaksiran parameter formal dengan metode kemungkinan maksimum berada di cabang Inferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung pemilihan model di Bab 10 dan tabel ringkas di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sebaran Normal tanpa memeriksa batas alami data seperti $T \ge 0$ atau $0 \le P \le 1$.</p>
  <p><strong>Catatan:</strong> Memeriksa satuan dan batas domain selalu mendahului pemilihan rumus sebaran.</p>
</details>

<details>
  <summary><h3>C. Memeriksa luas daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan luas total kurva kepekatan dan komplementer peluang ekor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat normalisasi luas total di bawah kurva sama dengan $1$.</li>
    <li>Hubungan peluang komplementer $P(X \gt a) = 1 - F(a)$.</li>
    <li>Perhitungan peluang selang $P(a \le X \le b) = F(b) - F(a)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap peubah kontinu berlaku $P(a \lt X \lt b) = P(a \le X \le b) = F(b) - F(a)$ karena titik ujung tidak menyumbang luas (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas bawah $F(a)$ dan batas atas $F(b)$, periksa $0 \le F(a) \le F(b) \le 1$, lalu ambil selisihnya; gunakan komplemen untuk menghitung ekor kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model botol $N(500, 4^2)$ dengan $LSL = 492$ mL dan $USL = 508$ mL diperoleh $F(492) = 0{,}0228$, $F(508) = 0{,}9772$, sehingga luas di dalam batas mutu adalah $0{,}97725 - 0{,}02275 = 0{,}9545$ (dibulatkan dari nilai eksak). Latihan: hitung luas selang $[496, 504]$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalkulus integrasi simbolik lanjutan menjadi cakupan cabang Kalkulus, bukan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada pemeriksaan luas daerah di Bab 2.C, Bab 3.C, dan Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai $F(a) + F(b)$ alih-alih mengurangkan $F(b) - F(a)$ saat mencari peluang selang.</p>
  <p><strong>Catatan:</strong> Untuk peubah kontinu, tanda ketidaksamaan ketat maupun tak ketat memberikan luas yang sama.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan bentuk sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menarik kesimpulan bentuk sebaran berdasarkan simetri, kemiringan, dan perilaku ekor kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri kurva simetris berbentuk lonceng dengan satu puncak.</li>
    <li>Ciri kurva menceng ke kanan untuk waktu tunggu dan masa pakai.</li>
    <li>Ciri kurva datar sebagai pembanding tanpa kecenderungan pusat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kemiringan populasi didefinisikan sebagai $\gamma_1 = E[(X - \mu)^3]/\sigma^3$ dengan $\gamma_1 = 0$ untuk sebaran simetris dan $\gamma_1 \gt 0$ untuk menceng kanan (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan posisi nilai rata-rata $\mu$, median $m$, dan modus: pada sebaran menceng kanan berlaku $\text{modus} \lt m \lt \mu$, sedangkan pada simetris ketiganya berimpit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus berjalan botol $N(500, 4^2)$ diperoleh $\mu = m = \text{modus} = 500$ mL ($\gamma_1 = 0$). Sebaliknya, pada waktu tunggu $\mathrm{Exp}(0{,}2)$ diperoleh modus $0$, median $3{,}4657$ menit, dan $\mu = 5$ menit ($\gamma_1 = 2$). Latihan: bandingkan posisi ketiga ukuran pada $\mathrm{Gamma}(3,4)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kurtosis tingkat tinggi dan distribusi stabil berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan keputusan pemilihan sebaran pada Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kemiringan hanya dari selisih absolut kecil tanpa membandingkan dengan simpangan baku $\sigma$.</p>
  <p><strong>Catatan:</strong> Selalu sandingkan nilai rata-rata dengan median dan modus sebelum menyebut suatu data simetris.</p>
</details>

<details>
  <summary><h3>E. Latihan memakai tabel sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membiasakan pembaca membaca arah luas pada tabel CDF dan mengubahnya ke peluang ekor kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca tabel kumulatif kiri $F(z) = P(Z \le z)$.</li>
    <li>Mengubah luas ekor kanan menjadi $1 - F(z)$.</li>
    <li>Melakukan pencarian terbalik dari peluang menuju kuantil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantil ke-$p$ memenuhi $x_p = F^{-1}(p)$ sehingga $P(X \le x_p) = p$ untuk $0 \lt p \lt 1$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan terlebih dahulu apakah tabel menyajikan luas kiri dari $-\infty$ ke $z$, luas dari $0$ ke $z$, atau ekor kanan, lalu lakukan transformasi yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari tabel normal baku, $F(1{,}645) \approx 0{,}9500$ sehingga kuantil ke-95 adalah $z_{0{,}95} = 1{,}645$ dan ekor kanan $P(Z \gt 1{,}645) = 0{,}0500$. Latihan: cari nilai $z$ untuk luas tengah $90\%$ di sekitar nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Interpolasi numerik spline tinggi tidak diperlukan; cukup interpolasi linear sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan inti ini dipakai langsung pada Bab 3, Bab 11, dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru membaca tabel luas dari $0$ ke $z$ sebagai luas kumulatif dari $-\infty$ ke $z$.</p>
  <p><strong>Catatan:</strong> Biasakan menggambar sketsa daerah arsiran sebelum membaca satu angka pun dari tabel.</p>
</details>

<details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan peran parameter lokasi, skala, dan bentuk pada model sebaran kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter lokasi menggeser pusat kurva sepanjang sumbu datar.</li>
    <li>Parameter skala meregangkan atau menyempitkan sebaran.</li>
    <li>Parameter bentuk mengubah kemiringan serta ketajaman puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada keluarga lokasi-skala $Y = \mu + \sigma Z$, densitasnya adalah $f_Y(y) = \frac{1}{\sigma} f_Z\!\left(\frac{y - \mu}{\sigma}\right)$ dengan $\sigma \gt 0$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi satuan setiap parameter: parameter lokasi dan skala bersatuan sama dengan data, laju bersatuan kebalikan waktu, sedangkan parameter bentuk tak bersatuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin botol, $\mu = 500$ mL adalah parameter lokasi dan $\sigma = 4$ mL adalah parameter skala. Jika mesin digeser ke $\mu = 501{,}5$ mL dengan $\sigma = 3{,}5$ mL, pusat bergeser naik $1{,}5$ mL namun sebaran menyempit $12{,}5\%$. Latihan: tentukan satuan parameter pada $\mathrm{Gamma}(3,4)$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pemeriksaan makna dan satuan parameter; penaksiran selang kepercayaan dibahas pada buku pendugaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar pemeriksaan parameter di Bab 4.F, Bab 5.E, dan Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai ragam $\sigma^2 = 16$ ke tempat simpangan baku $\sigma = 4$ saat membakukan ke $z$.</p>
  <p><strong>Catatan:</strong> Selalu tuliskan satuan parameter di samping angkanya untuk mencegah kesalahan ragam vs simpangan baku.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Sebaran normal dan baku</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan ciri kurva lonceng Normal $N(\mu, \sigma^2)$, aturan empiris $68$–$95$–$99{,}7$, serta pembakuan menuju Normal baku $Z \sim N(0,1)$.</p>

<details>
  <summary><h3>A. Bentuk lonceng dan parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami rumus densitas Normal serta efek perubahan $\mu$ dan $\sigma$ terhadap bentuk lonceng.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri penuh terhadap garis tegak $x = \mu$.</li>
    <li>Titik belok kurva tepat di $x = \mu - \sigma$ dan $x = \mu + \sigma$.</li>
    <li>Nilai puncak densitas berbanding terbalik dengan $\sigma$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas Normal adalah $f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$ untuk $x \in \mathbb{R}$, $-\infty \lt \mu \lt \infty$, $\sigma \gt 0$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur tinggi puncak pada $x = \mu$ sebagai $f(\mu) = 1/(\sigma\sqrt{2\pi}) \approx 0{,}3989/\sigma$ dan tandai titik belok satu simpangan baku di kiri-kanan rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus berjalan botol $N(500, 4^2)$, tinggi puncak densitas adalah $0{,}3989/4 \approx 0{,}0997$ dan titik belok berada di $496$ mL serta $504$ mL. Jika $\sigma$ turun menjadi $2$ mL, puncak naik dua kali lipat menjadi $0{,}1995$. Latihan: hitung puncak untuk $N(100, 15^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan integral Gauss $\int e^{-z^2/2} dz = \sqrt{2\pi}$ menjadi cakupan cabang Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk Bab 3 (hitung peluang) dan Bab 17 (batas mutu).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua kurva dengan $\sigma$ berbeda memiliki tinggi puncak yang sama.</p>
  <p><strong>Catatan:</strong> Semakin kecil simpangan baku, semakin ramping dan tinggi puncak lonceng Normal.</p>
</details>

<details>
  <summary><h3>B. Contoh data ukur normal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah data ukur skor tes atau dimensi manufaktur cukup wajar didekati Normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi skor psikometri $N(100, 15^2)$.</li>
    <li>Distribusi volume botol $N(500, 4^2)$ pada lini pengisian stabil.</li>
    <li>Kondisi kapan data tidak boleh dipaksakan Normal (mis. waktu antre menceng).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan empiris Normal menyatakan sekitar $68{,}27\%$ data berada di $[\mu - \sigma, \mu + \sigma]$, $95{,}45\%$ di $[\mu - 2\sigma, \mu + 2\sigma]$, dan $99{,}73\%$ di $[\mu - 3\sigma, \mu + 3\sigma]$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas 1, 2, dan 3 simpangan baku di sekitar rata-rata lalu periksa apakah masih masuk akal secara fisik (tidak negatif untuk ukuran panjang/volume).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk skor $N(100, 15^2)$, selang $[85, 115]$ memuat $68{,}27\%$ peserta, $[70, 130]$ memuat $95{,}45\%$, dan nilai di atas $130$ hanya $2{,}28\%$. Pada botol $N(500, 4^2)$, rentang $3\sigma$ adalah $[488, 512]$ mL. Latihan: cek batas $2\sigma$ pada proses bergeser $N(501{,}5, 3{,}5^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan uji hipotesis normalitas formal; fokus pada penilaian kewajaran awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pemeriksaan kesesuaian pada Bab 8 dan transformasi pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Normal pada data yang batas bawah nol berada kurang dari $2\sigma$ dari rata-rata.</p>
  <p><strong>Catatan:</strong> Aturan $68$–$95$–$99{,}7$ adalah cara tercepat menguji kewajaran awal model Normal.</p>
</details>

<details>
  <summary><h3>C. Memeriksa luas daerah normal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat simetri Normal baku untuk mengecek keakuratan hasil perhitungan luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas di kiri nol dan di kanan nol masing-masing tepat $0{,}5000$.</li>
    <li>Identitas simetri $\Phi(-z) = 1 - \Phi(z)$.</li>
    <li>Peluang selang simetris $P(-z \le Z \le z) = 2\Phi(z) - 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kumulatif Normal baku ditulis $\Phi(z) = \int_{-\infty}^{z} \frac{1}{\sqrt{2\pi}} e^{-t^2/2}\,dt$ dengan sifat $\Phi(-z) = 1 - \Phi(z)$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila menemukan $z$ negatif, tukar ke nilai positif memakai $\Phi(-z) = 1 - \Phi(z)$ lalu pastikan jumlah ekor kiri dan kanan tidak melebihi $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $\Phi(2{,}00) = 0{,}9772$, maka $\Phi(-2{,}00) = 1 - 0{,}9772 = 0{,}0228$ dan peluang di antara $-2$ sampai $2$ adalah $2(0{,}97725) - 1 = 0{,}9545$ (dibulatkan dari nilai eksak). Latihan: buktikan $P(-1 \le Z \le 1) = 0{,}6827$ dari $\Phi(1) = 0{,}8413$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan deret ekspansi numerik $\Phi(z)$ tidak wajib dihafal di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam seluruh soal latihan Normal pada Bab 3 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi dari $1$ ketika mencari $P(Z \gt z)$ sehingga memberi peluang di atas $0{,}5$ untuk $z$ positif.</p>
  <p><strong>Catatan:</strong> Untuk $z \gt 0$, peluang ekor kanan $P(Z \gt z)$ wajib selalu kurang dari $0{,}5$.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan bentuk sebaran normal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan ketepatan penggunaan model Normal lewat ringkasan rata-rata, simpangan baku, dan simetri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian rata-rata dan median sebagai indikasi simetri.</li>
    <li>Pengaruh pencilan ekstrem terhadap pembesaran $\sigma$.</li>
    <li>Keputusan praktis memakai Normal atau beralih ke sebaran menceng.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran Normal baku memiliki rata-rata $E[Z] = 0$, ragam $\mathrm{Var}(Z) = 1$, kemiringan $\gamma_1 = 0$, dan kurtosis berlebih $0$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $LSL$ dan $USL$ terhadap $\mu \pm 3\sigma$, periksa apakah ekor data tidak memuat pencilan berat, lalu rumuskan kesimpulan kelayakan dalam satu paragraf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol $N(500, 4^2)$, pusat berada tepat di tengah spesifikasi $[492, 508]$ sehingga sebaran simetris namun terlalu lebar ($2\sigma$ saja sudah menyentuh batas mutu). Latihan: simpulkan kecocokan data masa pakai lampu dengan rata-rata $800$ jam dan simpangan baku $800$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji formal Shapiro-Wilk atau Anderson-Darling dibahas pada buku uji hipotesis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi perbandingan model pada Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu data pasti Normal hanya karena grafik tampak menyerupai bukit.</p>
  <p><strong>Catatan:</strong> Sebaran Normal dicirikan oleh simetri sekaligus ketebalan ekor yang sedang.</p>
</details>

<details>
  <summary><h3>E. Mencatat nilai tabel z</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar nilai acuan tabel $z$ penting untuk perhitungan cepat tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan nilai $z$ untuk tingkat kepercayaan umum ($90\%, 95\%, 99\%$).</li>
    <li>Nilai $\Phi(z)$ untuk $z = 0; 1; 1{,}28; 1{,}645; 1{,}96; 2; 2{,}576; 3$.</li>
    <li>Pembulatan konsisten dua desimal pada $z$ dan empat desimal pada peluang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kritis dua arah $z_{\alpha/2}$ memenuhi $P(|Z| \gt z_{\alpha/2}) = \alpha$ sehingga $\Phi(z_{\alpha/2}) = 1 - \alpha/2$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel referensi ringkas berkolom $z$, $\Phi(z)$, dan $1 - \Phi(z)$ untuk memudahkan pembacaan cepat saat mengerjakan soal latihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga nilai kritis utama: untuk $\alpha = 0{,}10$, $z_{0{,}05} = 1{,}645$; untuk $\alpha = 0{,}05$, $z_{0{,}025} = 1{,}960$; untuk $\alpha = 0{,}01$, $z_{0{,}005} = 2{,}576$. Latihan: lengkapi baris untuk $\alpha = 0{,}02$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup tabel acuan Normal baku; tabel $t$, $\chi^2$, dan $F$ berada di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tabel referensi siap pakai untuk Bab 11 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara nilai kritis satu arah ($1{,}645$ untuk $\alpha=0{,}05$) dan dua arah ($1{,}960$ untuk $\alpha=0{,}05$).</p>
  <p><strong>Catatan:</strong> Selalu tuliskan apakah nilai kritis $z$ yang dicatat berlaku untuk satu ekor atau dua ekor.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Menghitung peluang normal</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih langkah sistematis pembakuan $Z = (X - \mu)/\sigma$ untuk menghitung peluang kiri, kanan, selang, serta membalik peluang menjadi nilai batas $x$.</p>

<details>
  <summary><h3>A. Membakukan nilai ke z</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah pengamatan bersatuan asli $X$ menjadi skor baku tak bersatuan $Z$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti skor $z$ sebagai jarak dari rata-rata dalam satuan simpangan baku.</li>
    <li>Tanda positif untuk nilai di atas rata-rata dan negatif di bawah rata-rata.</li>
    <li>Konsistensi satuan antara $X$, $\mu$, dan $\sigma$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi pembakuan adalah $Z = \frac{X - \mu}{\sigma}$ yang memetakan $X \sim N(\mu, \sigma^2)$ menjadi $Z \sim N(0, 1)$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan nilai $\mu$ dari $x$, lalu bagi dengan $\sigma$ (bukan $\sigma^2$); bulatkan hasil ke dua desimal bila memakai tabel cetak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada proses botol $N(501{,}5, 3{,}5^2)$, batas bawah $492$ mL menghasilkan $z_L = (492 - 501{,}5)/3{,}5 = -2{,}7143$, sedangkan batas atas $508$ mL menghasilkan $z_U = (508 - 501{,}5)/3{,}5 = +1{,}8571$. Latihan: bakukan $x = 496$ mL pada $N(500, 4^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya transformasi linear satu peubah; pembakuan vektor multivariat tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah wajib pada semua perhitungan Bab 13 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan ragam $\sigma^2$ atau membalik pengurangan menjadi $(\mu - x)/\sigma$.</p>
  <p><strong>Catatan:</strong> Skor $z$ tidak mempunyai satuan sehingga dapat dibandingkan antar-proses berbeda.</p>
</details>

<details>
  <summary><h3>B. Contoh hitung peluang normal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tiga jenis peluang utama: ekor kiri, ekor kanan, dan selang di antara dua batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang ekor kiri $P(X \lt a) = \Phi(z_a)$.</li>
    <li>Peluang ekor kanan $P(X \gt b) = 1 - \Phi(z_b)$.</li>
    <li>Peluang selang $P(a \lt X \lt b) = \Phi(z_b) - \Phi(z_a)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X \sim N(\mu, \sigma^2)$ berlaku $P(a \le X \le b) = \Phi\!\left(\frac{b-\mu}{\sigma}\right) - \Phi\!\left(\frac{a-\mu}{\sigma}\right)$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu peristiwa dalam $X$, ubah semua batas ke $z$, cari nilai $\Phi(z)$ dari tabel, lalu hitung selisih atau komplemennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol $N(500, 4^2)$: $P(X \lt 495) = \Phi(-1{,}25) = 0{,}1056$; $P(X \gt 505) = 1 - \Phi(1{,}25) = 0{,}1056$; $P(494 \lt X \lt 506) = \Phi(1{,}5) - \Phi(-1{,}5) = 0{,}9332 - 0{,}0668 = 0{,}8664$. Latihan: hitung $P(492 \lt X \lt 508)$ untuk $N(501{,}5, 3{,}5^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan tabel $\Phi(z)$ atau fungsi `norm.cdf` standar tanpa menurunkan integral.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan kasus di Bab 13 dan perbandingan batas mutu Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $z_b - z_a$ terlebih dahulu sebelum membaca $\Phi(z)$.</p>
  <p><strong>Catatan:</strong> Selalu hitung nilai $\Phi$ masing-masing batas dulu, jangan mengurangkan skor $z$.</p>
</details>

<details>
  <summary><h3>C. Memeriksa luas di bawah z</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kewajaran numerik hasil peluang Normal dengan batas-batas empiris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian tanda $z$ dengan posisi peluang terhadap $0{,}5$.</li>
    <li>Cek total luas $P(X \lt a) + P(a \le X \le b) + P(X \gt b) = 1$.</li>
    <li>Pengecekan batas ekstrem $|z| \gt 3$ yang menghasilkan ekor sangat kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $z \gt 0$ selalu berlaku $0{,}5 \lt \Phi(z) \lt 1$ dan $P(Z \gt z) \lt 0{,}5$, dengan $\Phi(3) = 0{,}9987$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan hasil perhitungan terhadap aturan $68$–$95$–$99{,}7$ sebagai uji silang cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada proses botol bergeser $N(501{,}5, 3{,}5^2)$ diperoleh $P(X \lt 492) = 0{,}0033$, $P(X \gt 508) = 0{,}0316$, dan $P(492 \le X \le 508) = 0{,}9650$. Jumlah ketiganya $0{,}0033 + 0{,}9650 + 0{,}0316 = 0{,}9999$ (selisih pembulatan $0{,}0001$). Latihan: uji silang kasus skor $N(100, 15^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi hasil; analisis galat pembulatan mesin floating-point di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali saat menyusun laporan kasus pengisian botol Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada batas bawah sehingga peluang selang menjadi kecil atau negatif.</p>
  <p><strong>Catatan:</strong> Pemeriksaan jumlah tiga daerah (kiri, tengah, kanan) $= 1$ menangkap hampir semua kesalahan aljabar.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan peluang normal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan angka peluang desimal menjadi keputusan operasional dalam satuan persen atau PPM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi peluang cacat menjadi bagian per sejuta (PPM).</li>
    <li>Interpretasi peluang melewati batas dalam kalimat operasional yang jernih.</li>
    <li>Perbandingan dampak penggeseran $\mu$ vs penyempitan $\sigma$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju cacat dalam bagian per sejuta didefinisikan sebagai $\text{PPM} = 10^6 \times [P(X \lt LSL) + P(X \gt USL)]$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan peluang cacat total dengan $100\%$ untuk persen atau $10^6$ untuk PPM, lalu terjemahkan ke jumlah botol cacat per lot produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol $N(500, 4^2)$, peluang di luar $[492, 508]$ adalah $0{,}0455$ atau $45.500{,}3$ PPM (sekitar $455$ botol per $10.000$ botol). Pada $N(501{,}5, 3{,}5^2)$, turun menjadi $34.966{,}4$ PPM meski cacat atas naik menjadi $3{,}16\%$. Latihan: hitung botol cacat per $50.000$ unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis biaya denda dan klaim garansi hanya disinggung sebatas konteks soal.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan Bab 16 (peluang melewati batas) dan Bab 17 (kapabilitas mutu).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan peluang $0{,}0228$ sebagai $0{,}0228\%$ alih-alih $2{,}28\%$.</p>
  <p><strong>Catatan:</strong> Selalu sebutkan baik nilai desimal maupun padanan persen atau jumlah unit per lot.</p>
</details>

<details>
  <summary><h3>E. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membalik perhitungan dari peluang target menjadi nilai batas asli $x$ yang dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari kuantil $x_p = \mu + z_p \sigma$ dari peluang kiri $p$.</li>
    <li>Menentukan batas spesifikasi agar proporsi cacat maksimal $\alpha$.</li>
    <li>Mencatat proses pembakuan balik secara lengkap beserta satuannya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invers transformasi Normal diberikan oleh $x_p = \mu + z_p \sigma$, dengan $z_p = \Phi^{-1}(p)$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah peluang target menjadi luas kiri $p$, baca $z_p$ terdekat dari tabel $\Phi$, lalu hitung $x_p = \mu + z_p \sigma$ dan beri satuan asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $N(500, 4^2)$, jika pabrik ingin hanya $1\%$ botol di bawah batas isi minimal, maka $z_{0{,}01} = -2{,}3263$ sehingga batas bawah harus $x = 500 + (-2{,}3263)(4) = 490{,}69$ mL. Latihan: cari skor batas $10\%$ peserta tertinggi pada $N(100, 15^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan batas toleransi statistik dengan sampel kecil (cakupan inferensi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi modal utama soal nilai batas di Bab 13.B dan perancangan spesifikasi di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $z_p$ positif untuk persentil di bawah $50\%$ sehingga batas jatuh di atas rata-rata.</p>
  <p><strong>Catatan:</strong> Sebelum menghitung, cek apakah persentil di bawah atau di atas $50\%$ untuk memastikan tanda $z_p$.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Sebaran eksponensial untuk waktu tunggu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sebaran Eksponensial sebagai model waktu tunggu satu kejadian, laju $\lambda$, sifat tanpa ingatan, dan aplikasinya pada antrean serta masa pakai.</p>

<details>
  <summary><h3>A. Laju dan rata-rata waktu tunggu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan parameter laju $\lambda$ dan parameter skala $\beta = 1/\lambda$ beserta satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi penulisan $\mathrm{Exp}(\lambda)$ dengan laju $\lambda \gt 0$.</li>
    <li>Hubungan rata-rata $E[T] = 1/\lambda$ dan simpangan baku $\sigma = 1/\lambda$.</li>
    <li>Median $\ln(2)/\lambda \approx 0{,}6931/\lambda$ yang lebih kecil dari rata-rata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas Eksponensial adalah $f(t) = \lambda e^{-\lambda t}$ untuk $t \ge 0$, dengan CDF $F(t) = 1 - e^{-\lambda t}$ dan fungsi ketahanan $S(t) = e^{-\lambda t}$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan waktu $\lambda$ dan $t$ sama (keduanya per menit atau keduanya per jam), lalu hitung $E[T] = 1/\lambda$ dan $\mathrm{Var}(T) = 1/\lambda^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada loket layanan dengan rata-rata tunggu $5$ menit, lajunya $\lambda = 1/5 = 0{,}2$ kejadian/menit, simpangan bakunya juga $5$ menit, dan mediannya $5 \ln(2) = 3{,}4657$ menit. Latihan: tentukan $\lambda$ per menit bila rata-rata tunggu $2{,}5$ menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada waktu tunggu satu kejadian; proses Poisson penghitung banyak kejadian menjadi bahasan cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus khusus $\alpha = 1$ bagi sebaran Gamma di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka rata-rata $5$ langsung sebagai $\lambda$ sehingga menulis $e^{-5t}$ alih-alih $e^{-0{,}2t}$.</p>
  <p><strong>Catatan:</strong> Pada Eksponensial, nilai rata-rata dan simpangan baku selalu sama persis: $\mu = \sigma = 1/\lambda$.</p>
</details>

<details>
  <summary><h3>B. Contoh waktu tunggu layanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang waktu tunggu kurang dari, lebih dari, atau di antara dua batas menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang tunggu singkat $P(T \le t) = 1 - e^{-\lambda t}$.</li>
    <li>Peluang tunggu lama $P(T \gt t) = e^{-\lambda t}$.</li>
    <li>Peluang tunggu pada selang $P(a \lt T \lt b) = e^{-\lambda a} - e^{-\lambda b}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $T \sim \mathrm{Exp}(\lambda)$ dan $0 \le a \le b$ berlaku $P(a \le T \le b) = e^{-\lambda a} - e^{-\lambda b}$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terlebih dahulu hasil kali tak bersatuan $\lambda t$, evaluasi $e^{-\lambda t}$, lalu ambil komplemen $1 - e^{-\lambda t}$ bila mencari peluang kurang dari $t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada loket $\mathrm{Exp}(0{,}2)$: $P(T \lt 3) = 1 - e^{-0{,}6} = 0{,}4512$, $P(T \gt 10) = e^{-2} = 0{,}1353$, dan $P(3 \lt T \lt 10) = e^{-0{,}6} - e^{-2} = 0{,}4135$. Latihan: hitung $P(T \gt 5)$ dan bandingkan dengan $e^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem antrean banyak pelayan $M/M/c$ (lihat cabang Probabilitas).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang dalam soal latihan Eksponensial pada Bab 14 dan perbandingan masa pakai Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $e^{-\lambda t}$ untuk menghitung peluang kurang dari $t$ alih-alih lebih dari $t$.</p>
  <p><strong>Catatan:</strong> Nilai $e^{-\lambda t}$ adalah peluang bertahan lebih lama dari $t$, bukan kurang dari $t$.</p>
</details>

<details>
  <summary><h3>C. Memeriksa sifat tanpa ingatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dan memaknai sifat tanpa ingatan pada komponen atau waktu tunggu layanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan bersyarat $P(T \gt s + t \mid T \gt s) = P(T \gt t)$.</li>
    <li>Arti praktis: waktu yang sudah berlalu tidak mengubah peluang menunggu tambahan $t$.</li>
    <li>Mengapa sifat ini tidak berlaku untuk mesin yang mengalami keausan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksponensial adalah satu-satunya sebaran kontinu nonnegatif yang memenuhi $P(T \gt s + t \mid T \gt s) = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(T \gt t)$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi waktu yang sudah ditunggu ($s$) dan waktu tambahan yang ditanyakan ($t$), lalu evaluasi cukup $e^{-\lambda t}$ tanpa menyertakan $s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pelanggan sudah menunggu $4$ menit di loket $\mathrm{Exp}(0{,}2)$, peluang ia harus menunggu lebih dari $10$ menit lagi adalah $P(T \gt 14 \mid T \gt 4) = P(T \gt 10) = e^{-2} = 0{,}1353$. Latihan: hitung peluang lampu $\mathrm{Exp}(1/800)$ hidup $500$ jam lagi bila sudah menyala $700$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ketunggalan melalui persamaan fungsi Cauchy tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda tajam antara Eksponensial dan Gamma ($\alpha \gt 1$) pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $s$ dari rata-rata untuk menganggap sisa umur menjadi lebih pendek.</p>
  <p><strong>Catatan:</strong> Sifat tanpa ingatan membuat Eksponensial tepat untuk kegagalan acak, bukan keausan fisik.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan waktu tunggu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah sebaran Eksponensial realistis bagi suatu fenomena antrean atau masa pakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan rasio $s/\bar{x}$ data terhadap nilai teoretis $1$.</li>
    <li>Mengecek kemiringan positif tajam dan ketiadaan puncak di tengah.</li>
    <li>Kapan beralih ke Gamma atau Weibull jika komponen mengalami penuaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Eksponensial, koefisien variasi selalu $CV = \sigma/\mu = 1$ dan kemiringan selalu $\gamma_1 = 2$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata $\bar{x}$ dan simpangan baku $s$ sampel; jika $s/\bar{x}$ mendekati $1$, Eksponensial layak dipertimbangkan; bila jauh di bawah $1$, pertimbangkan Gamma ($\alpha \gt 1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lampu dengan masa pakai $\mathrm{Exp}(1/800)$ memberi $P(T \lt 500) = 0{,}4647$ dan $P(T \gt 1200) = 0{,}2231$, jauh berbeda dari $N(800, 150^2)$ yang hanya memberi $0{,}0228$ dan $0{,}0038$. Latihan: tafsirkan mengapa $s/\bar{x} \approx 0{,}58$ lebih mengarah ke $\mathrm{Gamma}(3, \beta)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kecocokan Kolmogorov-Smirnov dibahas pada mata kuliah statistika nonparametrik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pemilihan sebaran di Bab 10 dan kajian lampu di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap komponen baru pasti jauh lebih tahan lama padahal model yang dipilih Eksponensial.</p>
  <p><strong>Catatan:</strong> Rasio simpangan baku terhadap rata-rata adalah indikator cepat untuk menguji kecocokan Eksponensial.</p>
</details>

<details>
  <summary><h3>E. Latihan memakai tabel sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kuantil waktu tunggu menggunakan logaritma natural sebagai pengganti tabel cetak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kuantil Eksponensial $t_p = -\ln(1 - p)/\lambda$.</li>
    <li>Menghitung waktu paruh (median) dan kuartil $Q_1, Q_3$.</li>
    <li>Mencari ambang batas jaminan agar hanya $5\%$ gagal sebelum $t$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $1 - e^{-\lambda t_p} = p$ diperoleh kuantil ke-$p$: $t_p = -\frac{1}{\lambda}\ln(1 - p)$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $1 - p$, ambil nilai logaritma naturalnya (bernilai negatif), lalu bagi dengan $-\lambda$ agar hasilnya positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada loket $\mathrm{Exp}(0{,}2)$, kuartil bawah $Q_1 = -5\ln(0{,}75) = 1{,}4384$ menit, median $Q_2 = 3{,}4657$ menit, dan kuartil atas $Q_3 = -5\ln(0{,}25) = 6{,}9315$ menit. Latihan: hitung waktu tunggu yang hanya dilampaui $10\%$ pelanggan.</p>
  <h4>Batas Cakupan</h4>
  <p>Cukup menggunakan kalkulator ilmiah atau Python `math.log` tanpa tabel panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat pengerjaan soal cerita di Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif di depan $\ln(1 - p)$ atau memakai $\log_{10}$ alih-alih $\ln$.</p>
  <p><strong>Catatan:</strong> Perhatikan bahwa $Q_3 - Q_2$ jauh lebih lebar dari $Q_2 - Q_1$ akibat ekor kanan panjang.</p>
</details>

<details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kekeliruan antara parameter laju $\lambda$ dan parameter skala $\beta$ antar-referensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan buku yang memakai $f(t)=\lambda e^{-\lambda t}$ vs $f(t)=\frac{1}{\beta}e^{-t/\beta}$.</li>
    <li>Uji cepat dengan mengevaluasi $E[T]$: jika $5$ menit, maka $\lambda = 0{,}2$ dan $\beta = 5$.</li>
    <li>Menjaga konsistensi satuan saat mengonversi jam ke menit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan antar-parameterisasi adalah $\beta = 1/\lambda$, dengan satuan $[\lambda] = \text{waktu}^{-1}$ dan $[\beta] = \text{waktu}$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali membuka buku atau perangkat lunak statistik baru (`scipy.stats.expon` memakai `scale`$= \beta$), cek dulu definisi parameter yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lampu rata-rata $800$ jam memiliki $\beta = 800$ jam dan $\lambda = 0{,}00125/\text{jam}$. Jika diubah ke menit, $\beta = 48.000$ menit dan $\lambda = 1/48.000$ per menit. Latihan: ubah $\lambda = 12$/jam menjadi $\lambda$ per menit dan $\beta$ dalam detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konsistensi parameterisasi; pendugaan MLE $\hat{\lambda} = 1/\bar{t}$ berada di buku inferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan satuan serupa pada Bab 5.E dan Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai laju `0.2` ke parameter `scale` perangkat lunak sehingga rata-rata meleset $25$ kali lipat.</p>
  <p><strong>Catatan:</strong> Biasakan menulis $\beta$ (rata-rata) dan $\lambda$ (laju) berdampingan pada baris pertama solusi.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Sebaran gamma untuk jumlah waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sebaran Gamma sebagai jumlah waktu tunggu $\alpha$ kejadian berurutan, dengan parameter bentuk $\alpha$ dan skala $\beta$.</p>

<details>
  <summary><h3>A. Bentuk dan parameter gamma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali peran parameter bentuk $\alpha$ dan skala $\beta$ dalam keluarga Gamma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Gamma $\Gamma(\alpha)$ sebagai konstanta normalisasi.</li>
    <li>Hubungan khusus $\Gamma(\alpha) = (\alpha - 1)!$ untuk $\alpha$ bilangan bulat positif.</li>
    <li>Keterkaitan $\mathrm{Gamma}(1, \beta) = \mathrm{Exp}(1/\beta)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X \sim \mathrm{Gamma}(\alpha, \beta)$ (parameter skala $\beta \gt 0$, bentuk $\alpha \gt 0$), densitasnya adalah $f(x) = \frac{1}{\Gamma(\alpha)\beta^\alpha} x^{\alpha-1} e^{-x/\beta}$ untuk $x \gt 0$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi jumlah kejadian ($\alpha$) dan rata-rata waktu per kejadian ($\beta$), lalu hitung $E[X] = \alpha\beta$ dan $\mathrm{Var}(X) = \alpha\beta^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{Gamma}(3, 4)$ menit (waktu total $3$ layanan masing-masing rata-rata $4$ menit): $E[X] = 12$ menit, $\mathrm{Var}(X) = 48\text{ menit}^2$, dan $\sigma = \sqrt{48} = 6{,}9282$ menit. Latihan: hitung $E[X]$ dan $\sigma$ untuk $\mathrm{Gamma}(4, 2)$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi integral fungsi Gamma tidak lengkap dibahas sebatas penggunaannya untuk menghitung peluang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Eksponensial di Bab 4 dan pengantar distribusi $\chi^2$ di Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan konvensi laju $r = 1/\beta$ tanpa menyesuaikan rumus $E[X] = \alpha/r$.</p>
  <p><strong>Catatan:</strong> Sebaran Gamma menjadi semakin simetris mendekati Normal seiring membesarnya nilai $\alpha$.</p>
</details>

<details>
  <summary><h3>B. Contoh jumlah waktu beberapa kejadian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang jumlah waktu tunggu beberapa kejadian berurutan yang bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan $k$ peubah Eksponensial bebas berlaju sama menghasilkan $\mathrm{Gamma}(k, 1/\lambda)$.</li>
    <li>Aplikasi pada antrean bertahap, perbaikan server berurutan, dan panggilan masuk.</li>
    <li>Evaluasi peluang memakai hubungan Gamma-Poisson atau fungsi CDF perangkat lunak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $T_1, \dots, T_\alpha \stackrel{\text{iid}}{\sim} \mathrm{Exp}(\lambda)$ maka $S = \sum_{i=1}^\alpha T_i \sim \mathrm{Gamma}(\alpha, \beta = 1/\lambda)$ dengan $P(S \le x) = 1 - \sum_{j=0}^{\alpha-1} \frac{e^{-x/\beta}(x/\beta)^j}{j!}$ untuk $\alpha$ bulat (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rasio tak bersatuan $u = x/\beta$, hitung suku Poisson hingga $j = \alpha - 1$, lalu ambil komplemennya untuk memperoleh $P(S \le x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Gamma}(3, 4)$ menit: untuk $x = 10$ ($u = 2{,}5$), $P(S \gt 10) = e^{-2{,}5}(1 + 2{,}5 + 3{,}125) = 0{,}5438$, sehingga $P(S \le 10) = 0{,}4562$. Untuk $x = 20$ ($u = 5$), $P(S \gt 20) = e^{-5}(1 + 5 + 12{,}5) = 0{,}1247$. Latihan: hitung $P(S \le 12)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kasus parameter bentuk bulat positif (Erlang) untuk hitung manual; $\alpha$ pecahan memakai komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada latihan Gamma Bab 14.B dan perbandingan model Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $\sigma$ secara linear alih-alih menjumlahkan ragam $\alpha\beta^2$ lalu menarik akar.</p>
  <p><strong>Catatan:</strong> Hubungan Gamma-Poisson memungkinkan perhitungan peluang Erlang secara eksak hanya dengan kalkulator.</p>
</details>

<details>
  <summary><h3>C. Memeriksa puncak gamma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan lokasi puncak (modus) dan arah kemiringan kurva Gamma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi $\alpha \le 1$ yang memiliki puncak di $x = 0$.</li>
    <li>Kondisi $\alpha \gt 1$ yang memiliki satu puncak di dalam domain positif.</li>
    <li>Perbandingan modus terhadap rata-rata $\alpha\beta$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\alpha \gt 1$, modus sebaran Gamma berada pada $x_{\text{mod}} = (\alpha - 1)\beta$, dengan kemiringan $\gamma_1 = 2/\sqrt{\alpha}$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah $\alpha \gt 1$; bila ya, kurangi $1$ dari $\alpha$ lalu kalikan dengan $\beta$; bila $\alpha \le 1$, puncak berada tepat di titik batas $x = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Gamma}(3, 4)$ menit: modus berada di $(3 - 1)(4) = 8$ menit, jauh di kiri rata-rata $12$ menit, dengan kemiringan $\gamma_1 = 2/\sqrt{3} = 1{,}1547$. Bandingkan dengan $\alpha = 16$ yang kemiringannya turun menjadi $0{,}5000$. Latihan: cari modus $\mathrm{Gamma}(5, 2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan turunan pertama log-densitas hanya disebut ringkas tanpa pembuktian panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu membedakan visual kurva Gamma terhadap Normal pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira modus Gamma selalu sama dengan rata-ratanya $\alpha\beta$.</p>
  <p><strong>Catatan:</strong> Semakin besar $\alpha$, jarak relatif antara modus dan rata-rata semakin mengecil.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan bentuk gamma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menarik kesimpulan kecocokan sebaran Gamma pada data durasi multi-tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengevaluasi rasio kuadrat $( \bar{x} / s )^2$ sebagai indikasi awal $\alpha$.</li>
    <li>Memastikan bentuk menceng kanan dengan batas bawah nol.</li>
    <li>Menafsirkan perubahan bentuk ketika jumlah tahap $\alpha$ ditambah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $E[X] = \alpha\beta$ dan $\mathrm{Var}(X) = \alpha\beta^2$ diperoleh taksiran momen awal $\hat{\alpha} = \bar{x}^2/s^2$ dan $\hat{\beta} = s^2/\bar{x}$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\bar{x}$ dan $s$ data, dapatkan pasangan momen awal $(\hat{\alpha}, \hat{\beta})$, lalu cek apakah kurva hasil tersebut selaras dengan histogram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika data durasi perbaikan menunjukkan $\bar{x} = 12$ menit dan $s = 6{,}93$ menit, maka $\hat{\alpha} \approx 144/48 = 3$ dan $\hat{\beta} \approx 48/12 = 4$ menit, mengarah kuat ke $\mathrm{Gamma}(3, 4)$. Latihan: hitung taksiran momen awal bila $\bar{x} = 20$ dan $s = 10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode momen hanya dipakai untuk dugaan awal; uji kebaikan suai formal berada di buku inferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju pemilihan model praktis di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Gamma ketika data memiliki nilai nol atau negatif.</p>
  <p><strong>Catatan:</strong> Taksiran momen $(\hat{\alpha}, \hat{\beta})$ adalah cara tercepat membaca petunjuk parameter dari data.</p>
</details>

<details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan dua konvensi parameterisasi Gamma: bentuk-skala vs bentuk-laju.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi bentuk-skala $(\alpha, \beta)$ dengan rata-rata $\alpha\beta$.</li>
    <li>Konvensi bentuk-laju $(\alpha, r)$ dengan $r = 1/\beta$ dan rata-rata $\alpha/r$.</li>
    <li>Pemeriksaan cepat sebelum memasukkan angka ke R atau Python.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $r = 1/\beta$, hubungan ragam adalah $\mathrm{Var}(X) = \alpha\beta^2 = \alpha/r^2$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan definisi parameter pada kepala solusi (mis. skala $\beta = 4$ menit atau laju $r = 0{,}25$/menit) dan cek hasil kali atau pembagiannya terhadap rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus $\mathrm{Gamma}(3, \text{skala}=4\text{ menit})$ setara dengan $\mathrm{Gamma}(3, \text{laju}=0{,}25/\text{menit})$. Keduanya memberi $E[X] = 12$ menit dan $\mathrm{Var}(X) = 48$. Latihan: ubah $\mathrm{Gamma}(4, \text{laju}=0{,}5/\text{jam})$ ke bentuk skala.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konsistensi parameterisasi antar-pustaka statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.F dan daftar jebakan umum di Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur laju $0{,}25$ ke posisi skala sehingga rata-rata dihitung $0{,}75$ menit alih-alih $12$ menit.</p>
  <p><strong>Catatan:</strong> Selalu uji kewajaran hasil dengan membandingkan $E[X]$ terhadap konteks cerita.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Sebaran beta untuk proporsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan sebaran Beta pada selang tertutup $[0,1]$ sebagai model proporsi, probabilitas, dan tingkat keberhasilan yang terbatas.</p>

<details>
  <summary><h3>A. Bentuk beta pada selang nol satu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali definisi densitas Beta serta fungsi Beta sebagai konstanta normalisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain alami terbatas pada selang $[0,1]$.</li>
    <li>Fungsi Beta $B(\alpha, \beta) = \Gamma(\alpha)\Gamma(\beta)/\Gamma(\alpha+\beta)$.</li>
    <li>Kasus khusus $\mathrm{Beta}(1, 1) = \mathrm{Uniform}(0, 1)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas Beta untuk $\alpha \gt 0, \beta \gt 0$ adalah $f(x) = \frac{1}{B(\alpha,\beta)} x^{\alpha-1} (1-x)^{\beta-1}$ pada $0 \lt x \lt 1$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata $E[X] = \frac{\alpha}{\alpha + \beta}$ dan ragam $\mathrm{Var}(X) = \frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$, lalu cek bahwa nilainya selalu di dalam $[0,1]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{Beta}(2, 5)$ diperoleh $B(2,5) = \frac{1!\,4!}{6!} = \frac{1}{30}$, rata-rata $E[X] = 2/7 = 0{,}2857$, ragam $10/392 = 0{,}0255$, dan simpangan baku $\sigma = 0{,}1597$. Latihan: hitung $E[X]$ dan $\sigma$ untuk $\mathrm{Beta}(5, 2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebaran Beta baku di $[0,1]$; Beta tergeneralisasi pada $[a,b]$ hanya disinggung sepintas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pembanding Seragam di Bab 7 ketika $\alpha = \beta = 1$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Beta untuk data yang dapat melebihi angka $1$ tanpa menskalakannya terlebih dahulu.</p>
  <p><strong>Catatan:</strong> Semakin besar jumlah $\alpha + \beta$, semakin sempit dan pasti sebaran proporsi di sekitar rata-ratanya.</p>
</details>

<details>
  <summary><h3>B. Contoh proporsi terbatas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang proporsi pada selang tertentu memakai densitas Beta berparameter bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh proporsi waktu mesin menganggur atau tingkat cacat lot.</li>
    <li>Evaluasi integral polinomial sederhana untuk $\alpha, \beta$ bulat kecil.</li>
    <li>Makna praktis batas atas dan batas bawah proporsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\mathrm{Beta}(2, 5)$, densitasnya adalah polinomial $f(x) = 30 x (1-x)^4$ sehingga $P(a \le X \le b) = \int_a^b 30 x (1-x)^4\,dx$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan konstanta $1/B(\alpha,\beta)$ menjadi bilangan bulat bila memungkinkan, lalu integralkan pada selang proporsi yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Beta}(2, 5)$: $P(X \lt 0{,}3) = 0{,}5798$, $P(X \gt 0{,}5) = 0{,}1094$, dan peluang proporsi di antara $20\%$ hingga $50\%$ adalah $P(0{,}2 \le X \le 0{,}5) = 0{,}5460$. Latihan: hitung $P(X \gt 0{,}7)$ pada $\mathrm{Beta}(5, 2)$ menggunakan simetri.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada parameter bulat kecil dan hasil komputasi; fungsi Beta tak lengkap dibahas konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan model data terbatas pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pendekatan Normal pada proporsi ekstrem dekat $0$ atau $1$ yang melampaui batas $[0,1]$.</p>
  <p><strong>Catatan:</strong> Sifat simetri $\mathrm{Beta}(\beta, \alpha) = 1 - \mathrm{Beta}(\alpha, \beta)$ sangat menghemat waktu hitung.</p>
</details>

<details>
  <summary><h3>C. Memeriksa kelenturan bentuk beta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan ragam bentuk kurva Beta mulai dari bentuk-U, datar, menceng, hingga simetris lonceng.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\alpha \lt 1$ dan $\beta \lt 1$ menghasilkan bentuk-U (puncak di tepi).</li>
    <li>$\alpha = \beta \gt 1$ menghasilkan bentuk simetris menyerupai lonceng.</li>
    <li>$\alpha \lt \beta$ menceng kanan sedangkan $\alpha \gt \beta$ menceng kiri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\alpha \gt 1$ dan $\beta \gt 1$, modus unik Beta terletak di $x_{\text{mod}} = \frac{\alpha - 1}{\alpha + \beta - 2}$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dulu apakah kedua parameter lebih besar dari $1$ sebelum memakai rumus modus; bila tidak, puncak terletak di $x=0$ atau $x=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Beta}(2, 5)$, modus berada di $(2-1)/(2+5-2) = 0{,}2000$ (menceng kanan karena $\alpha \lt \beta$). Pada $\mathrm{Beta}(5, 2)$, modus berada di $4/5 = 0{,}8000$ (menceng kiri). Latihan: tentukan bentuk visual $\mathrm{Beta}(0{,}5, 0{,}5)$ dan $\mathrm{Beta}(4, 4)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis kualitatif dan lokasi modus; derivasi kurvatur tingkat dua di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya pilihan model fleksibel saat pemeriksaan plot data di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus modus $(\alpha-1)/(\alpha+\beta-2)$ untuk $\alpha = 1, \beta = 1$ (pembagian nol).</p>
  <p><strong>Catatan:</strong> Beta adalah satu-satunya sebaran dasar yang dapat membentuk kurva-U, datar, menceng kanan, maupun kiri.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan bentuk beta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan apakah data proporsi lebih cocok memakai Beta simetris atau menceng.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan posisi rata-rata $\bar{x}$ terhadap titik tengah $0{,}5$.</li>
    <li>Menilai konsentrasi sebaran dari nilai $\alpha + \beta$.</li>
    <li>Menyusun interpretasi praktis rentang proporsi cacat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $\alpha/(\alpha+\beta)$ menentukan letak pusat di $[0,1]$, sedangkan $n_0 = \alpha + \beta$ berfungsi sebagai ukuran konsentrasi data (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika proporsi rata-rata di bawah $0{,}5$ dan menumpuk dekat nol, pilih $\alpha \lt \beta$; catat peluang melewati ambang risiko proporsi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Beta}(2, 5)$, pusat berada di $0{,}2857$ dengan $P(X \gt 0{,}5) = 0{,}1094$ sehingga proporsi cacat di atas separuh relatif jarang. Latihan: tafsirkan perubahan jika data berubah menjadi $\mathrm{Beta}(20, 50)$ (pusat tetap $0{,}2857$ namun $\sigma$ jauh lebih kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi Bayesian <em>prior-posterior</em> hanya disebut sebagai konteks lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 ke keputusan kualitas di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dua sebaran Beta berbeda hanya karena keduanya memiliki rata-rata yang sama.</p>
  <p><strong>Catatan:</strong> Rata-rata hanya ditentukan oleh rasio $\alpha:\beta$, tetapi simpangan baku ditentukan oleh besarnya $\alpha + \beta$.</p>
</details>

<details>
  <summary><h3>E. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pasangan parameter Beta penting beserta rata-rata, ragam, dan modusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom $\alpha$, $\beta$, $E[X]$, $\sigma$, modus, dan bentuk visual.</li>
    <li>Perbandingan langsung $\mathrm{Beta}(1,1)$, $\mathrm{Beta}(2,5)$, $\mathrm{Beta}(5,2)$, dan $\mathrm{Beta}(4,4)$.</li>
    <li>Catatan konversi ke fungsi `scipy.stats.beta.cdf(x, a, b)`.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eksak untuk $\mathrm{Beta}(4, 4)$ adalah $E[X] = 0{,}5000$, modus $0{,}5000$, dan $\sigma = \sqrt{16/(64 \cdot 9)} = 0{,}1667$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel ringkas dengan 4 desimal konsisten dan sertakan satu baris catatan cara menghitung peluang selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari tabel acuan: $\mathrm{Beta}(1,1)$ memiliki $\sigma = 0{,}2887$; $\mathrm{Beta}(2,5)$ memiliki $\sigma = 0{,}1597$; $\mathrm{Beta}(4,4)$ memiliki $\sigma = 0{,}1667$. Latihan: tambahkan baris untuk $\mathrm{Beta}(3, 3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel penuh dua parameter terlalu besar untuk cetak; fokus pada kasus acuan dan prosedur komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pengisian tabel besar pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $\alpha/(\alpha+\beta)$ terlalu kasar sebelum menghitung ragam.</p>
  <p><strong>Catatan:</strong> Simpan paling sedikit empat desimal saat mencatat peluang Beta untuk mencegah galat akumulasi.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Sebaran seragam sebagai pembanding</h2></summary>

<p><strong>Catatan:</strong> Bab ini menempatkan sebaran Seragam kontinu $U(a, b)$ sebagai pembanding dasar tanpa preferensi nilai di dalam selang terbatas.</p>

<details>
  <summary><h3>A. Bentuk datar seragam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami definisi densitas datar konstan $f(x) = 1/(b-a)$ pada selang $[a, b]$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketinggian kurva konstan di sepanjang selang $[a, b]$ dan nol di luarnya.</li>
    <li>Simetri penuh dengan rata-rata dan median tepat di titik tengah $(a+b)/2$.</li>
    <li>Makna ketidaktahuan awal atau peluang sama di setiap subselang berpanjang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X \sim U(a, b)$ berlaku $f(x) = \frac{1}{b-a}$ pada $a \le x \le b$, $E[X] = \frac{a+b}{2}$, dan $\mathrm{Var}(X) = \frac{(b-a)^2}{12}$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panjang selang $L = b - a$, tentukan tinggi persegi panjang $1/L$, lalu hitung simpangan baku $\sigma = L/\sqrt{12}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada waktu tunggu bus $U(10, 22)$ menit: $L = 12$, $f(x) = 1/12 = 0{,}0833$, rata-rata $16$ menit, dan $\sigma = 12/\sqrt{12} = 3{,}4641$ menit. Latihan: hitung $E[X]$ dan $\sigma$ untuk pembanding botol $U(494, 506)$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu dimensi; sebaran seragam pada bidang datar dibahas pada cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur bentuk datar sebelum uji kesesuaian Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi ragam dengan $4$ atau $6$ alih-alih $12$ pada rumus $(b-a)^2/12$.</p>
  <p><strong>Catatan:</strong> Pada Seragam, peluang suatu subselang semata-mata bergantung pada panjangnya, bukan posisinya.</p>
</details>

<details>
  <summary><h3>B. Contoh pembanding seragam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan $U(a, b)$ sebagai pembanding batas untuk menilai keunggulan model lonceng Normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan $N(500, 4^2)$ terhadap $U(494, 506)$ pada toleransi botol.</li>
    <li>Perbedaan peluang di sekitar pusat vs di tepi selang.</li>
    <li>Ilustrasi mengapa dua model berpusat sama memberi keputusan risiko berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $U(a, b)$, fungsi kumulatif linearnya adalah $F(x) = \frac{x-a}{b-a}$ untuk $a \le x \le b$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi peluang pada selang tengah yang sama untuk kedua model, lalu bandingkan persentase luasan yang terkonsentrasi dekat target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada selang $[494, 506]$ mL, $U(494, 506)$ menempatkan $100\%$ data di dalam rentang dan $0\%$ di luar $[492, 508]$, sedangkan $N(500, 4^2)$ menempatkan $86{,}64\%$ di $[494, 506]$ dan $4{,}55\%$ di luar $[492, 508]$. Latihan: bandingkan $P(498 \le X \le 502)$ kedua model.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim mesin nyata bersebaran seragam; hanya dipakai sebagai pembanding konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 10.A (contoh dua lengkung) dan Bab 16.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua sebaran identik karena sama-sama simetris dan berpusat di $500$ mL.</p>
  <p><strong>Catatan:</strong> Sebaran Normal lebih padat di sekitar pusat tetapi memiliki ekor tak terbatas di luar $[a, b]$.</p>
</details>

<details>
  <summary><h3>C. Memeriksa luas persegi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi luas daerah Seragam secara geometris menggunakan rumus luas persegi panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas total $(b - a) \times \frac{1}{b-a} = 1$.</li>
    <li>Peluang selang $[c, d] \subseteq [a, b]$ sama dengan $(d - c)/(b - a)$.</li>
    <li>Pemotongan batas jika $[c, d]$ sebagian keluar dari $[a, b]$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang selang $[c, d]$, berlaku $P(c \le X \le d) = \frac{\max(0, \min(d,b) - \max(c,a))}{b - a}$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Potong dulu batas bawah pada $a$ dan batas atas pada $b$ sebelum menghitung panjang irisan selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U(10, 22)$, peluang $P(15 \le X \le 25)$ dihitung dengan memotong batas atas menjadi $22$: $(22 - 15)/(22 - 10) = 7/12 = 0{,}5833$, bukan $(25-15)/12$. Latihan: hitung $P(5 \le X \le 14)$ pada $U(10, 22)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri sederhana; integral ganda di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep luas daerah di Bab 1.C sebelum masuk ke evaluasi data Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memotong batas $[c, d]$ sehingga menghasilkan peluang lebih dari $1$.</p>
  <p><strong>Catatan:</strong> Peluang tidak mungkin melebihi $1$; potong selalu irisan selang dengan domain $[a, b]$.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan batas seragam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan apakah batas bawah dan atas data menunjukkan perilaku datar atau memuncak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa kepadatan data di ujung selang terhadap bagian tengah.</li>
    <li>Menilai rasio $L/(2\sqrt{3})$ terhadap simpangan baku sampel $s$.</li>
    <li>Menentukan kapan Seragam cukup memadai sebagai aproksimasi awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $U(a, b)$, nilai minimum dan maksimum sampel mendekati batas $a$ dan $b$ seiring membesarnya $n$, dan $s \approx (b - a)/\sqrt{12}$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan simpangan baku sampel $s$ dengan $(b-a)/\sqrt{12}$; bila jauh lebih kecil, data lebih memuncak di tengah daripada datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembanding botol $U(494, 506)$, $\sigma = 3{,}4641$ mL, cukup dekat dengan $\sigma = 4$ mL pada Normal tetapi ekor keduanya sangat berbeda. Latihan: tafsirkan data yang memiliki $\min = 10, \max = 22$, dan $s = 1{,}8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pendugaan tak bias minimum-varians $a$ dan $b$ (cakupan inferensi lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke pemeriksaan kesesuaian pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan data Seragam hanya dari nilai rata-rata yang tepat di tengah $(\min + \max)/2$.</p>
  <p><strong>Catatan:</strong> Simetri saja tidak membedakan Seragam dari Normal; bandingkan kepadatan di tepi dan nilai $s$.</p>
</details>

<details>
  <summary><h3>E. Latihan memakai tabel sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kuantil dan selang tengah sebaran Seragam secara langsung tanpa tabel cetak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kuantil linear $x_p = a + p(b - a)$.</li>
    <li>Menghitung kuartil $Q_1, Q_2, Q_3$ dan rentang antarkuartil $IQR = (b-a)/2$.</li>
    <li>Latihan singkat membandingkan $IQR$ Seragam terhadap Normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invers CDF Seragam adalah $x_p = a + p(b - a)$ untuk $0 \le p \le 1$, sehingga $IQR = Q_3 - Q_1 = 0{,}5(b - a)$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan proporsi $p$ dengan lebar selang $(b-a)$, lalu tambahkan batas bawah $a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(10, 22)$: $Q_1 = 13$, $Q_2 = 16$, $Q_3 = 19$, dan $IQR = 6$ menit. Rasio $IQR/\sigma = 6/3{,}4641 = 1{,}7321$, lebih besar daripada Normal ($1{,}3490$). Latihan: cari persentil ke-90 dari $U(494, 506)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan generator bilangan acak $U(0,1)$ untuk simulasi dibahas sekilas sebagai konteks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan invers CDF yang sudah dilatih di Bab 3.E dan Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $p$ dengan $b$ langsung alih-alih $(b - a)$.</p>
  <p><strong>Catatan:</strong> Rasio $IQR/\sigma$ adalah sidik jari sederhana untuk membedakan datar ($1{,}73$) dari lonceng ($1{,}35$).</p>
</details>

<details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi syarat urutan batas $a \lt b$ dan konsistensi satuan pada Seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ketat $a \lt b$ agar lebar selang positif.</li>
    <li>Perbedaan parameterisasi $(a, b)$ vs (`loc` $= a$, `scale` $= b - a$).</li>
    <li>Pemeriksaan kesatuan antara $a, b$, dan nilai pengamatan $x$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pustaka komputasi seperti SciPy, sebaran $U(a, b)$ dinyatakan lewat `loc`$= a$ dan `scale`$= b - a \gt 0$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan batas atas dikurangi batas bawah sebelum dimasukkan sebagai `scale` pada perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U(10, 22)$, `loc` $= 10$ dan `scale` $= 12$ (bukan `22`). Jika satuan diubah dari menit ke detik, `loc` $= 600$ dan `scale` $= 720$. Latihan: tentukan `loc` dan `scale` untuk $U(494, 506)$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konsistensi parameterisasi batas selang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketelitian parameterisasi sebelum Bab 12 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan batas atas $b = 22$ sebagai `scale` sehingga menghasilkan $U(10, 32)$.</p>
  <p><strong>Catatan:</strong> Hitung ulang $a + \text{scale} = b$ setiap kali memasukkan parameter Seragam ke komputer.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Memeriksa kesesuaian sebaran pada data</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan langkah visual dan numerik sederhana untuk memeriksa apakah sebuah model sebaran kontinu cocok dengan data nyata.</p>

<details>
  <summary><h3>A. Langkah memeriksa kesesuaian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun alur kerja empat langkah memeriksa kecocokan antara data sampel dan model teoretis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meninjau domain fisik dan histogram atau plot titik data.</li>
    <li>Membandingkan ringkasan numerik ($\bar{x}$, median, $s$, kemiringan).</li>
    <li>Mengevaluasi plot kuantil-kuantil (Q-Q plot) dan pola simpangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi plot normal (Q-Q) untuk data terurut $x_{(1)} \le \dots \le x_{(n)}$ menggunakan peluang plot $p_i = \frac{i - 0{,}5}{n}$ dan kuantil teoretis $z_i = \Phi^{-1}(p_i)$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data dari terkecil ke terbesar, hitung $p_i$, cari $z_i$, lalu plot pasangan $(z_i, x_{(i)})$ untuk melihat kelurusan titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel kecil $n = 7$ data latensi $[2, 4, 6, 9, 15, 28, 52]$ ms, $p_1 = 0{,}5/7 = 0{,}0714$ ($z_1 = -1{,}465$) dan $p_7 = 6{,}5/7 = 0{,}9286$ ($z_7 = +1{,}465$). Kurva melengkung naik tajam menandakan menceng kanan. Latihan: hitung $p_4$ dan $z_4$ untuk median data.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnostik visual dan numerik dasar; uji goodness-of-fit formal berada di buku uji hipotesis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib sebelum memilih transformasi pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima model hanya berdasarkan kesamaan rata-rata tanpa melihat ekor Q-Q plot.</p>
  <p><strong>Catatan:</strong> Pola titik yang melurus di tengah tetapi melengkung di kedua ujung menandakan ekor terlalu berat atau ringan.</p>
</details>

<details>
  <summary><h3>B. Contoh plot kesesuaian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca pola khas pada Q-Q plot Normal untuk data simetris, menceng kanan, dan ekor berat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola garis lurus menandakan kecocokan baik dengan model Normal.</li>
    <li>Pola cekung ke atas (melengkung tajam di kanan) menandakan menceng kanan.</li>
    <li>Pola huruf-S menandakan ekor lebih tebal atau tipis dari Normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Q-Q plot Normal ideal, titik mengikuti garis linear $x_{(i)} \approx \mu + \sigma z_i$ dengan kemiringan garis mendekati simpangan baku $\sigma$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis panduan melalui kuartil pertama dan ketiga ($Q_1, Q_3$), lalu periksa apakah titik ekstrem di kedua ujung menyimpang jauh dari garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data latensi mentah $[2, 4, 6, 9, 15, 28, 52]$, kemiringan sampel mencapai $\gamma_1 = 1{,}5908$ sehingga titik atas ($52$ ms) terangkat jauh di atas garis lurus. Setelah di-$\ln$, $\gamma_1$ turun drastis menjadi $0{,}1229$. Latihan: jelaskan ciri visual Q-Q plot untuk data seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pita kepercayaan simulasi (<em>envelope</em>) tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke transformasi log dan akar pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpretasi sumbu mendatar $z_i$ sebagai nomor urut data asli.</p>
  <p><strong>Catatan:</strong> Kemiringan garis lurus pada Q-Q plot Normal adalah taksiran visual langsung untuk simpangan baku $\sigma$.</p>
</details>

<details>
  <summary><h3>C. Memeriksa simpangan kesesuaian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur besar penyimpangan antara proporsi empiris histogram dan peluang model teoretis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih mutlak $|f_{\text{emp}} - f_{\text{model}}|$ pada tiap kelas selang.</li>
    <li>Fokus pengamatan pada kelas ekor yang paling memengaruhi risiko.</li>
    <li>Identifikasi apakah selisih bersifat acak atau sistematis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat maksimum antara CDF empiris $\hat{F}_n(x)$ dan CDF model $F(x)$ diringkas oleh statistik jarak $D_n = \sup_x |\hat{F}_n(x) - F(x)|$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi rentang data menjadi $4$–$6$ selang, hitung proporsi empiris dan teoretis pada tiap selang, lalu cari selisih kumulatif terbesarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada suatu lini pengisian botol $100$ sampel mencatat $5$ botol di bawah $492$ mL ($5{,}0\%$) sedangkan model $N(500, 4^2)$ memprediksi $2{,}28\%$, selisih ekor kiri sebesar $2{,}72$ poin persen perlu diselidiki sebagai potensi pergeseran rata-rata. Latihan: hitung selisih kumulatif pada batas $508$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai kritis tabel uji Kolmogorov-Smirnov formal dibahas pada mata kuliah lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pemeriksaan kewajaran pada Bab 16.B dan evaluasi botol Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kecocokan buruk hanya dari satu selang kecil ketika ukuran sampel sangat sedikit ($n \lt 15$).</p>
  <p><strong>Catatan:</strong> Pada sampel kecil, fluktuasi acak besar sehingga pola sistematis lebih penting daripada satu selang tunggal.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan kesesuaian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan keputusan praktis: pakai model, transformasi data, atau ganti keluarga sebaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan <em>memakai</em> ketika plot lurus dan domain selaras.</li>
    <li>Keputusan <em>mentransformasi</em> ketika data positif menceng kanan.</li>
    <li>Keputusan <em>mengganti model</em> ketika terdapat batas keras $[0,1]$ atau keausan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran kelayakan awal menggabungkan $|\gamma_1| \lt 0{,}5$ untuk simetri wajar Normal dan tidak adanya pelanggaran batas domain (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan putusan dalam satu kalimat jelas yang menyebutkan model terpilih, alasan visual, dan keterbatasan sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data latensi ($n=7$, $\gamma_1 = 1{,}5908$), kesimpulannya adalah <em>tolak Normal pada skala asli</em> dan uji transformasi logaritma ($\gamma_1 = 0{,}1229$). Latihan: tuliskan putusan untuk data botol dengan $n=100$ yang simetris tetapi memiliki $5\%$ cacat bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan bersifat eksploratif, bukan pengganti uji hipotesis inferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keluaran langsung sebelum masuk ke Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu model Normal untuk semua data hanya karena paling akrab.</p>
  <p><strong>Catatan:</strong> Keputusan yang baik selalu mencatat alasan mengapa model pesaing ditolak.</p>
</details>

<details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan antara ketidakcocokan bentuk sebaran dan sekadar pergeseran nilai parameter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data mungkin tetap Normal tetapi dengan $\mu$ bergeser atau $\sigma$ membesar.</li>
    <li>Memeriksa apakah pembaruan parameter sudah menghilangkan penyimpangan.</li>
    <li>Kapan ketidakcocokan tetap bertahan walau parameter sudah diperbarui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik ringkas $\bar{x} = \frac{1}{n}\sum x_i$ dan $s = \sqrt{\frac{1}{n-1}\sum (x_i - \bar{x})^2}$ dipakai untuk menyegarkan dugaan parameter $(\mu, \sigma)$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang peluang model memakai $(\bar{x}, s)$ terbaru sebelum menyimpulkan bahwa keluarga Normal tidak cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pergeseran botol dari $N(500, 4^2)$ ke $N(501{,}5, 3{,}5^2)$ bukan berarti bentuk Normal gagal, melainkan pusat mesin naik $1{,}5$ mL sehingga cacat atas melonjak dari $2{,}28\%$ ke $3{,}16\%$. Latihan: cek apakah rata-rata baru menjelaskan keluhan pelanggan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup diagram kendali $\bar{X}$-$R$ berurutan waktu (lihat buku SPC).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan kajian kasus botol di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan keluarga sebaran padahal masalah sebenarnya adalah salah kalibrasi pusat mesin.</p>
  <p><strong>Catatan:</strong> Selalu pisahkan evaluasi <em>bentuk sebaran</em> dari evaluasi <em>posisi parameter</em>.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Transformasi menuju bentuk normal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara meluruskan data positif yang menceng ke kanan menggunakan transformasi akar kuadrat $\sqrt{x}$ dan logaritma natural $\ln(x)$.</p>

<details>
  <summary><h3>A. Transformasi akar dan logaritma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja transformasi monoton cekung dalam menekan ekor kanan data positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi akar kuadrat $y = \sqrt{x}$ untuk kemiringan sedang.</li>
    <li>Transformasi logaritma natural $y = \ln(x)$ untuk kemiringan kuat dan data rasio.</li>
    <li>Syarat domain ketat: $x \ge 0$ untuk akar dan $x \gt 0$ untuk logaritma.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga transformasi pangkat Box-Cox didefinisikan sebagai $y = (x^\lambda - 1)/\lambda$ untuk $\lambda \ne 0$ dan $y = \ln(x)$ untuk $\lambda = 0$, dengan $\lambda = 0{,}5$ setara akar kuadrat (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh data positif sebelum menerapkan $\ln(x)$; jika ada nilai nol, periksa apakah perlu pergeseran kecil atau model Gamma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data latensi $[2, 4, 6, 9, 15, 28, 52]$ ms, transformasi $\sqrt{x}$ menghasilkan $[1{,}41, 2{,}00, 2{,}45, 3{,}00, 3{,}87, 5{,}29, 7{,}21]$ dan $\ln(x)$ menghasilkan $[0{,}69, 1{,}39, 1{,}79, 2{,}20, 2{,}71, 3{,}33, 3{,}95]$. Latihan: hitung $\ln(x)$ untuk data $[1, 3, 9, 27]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penaksiran otomatis $\hat{\lambda}$ Box-Cox dengan profil kemungkinan tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Lanjutan langsung dari diagnostik menceng kanan di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan $\ln(x)$ pada data yang mengandung angka nol atau negatif sehingga muncul galat tak terdefinisi.</p>
  <p><strong>Catatan:</strong> Transformasi logaritma paling kuat menekan ekor kanan karena rasio besar diubah menjadi selisih aditif.</p>
</details>

<details>
  <summary><h3>B. Contoh data dimiringkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sebaran asli terhadap hasil transformasi akar dan logaritma pada satu kasus nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data waktu respons server yang menceng kanan tajam.</li>
    <li>Perbandingan rentang, rata-rata, dan simpangan baku pada ketiga skala.</li>
    <li>Perubahan rasio jarak kuartil atas terhadap kuartil bawah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $Y = \ln(X) \sim N(\mu_Y, \sigma_Y^2)$, maka $X$ bersebaran lognormal dengan median $e^{\mu_Y}$ dan rata-rata $e^{\mu_Y + \sigma_Y^2/2}$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai transformasi untuk setiap titik, hitung ulang $\bar{y}$ dan $s_y$, lalu periksa apakah jarak dari median ke nilai maksimum menjadi sebanding dengan jarak ke nilai minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data latensi mentah, jarak dari median ($9$) ke nilai maksimum ($52$) adalah $43$, jauh melampaui jarak ke minimum ($7$). Pada skala $\ln$, median $2{,}20$ berjarak $1{,}75$ ke maksimum ($3{,}95$) dan $1{,}50$ ke minimum ($0{,}69$). Latihan: bandingkan jarak serupa untuk skala $\sqrt{x}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu variabel positif; transformasi logit untuk proporsi disinggung ringkas sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali saat menafsirkan peluang batas waktu di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $e^{\bar{y}}$ adalah rata-rata data asli, padahal nilainya adalah taksiran <em>median</em> data asli.</p>
  <p><strong>Catatan:</strong> Transformasi balik eksponensial dari rata-rata skala log memetakan ke median skala asli.</p>
</details>

<details>
  <summary><h3>C. Memeriksa kemiringan setelah transformasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur secara kuantitatif penurunan koefisien kemiringan setelah transformasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien kemiringan sampel $g_1$ pada data asli, $\sqrt{x}$, dan $\ln(x)$.</li>
    <li>Waspada terhadap transformasi berlebihan yang justru membuat menceng kiri ($g_1 \lt 0$).</li>
    <li>Memilih transformasi dengan $|g_1|$ paling dekat ke nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan sampel terbebas bias adalah $g_1 = \frac{n}{(n-1)(n-2)} \sum_{i=1}^n \left(\frac{x_i - \bar{x}}{s}\right)^3$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $g_1$ sebelum dan sesudah transformasi; hentikan penurunan pangkat begitu $|g_1|$ sudah berada di dekat $0$ (mis. $|g_1| \lt 0{,}3$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data latensi $[2, 4, 6, 9, 15, 28, 52]$ diperoleh $g_1(\text{asli}) = 1{,}5908$, $g_1(\sqrt{x}) = 0{,}9672$, dan $g_1(\ln x) = 0{,}1229$. Transformasi $\ln(x)$ menurunkan kemiringan lebih dari $92\%$. Latihan: jelaskan mengapa transformasi $-1/x$ berisiko terlalu kuat pada data ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran kemiringan berbasis sampel kecil memiliki ragam besar; selalu sandingkan dengan plot visual.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kriteria kuantitatif pada Bab 8.D dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menerapkan log ganda $\ln(\ln(x))$ tanpa memeriksa apakah data sudah berubah menjadi menceng kiri.</p>
  <p><strong>Catatan:</strong> Pilih transformasi paling sederhana yang sudah cukup meluruskan data.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan transformasi terpilih</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan hasil transformasi kembali ke satuan asli agar mudah dipahami pengambil keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung batas dan peluang pada skala transformasi $Y$.</li>
    <li>Mengembalikan batas kuantil ke skala asli $X = g^{-1}(Y)$.</li>
    <li>Menyertakan catatan bahwa peluang tetap invarian di bawah transformasi monoton naik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi naik tegas $g$, berlaku $P(X \le x) = P(g(X) \le g(x))$ sehingga peluang batas dapat dihitung di skala $Y$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $y_0 = g(x_0)$, evaluasi peluang Normal di skala $Y$, lalu kembalikan kuantil hasil dengan fungsi invers $x_p = e^{y_p}$ atau $x_p = y_p^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $Y = \ln(X)$ didekati $N(2{,}29, 1{,}14^2)$ ($\bar{y}_{\ln} = 2{,}2943$), peluang latensi melebihi $30$ ms ($y_0 = \ln 30 = 3{,}4012$) adalah $P(Z \gt (3{,}4012 - 2{,}2943)/1{,}14) = P(Z \gt 0{,}9710) = 0{,}1658$. Latihan: hitung kuantil ke-95 dalam ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi bias transformasi balik rata-rata tingkat lanjut tidak diwajibkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi interpretasi peluang di Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil akhir hanya dalam satuan $\ln(\text{ms})$ tanpa menerjemahkannya kembali ke milidetik.</p>
  <p><strong>Catatan:</strong> Pembaca laporan teknis hampir selalu membutuhkan batas keputusan dalam satuan asli.</p>
</details>

<details>
  <summary><h3>E. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat pasangan nilai sebelum dan sesudah transformasi secara rapi dalam satu tabel kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom nilai asli $x$, nilai $\sqrt{x}$, nilai $\ln(x)$, dan catatan kuantil.</li>
    <li>Ringkasan baris bawah untuk $\bar{x}, s$, dan $g_1$ tiap skala.</li>
    <li>Pencatatan rumus invers yang digunakan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar nilai kunci $\ln(x)$: $\ln(1)=0$, $\ln(2)=0{,}6931$, $\ln(10)=2{,}3026$, $\ln(30)=3{,}4012$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan empat desimal pada kolom transformasi dan beri tanda kurung pada satuan skala asli di judul kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baris ringkasan data latensi tercatat: asli ($\bar{x}=16{,}57$, $g_1=1{,}5908$), akar ($\bar{y}=3{,}61$ dari eksak $3{,}6056$, $g_1=0{,}9672$), dan log ($\bar{y}=2{,}29$ dari eksak $2{,}2943$, $g_1=0{,}1229$). Latihan: lengkapi tabel untuk data $[5, 10, 20, 45, 90]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tabel kerja transformasi sederhana, tanpa rumus Box-Cox terstandar.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan tata cara penyusunan tabel di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan catatan basis logaritma sehingga pembaca bingung antara $\ln$ dan $\log_{10}$.</p>
  <p><strong>Catatan:</strong> Selalu tulis jelas `ln` untuk basis $e$ agar tidak tertukar dengan `log` basis $10$.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Memilih sebaran kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan panduan keputusan praktis untuk memilih di antara Normal, Eksponensial, Gamma, Beta, dan Seragam berdasarkan domain dan bentuk data.</p>

<details>
  <summary><h3>A. Contoh dua lengkung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua kandidat kurva kontinu pada satu persoalan untuk melihat perbedaan risiko ekor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan Normal($800, 150^2$) vs Eksponensial($1/800$) pada masa pakai lampu.</li>
    <li>Perbandingan Normal($500, 4^2$) vs Seragam($494, 506$) pada botol.</li>
    <li>Menyoroti besar selisih peluang pada daerah keputusan kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua model dapat memiliki rata-rata sama ($E_1[X] = E_2[X]$) tetapi menghasilkan peluang ekor $P(X \lt c)$ yang berbeda jauh akibat perbedaan $\sigma$ dan bentuk (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot atau bandingkan peluang di kedua ujung ($c_L$ dan $c_U$) untuk kedua kandidat model sebelum menetapkan pilihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ambang gagal dini $500$ jam, $\mathrm{Exp}(1/800)$ memprediksi $46{,}47\%$ lampu sudah mati sedangkan $N(800, 150^2)$ hanya memprediksi $2{,}28\%$ (selisih lebih dari $20$ kali lipat). Latihan: bandingkan pada ambang awet $1200$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan model didasarkan pada kecocokan mekanisme dan data, tanpa kriteria AIC/BIC formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung untuk studi kasus lampu di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model hanya karena keduanya memiliki rata-rata yang sama $800$ jam.</p>
  <p><strong>Catatan:</strong> Perbedaan terbesar antar-model kontinu hampir selalu muncul di daerah ekor, bukan di pusat.</p>
</details>

<details>
  <summary><h3>B. Memeriksa luas daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan alokasi luas daerah di sekitar pusat dan kedua ekor pada beberapa kandidat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fraksi luas di selang $[\mu - \sigma, \mu + \sigma]$.</li>
    <li>Fraksi luas yang jatuh di bawah nol jika domain seharusnya nonnegatif.</li>
    <li>Konsistensi total luas sama dengan $1$ di atas domain yang sah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X \sim N(\mu, \sigma^2)$ yang dipakai pada data positif, peluang ilegal di bawah nol adalah $\Phi(-\mu/\sigma)$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Phi(-\mu/\sigma)$ sebagai uji cepat; bila melebihi $0{,}01$ ($1\%$), model Normal mulai berbahaya untuk data positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rata-rata waktu tunggu $5$ menit dan simpangan bakunya $5$ menit, Normal akan memberi peluang waktu tunggu negatif sebesar $\Phi(-1) = 0{,}1587$ ($15{,}87\%$), sesuatu yang mustahil secara fisik. Latihan: cek nilai $\Phi(-\mu/\sigma)$ untuk botol $N(500, 4^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemotongan (<em>truncated Normal</em>) hanya disebut sebagai alternatif lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan penolakan Normal pada data waktu tunggu di Bab 4 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bagian ekor negatif Normal saat memodelkan durasi waktu.</p>
  <p><strong>Catatan:</strong> Setiap kali $\mu \lt 3\sigma$ pada data positif, waspadai peluang negatif dari model Normal.</p>
</details>

<details>
  <summary><h3>C. Menyimpulkan bentuk sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pohon keputusan pemilihan lima sebaran kontinu utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain $[0,1]$ mengarah kuat ke Beta (atau Seragam jika datar).</li>
    <li>Domain $[0, \infty)$ dengan tanpa ingatan mengarah ke Eksponensial; multi-tahap ke Gamma.</li>
    <li>Domain $\mathbb{R}$ yang simetris mengarah ke Normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan domain alami: Normal ($\mathbb{R}$), Eksponensial dan Gamma ($[0, \infty)$), Beta ($[0, 1]$), Seragam ($[a, b]$) (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti tiga pertanyaan berurutan: (1) Apa batas domain alaminya? (2) Apakah data simetris atau menceng? (3) Apa mekanisme fisiknya (jumlah acak, waktu tunggu tunggal, proporsi)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk proporsi kelulusan produk di $[0,1]$ yang miring kiri, domain menjawab Beta dengan $\alpha \gt \beta$. Untuk durasi total $3$ tahap produksi, mekanisme menjawab Gamma dengan $\alpha = 3$. Latihan: tentukan kandidat model untuk tinggi badan, jarak antar-pesan, dan pangsa pasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Model khusus seperti Weibull, Pareto, dan Log-normal hanya disebut sebagai pengembangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis utama Bab 1 sampai Bab 9 sebelum tabel ringkas Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih model dari kemiripan histogram sesaat tanpa memeriksa mekanisme pembentukan data.</p>
  <p><strong>Catatan:</strong> Mekanisme fisik (penjumlahan, waktu tunggu, proporsi) adalah petunjuk paling andal saat sampel masih kecil.</p>
</details>

<details>
  <summary><h3>D. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun matriks pemilihan cepat yang menghubungkan jenis data, sebaran, dan parameter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom jenis data, domain, kandidat sebaran, dan tanda khas ($CV$, $\gamma_1$).</li>
    <li>Contoh konkret untuk masing-masing dari lima sebaran.</li>
    <li>Catatan singkat kapan harus mempertimbangkan transformasi log.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan koefisien variasi khas: Eksponensial ($CV = 1$), Gamma ($CV = 1/\sqrt{\alpha}$), Seragam ($CV = (b-a)/(\sqrt{3}(a+b))$) (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi satu baris per kandidat model tanpa meninggalkan sel kosong; tandai model utama dan model pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris Gamma(3,4) mencatat domain $(0,\infty)$, $CV = 1/\sqrt{3} = 0{,}5774$, $\gamma_1 = 1{,}1547$, dan cocok untuk durasi 3 tahap berurutan. Latihan: tambahkan baris perbandingan untuk $\mathrm{Exp}(0{,}2)$ dan $\mathrm{Beta}(2,5)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup matriks pemilihan untuk sebaran diskret (lihat Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Diperluas menjadi tabel lengkap pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengosongkan kolom domain sehingga batas berlakunya rumus menjadi kabur.</p>
  <p><strong>Catatan:</strong> Menulis domain dan $CV$ berdampingan mencegah salah pilih antara Eksponensial dan Gamma.</p>
</details>

<details>
  <summary><h3>E. Latihan memakai tabel sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pemilihan tabel atau rumus peluang yang tepat berdasarkan skenario soal campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan soal yang membutuhkan tabel $z$ dari rumus tertutup $e^{-\lambda t}$.</li>
    <li>Menentukan kapan rumus Poisson-Gamma dibutuhkan.</li>
    <li>Mengubah satuan waktu sebelum mencari nilai peluang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek rumus inti: $Z=(X-\mu)/\sigma$ (Normal), $e^{-\lambda t}$ (Eksponensial), jumlah Poisson (Erlang/Gamma), $(x-a)/(b-a)$ (Seragam) (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi kata kunci soal (<em>selang</em>, <em>waktu tunggu</em>, <em>jumlah beberapa</em>, <em>proporsi</em>, <em>rata-rata sama</em>), lalu pilih rumus yang cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kata kunci 'waktu hingga pelanggan ke-3 selesai' merujuk ke Gamma ($\alpha=3$), bukan Eksponensial tunggal. Jika tiap layanan rata-rata $4$ menit, maka $\beta=4$ dan $P(T \gt 20) = 0{,}1247$. Latihan: identifikasi sebaran untuk lima kalimat soal singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Soal hanya mencakup lima keluarga kontinu di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi soal campuran di Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Eksponensial $e^{-\lambda t}$ untuk waktu tunggu total $3$ kejadian.</p>
  <p><strong>Catatan:</strong> Bedakan dengan tegas antara <em>satu kejadian berikutnya</em> (Eksponensial) dan <em>$k$ kejadian berikutnya</em> (Gamma).</p>
</details>

<details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan jumlah parameter yang wajib diketahui sebelum menghitung peluang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal butuh $2$ parameter ($\mu, \sigma$); Eksponensial butuh $1$ ($\lambda$ atau $\beta$).</li>
    <li>Gamma butuh $2$ ($\alpha, \beta$); Beta butuh $2$ ($\alpha, \beta$); Seragam butuh $2$ ($a, b$).</li>
    <li>Memastikan tidak ada informasi yang hilang sebelum menghitung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat keabsahan parameter: Normal ($\sigma \gt 0$), Eksponensial ($\lambda \gt 0$), Gamma ($\alpha, \beta \gt 0$), Beta ($\alpha, \beta \gt 0$), Seragam ($a \lt b$) (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh parameter di awal penyelesaian soal; bila satu parameter hilang (mis. $\sigma$ tidak disebut), nyatakan tidak dapat dihitung tanpa asumsi tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal lampu, pernyataan 'rata-rata $800$ jam' cukup untuk $\mathrm{Exp}(1/800)$ karena hanya butuh satu parameter, tetapi tidak cukup untuk Normal tanpa informasi $\sigma$. Latihan: sebutkan parameter yang kurang jika sebuah soal Beta hanya memberi rata-rata $0{,}2857$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pemeriksaan kelengkapan informasi parameter pada soal terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus pemilihan model sebelum masuk ke Bab 11 (Tabel Referensi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan nilai $\sigma$ atau $\alpha$ secara diam-diam ketika tidak tersedia di soal.</p>
  <p><strong>Catatan:</strong> Eksponensial adalah satu-satunya model di buku ini yang cukup ditentukan oleh nilai rata-ratanya saja.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Tabel sebaran kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh lima sebaran kontinu dalam satu tabel kerja induk berkolom seragam untuk referensi cepat.</p>

<details>
  <summary><h3>A. Kolom sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan struktur kolom baku agar perbandingan lima sebaran mudah dipindai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nama sebaran, notasi singkat, dan domain dukungan $D$.</li>
    <li>Fungsi kepekatan $f(x)$ dan CDF $F(x)$ bila berbentuk tertutup.</li>
    <li>Indikator bentuk visual utama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom wajib tabel induk: Sebaran | Domain | PDF $f(x)$ | $E[X]$ | $\mathrm{Var}(X)$ | Kemiringan $\gamma_1$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris berdasarkan jenis domain: tak terbatas (Normal), nonnegatif (Eksponensial, Gamma), dan terbatas (Beta, Seragam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengelompokan domain langsung memperlihatkan bahwa hanya Normal yang membolehkan nilai negatif tanpa pemotongan. Latihan: sketsa ulang kolom induk di satu lembar contekan studi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan tabel numerik panjang ribuan baris; fokus pada struktur rumus acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat ketika mengerjakan Bab 13 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi skala $\beta$ dan laju $\lambda$ tanpa keterangan di judul kolom.</p>
  <p><strong>Catatan:</strong> Satu lembar tabel ringkas buatan sendiri sangat mempercepat evaluasi pemodelan.</p>
</details>

<details>
  <summary><h3>B. Kolom parameter dan pemakaian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan kolom syarat parameter, satuan, dan contoh pemakaian industri yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat domain parameter ($\sigma \gt 0, \lambda \gt 0, a \lt b$).</li>
    <li>Satuan tiap parameter (satuan data vs kebalikan satuan waktu).</li>
    <li>Satu contoh nyata utama per sebaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pemetaan: Normal (volume botol $N(500, 4^2)$ mL), Eksponensial (tunggu loket $\mathrm{Exp}(0{,}2)$/menit), Gamma (total $3$ tahap $\mathrm{Gamma}(3,4)$ menit) (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan tiap sebaran dengan satu contoh jangkar yang sudah dihitung tuntas di buku ini agar mudah diingat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Beta diwakili proporsi cacat lot $\mathrm{Beta}(2,5)$ tak bersatuan, dan Seragam diwakili waktu tunggu bus $U(10, 22)$ menit. Latihan: tambahkan satu contoh pemakaian kedua dari bidang Anda sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya aplikasi statistika terapan S1 tanpa contoh riset pascasarjana.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ringkasan teori ke kasus nyata di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis contoh pemakaian yang domainnya bertentangan dengan sebaran (mis. Beta untuk berat badan).</p>
  <p><strong>Catatan:</strong> Setiap baris dalam tabel rujukan wajib disertai satu contoh jangkar beserta satuannya.</p>
</details>

<details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan satu baris tabel kerja yang terisi penuh dengan angka hasil verifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $E[X]$, $\sigma$, modus, dan peluang contoh pada lima baris.</li>
    <li>Konsistensi empat desimal pada seluruh nilai desimal.</li>
    <li>Penandaan apakah CDF dihitung eksak tertutup atau numerik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris lengkap $\mathrm{Gamma}(3, 4)$: $E[X]=12$, $\sigma=6{,}9282$, modus $8$, $\gamma_1=1{,}1547$, $P(X \lt 10)=0{,}4562$, $P(X \gt 20)=0{,}1247$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi seluruh kolom numerik menggunakan satu sumber hitung konsisten (mis. skrip Python) lalu periksa ulang satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk baris $N(500, 4^2)$: $E[X]=500$, $\sigma=4$, modus $500$, $\gamma_1=0$, $P(X \lt 492)=0{,}0228$, $P(X \gt 508)=0{,}0228$. Latihan: lengkapi baris penuh untuk $\mathrm{Exp}(0{,}2)$ dan $\mathrm{Beta}(2,5)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi cukup 4 desimal untuk kebutuhan bacaan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format contoh bagi lembar laporan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan angka pada tabel berbeda pembulatan dengan angka di dalam paragraf penjelasan.</p>
  <p><strong>Catatan:</strong> Konsistensi antara tabel ringkas dan narasi adalah tanda utama dokumen teknis yang rapi.</p>
</details>

<details>
  <summary><h3>D. Memeriksa luas daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan kolom uji silang luas daerah pada tabel kerja untuk memastikan tidak ada salah hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek batas $F(a) \to 0$ dan $F(b) \to 1$.</li>
    <li>Cek peluang selang utama terhadap $P(\text{kiri}) + P(\text{tengah}) + P(\text{kanan}) = 1$.</li>
    <li>Peringatan jika ada pembulatan yang meleset di atas $0{,}001$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat konsistensi baris tabel: $0 \le P(X \lt L) \le 1$, $0 \le P(X \gt U) \le 1$, dan $P(L \le X \le U) = 1 - P(X \lt L) - P(X \gt U)$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom verifikasi jumlah $P_{\text{tot}}$ pada lembar kerja agar kesalahan tanda langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baris $\mathrm{Exp}(0{,}2)$ dengan $L=3, U=10$: $0{,}4512 + 0{,}4135 + 0{,}1353 = 1.0000$. Pada baris $\mathrm{Beta}(2,5)$ dengan $L=0{,}3, U=0{,}5$: $0{,}5798 + 0{,}3108 + 0{,}1094 = 1.0000$. Latihan: cek baris $N(501{,}5, 3{,}5^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi tabel kerja sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan kebiasaan uji silang dari Bab 1.C dan Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek peluang satu ekor tanpa memeriksa komplemennya.</p>
  <p><strong>Catatan:</strong> Uji jumlah sama dengan $1$ adalah pengaman paling sederhana terhadap kesalahan salin angka.</p>
</details>

<details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan konvensi parameter pada tabel induk cocok dengan dokumentasi perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan nama parameter buku terhadap argumen `scipy.stats` dan R.</li>
    <li>Normal: `loc`$= \mu$, `scale`$= \sigma$ (bukan $\sigma^2$).</li>
    <li>Eksponensial/Gamma: hati-hati perbedaan `scale` vs `rate`.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan cepat Python: `norm(loc=mu, scale=sigma)`, `expon(scale=1/lam)`, `gamma(a=alpha, scale=beta)`, `beta(a=alpha, b=beta)`, `uniform(loc=a, scale=b-a)` (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu kolom sintaks perangkat lunak pada tabel induk agar tidak salah saat berpindah ke kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung $P(T \gt 10)$ pada $\mathrm{Exp}(0{,}2)$ di SciPy ditulis `expon.sf(10, scale=5)` $= 0{,}1353$, bukan `scale=0.2`. Latihan: tuliskan panggilan SciPy untuk $P(X \gt 20)$ pada $\mathrm{Gamma}(3, 4)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintaks merujuk pada konvensi standar Python SciPy dan R dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian referensi sebelum masuk ke Bab 12 (Kesalahan Umum).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan nilai `var` ($\sigma^2$) ke argumen `scale` pada fungsi Normal.</p>
  <p><strong>Catatan:</strong> Selalu uji kode perangkat lunak pada satu angka contoh yang sudah Anda hitung manual.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum sebaran kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun empat jebakan tersering dalam pemakaian sebaran kontinu beserta langkah perbaikan cepat yang bisa langsung diterapkan.</p>

<details>
  <summary><h3>A. Memakai normal untuk data sangat menceng</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahaya nyata memaksakan model Normal pada data waktu tunggu atau data berbatas nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Timbulnya peluang nilai negatif yang mustahil secara fisik.</li>
    <li>Menaksir terlalu rendah peluang kejadian ekstrem di ekor kanan.</li>
    <li>Alternatif benar: Eksponensial, Gamma, atau transformasi log.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk data positif dengan $\sigma \approx \mu$, Normal menghasilkan peluang negatif $\Phi(-1) = 0{,}1587$, jauh melanggar batas domain (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dulu kemiringan dan rasio $\mu/\sigma$; jika $\mu \lt 3\sigma$ pada data positif, hentikan penggunaan Normal mentah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada masa pakai lampu rata-rata $800$ jam, jika dipaksa memakai $N(800, 150^2)$ padahal data bersifat acak murni $\mathrm{Exp}(1/800)$, maka prediksi gagal dini $P(T \lt 500)$ meleset dari $46{,}47\%$ menjadi hanya $2{,}28\%$. Latihan: sebutkan dampak bisnis salah taksir tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan konseptual pemodelan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang temuan pembanding dua lengkung di Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Normal karena merasa tidak yakin bagaimana menghitung peluang Eksponensial atau Gamma.</p>
  <p><strong>Catatan:</strong> Kesalahan memilih keluarga sebaran jauh lebih berbahaya daripada kesalahan pembulatan dua desimal.</p>
</details>

<details>
  <summary><h3>B. Salah satuan parameter laju</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan fatal tertukarnya laju $\lambda$ dengan rata-rata $\beta = 1/\lambda$ atau salah satuan waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan rata-rata waktu tunggu $5$ menit langsung sebagai $\lambda$.</li>
    <li>Mencampur laju per jam dengan batas waktu dalam menit.</li>
    <li>Tertukar antara `rate` (R) dan `scale` (SciPy).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\lambda = 12\text{ kejadian/jam}$, maka dalam satuan menit $\lambda = 0{,}2\text{ kejadian/menit}$ sehingga $E[T] = 1/0{,}2 = 5\text{ menit}$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah semua besaran ke satu satuan waktu dasar dulu sebelum melakukan perkalian $\lambda t$ agar hasilnya benar-benar tak bersatuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\lambda = 0{,}2$/menit dan $t = 2$ jam salah dihitung sebagai $e^{-0{,}4} = 0{,}6703$, padahal seharusnya $t = 120$ menit sehingga $e^{-24} \approx 3{,}78 \times 10^{-11}$. Latihan: perbaiki perhitungan untuk $\lambda = 1/800$ jam dan $t = 30$ hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konsistensi satuan waktu dan konversi skala.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan Bab 4.F, Bab 5.E, dan Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menuliskan satuan di belakang $\lambda$ sehingga tidak sadar sedang mencampur jam dan menit.</p>
  <p><strong>Catatan:</strong> Perkalian $\lambda t$ dalam eksponen wajib selalu menjadi bilangan murni tanpa satuan.</p>
</details>

<details>
  <summary><h3>C. Salah membaca tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga kesalahan membaca tabel cetak Normal baku yang paling sering terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca nilai di tepi sebagai peluang, padahal itu nilai $z$.</li>
    <li>Lupa mengambil $1 - \Phi(z)$ untuk peluang ekor kanan.</li>
    <li>Tertukar jenis tabel (luas dari $-\infty$ ke $z$ vs dari $0$ ke $z$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu verifikasi: jika $z = 0$ memberi nilai $0{,}5000$, tabel bersifat kumulatif penuh; jika $z = 0$ memberi $0{,}0000$, tabel dihitung dari tengah nol (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji cepat di $z = 0$ dan $z = 1$ sebelum membaca satu angka pun pada tabel baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencari $P(Z \gt 1{,}25)$: nilai $\Phi(1{,}25) = 0{,}8944$ adalah peluang kiri; ekor kanan yang benar adalah $1 - 0{,}8944 = 0{,}1056$. Latihan: koreksi jawaban keliru siswa yang menulis $P(Z \gt -1{,}25) = 0{,}1056$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada tabel cetak Normal baku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyegarkan teknik baca tabel dari Bab 1.E dan Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selang $P(-1 \lt Z \lt 1)$ dengan mengurangi $\Phi(1)$ tanpa melibatkan $\Phi(-1)$.</p>
  <p><strong>Catatan:</strong> Sketsa lonceng kecil dengan daerah terarsir selalu mencegah salah baca sisi ekor.</p>
</details>

<details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa empat langkah untuk mengoreksi kesalahan perhitungan sebaran kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek domain dan satuan parameter pertama kali.</li>
    <li>Cek gambar arsiran arah ekor (kiri, tengah, kanan).</li>
    <li>Cek kewajaran akhir memakai aturan empiris dan jumlah total $= 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat cek akhir: (1) $0 \le P \le 1$, (2) tanda $z$ sesuai posisi terhadap $\mu$, (3) satuan hasil sesuai pertanyaan, (4) cocok terhadap uji silang $68$–$95$–$99{,}7$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali selesai mengerjakan soal, alokasikan 20 detik untuk menelusuri keempat poin daftar periksa di atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil soal menyatakan peluang lampu rusak sebelum rata-rata pada Normal sebesar $0{,}85$, uji silang langsung menolaknya karena simetri Normal mewajibkan nilai tepat $0{,}5000$. Latihan: temukan dan perbaiki tiga kesalahan dalam satu solusi contoh fiktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup <em>debugging</em> skrip kode Python lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan sebelum masuk ke bab latihan intensif Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pengecekan akhir saat waktu ujian hampir habis.</p>
  <p><strong>Catatan:</strong> Lima belas detik memeriksa $0 \le P \le 1$ dan posisi terhadap $0{,}5$ menyelamatkan banyak poin.</p>
</details>

<details>
  <summary><h3>E. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan daftar kesalahan umum pribadi agar tidak terulang di pengerjaan berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format log kesalahan: Jenis kesalahan | Contoh salah | Koreksi benar | Pencegahan.</li>
    <li>Mencatat pemicu kesalahan satuan dan tanda negatif.</li>
    <li>Meninjau ulang log sebelum mengerjakan evaluasi akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh baris log: <em>Ragam vs SD</em> | Membagi dengan $16$ pada $N(500, 4^2)$ | Bagi dengan $\sqrt{16}=4$ | Tulis $\sigma=4$ tebal di baris pertama (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap kesalahan yang muncul selama mengerjakan latihan Bab 13–14 ke dalam format empat kolom ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan dua kali mencatat kesalahan yang sama (mis. lupa $1 - \Phi(z)$), kesadaran saat membaca simbol $P(X \gt a)$ meningkat tajam. Latihan: buat tiga baris log dari kesalahan paling sering Anda temui.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kebiasaan belajar mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori ke praktik mandiri Bab 13–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membetulkan angka akhir tanpa mencatat akar penyebab kesalahannya.</p>
  <p><strong>Catatan:</strong> Akar kesalahan yang tertulis rapi jauh lebih mudah dihindari di soal cerita panjang.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Latihan normal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memuat rangkaian latihan berjenjang untuk sebaran Normal: peluang langsung, pencarian nilai batas, soal campuran, dan pembahasan lengkap.</p>

<details>
  <summary><h3>A. Soal peluang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan peluang ekor kiri, kanan, dan selang pada konteks botol dan skor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung peluang isi botol di bawah batas bawah $492$ mL.</li>
    <li>Menghitung peluang skor peserta di antara $85$ dan $115$ pada $N(100, 15^2)$.</li>
    <li>Menghitung peluang gabungan di luar dua batas mutu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $Z = (X - \mu)/\sigma$ dengan pembulatan $z$ dua desimal pada tabel atau penuh saat memakai Python (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan soal 1 sampai 4 secara berurutan tanpa langsung melihat pembahasan pada Subbab D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal 1: pada $N(500, 4^2)$, hitung $P(X \lt 495)$, $P(X \gt 505)$, dan $P(494 \lt X \lt 506)$. Soal 2: pada $N(100, 15^2)$, hitung $P(85 \lt X \lt 115)$ dan $P(X \gt 130)$. Soal 3: pada $N(501{,}5, 3{,}5^2)$, hitung $P(492 \le X \le 508)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh soal mengasumsikan parameter $\mu$ dan $\sigma$ diketahui pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci jawaban numerik diverifikasi penuh pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencari tabel tanpa menuliskan peristiwa asli dalam variabel $X$.</p>
  <p><strong>Catatan:</strong> Kerjakan seluruh soal dengan menggambar kurva arsir kecil di samping setiap nomor.</p>
</details>

<details>
  <summary><h3>B. Soal nilai batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pembalikan peluang target menjadi nilai batas asli dalam satuan mL atau skor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari batas isi botol minimum agar hanya $1\%$ di bawahnya.</li>
    <li>Mencari batas skor $10\%$ peserta tertinggi pada $N(100, 15^2)$.</li>
    <li>Mencari simpangan baku maksimum agar $95\%$ botol masuk $[492, 508]$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus balik utama: $x_p = \mu + z_p \sigma$, dan untuk mencari $\sigma$ dari selang simetris $[\mu - d, \mu + d]$: $\sigma = d / z_{(1+c)/2}$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan luas kiri $p$, baca $z_p$, lalu pecahkan persamaan linear untuk besaran yang ditanyakan ($x_p$, $\mu$, atau $\sigma$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal 4: cari batas bawah $1\%$ terendah pada $N(500, 4^2)$. Soal 5: tentukan skor minimal masuk $10\%$ tertinggi pada $N(100, 15^2)$ ($z_{0{,}90} = 1{,}2816$). Soal 6: berapa $\sigma$ maksimal agar $95{,}45\%$ botol berada di $[492, 508]$?</p>
  <h4>Batas Cakupan</h4>
  <p>Soal invers dua parameter simultan tidak dibahas pada bab pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bekal perancangan spesifikasi mutu pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih $z_{0{,}95} = 1{,}645$ alih-alih $z_{0{,}975} = 1{,}960$ pada selang tengah $95\%$.</p>
  <p><strong>Catatan:</strong> Untuk selang simetris tengah $c$, sisa peluang di setiap satu ekor adalah $(1 - c)/2$.</p>
</details>

<details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan peluang Normal dengan keputusan jumlah unit dan peristiwa berulang sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir banyaknya botol cacat dalam satu lot $10.000$ botol.</li>
    <li>Mencari rata-rata baru $\mu$ setelah mesin digeser agar cacat bawah maksimal $0{,}5\%$.</li>
    <li>Membandingkan dua mesin dengan pasangan $(\mu, \sigma)$ berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya unit cacat harapan dalam lot berukuran $N$ adalah $E[D] = N \times p_{\text{cacat}}$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu peluang cacat per unit memakai Normal, lalu kalikan dengan ukuran lot untuk menerjemahkan ke jumlah unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal 7: bandingkan jumlah botol cacat per $10.000$ unit antara Mesin A $N(500, 4^2)$ dan Mesin B $N(501{,}5, 3{,}5^2)$ pada $[492, 508]$. Soal 8: ke nilai berapa $\mu$ Mesin A harus disetel agar $P(X \lt 492) = 0{,}0050$ ($z = -2{,}5758$)?</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi binomial eksak untuk probabilitas jumlah cacat berlebih dibahas di buku sebaran diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil peluang ke studi kasus lengkap Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Mesin B pasti lebih buruk hanya karena pusatnya meleset $1{,}5$ mL, tanpa menghitung total cacat.</p>
  <p><strong>Catatan:</strong> Penurunan $\sigma$ sering kali lebih ampuh menekan total cacat daripada sekadar menjaga pusat tepat di target.</p>
</details>

<details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan kunci jawaban lengkap disertai langkah pembakuan dan uji silang setiap soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembahasan Soal 1–3 (peluang langsung).</li>
    <li>Pembahasan Soal 4–6 (nilai batas dan $\sigma$ maksimum).</li>
    <li>Pembahasan Soal 7–8 (lot produksi dan penyetelan pusat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh nilai diverifikasi dari CDF eksak $\Phi(z)$ hingga empat desimal (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan langkah kerja Anda baris demi baris; tandai selisih kecil akibat pembulatan $z$ dua desimal tabel cetak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jawaban kunci: S1 ($0{,}1056$; $0{,}1056$; $0{,}8664$), S2 ($0{,}6827$; $0{,}0228$), S3 ($0{,}9650$), S4 ($490{,}69$ mL), S5 ($119{,}22$), S6 ($4{,}00$ mL), S7 (Mesin A $455$ vs Mesin B $350$ botol per $10.000$), S8 ($492 + 2{,}5758 \cdot 4 = 502{,}30$ mL).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembulatan tabel cetak dapat berbeda hingga $\pm 0{,}0005$ dibanding hasil komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus latihan Normal sebelum beralih ke Eksponensial dan Gamma di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat angka akhir tanpa memeriksa apakah tanda $z$ dan langkah pengurangan sudah benar.</p>
  <p><strong>Catatan:</strong> Perhatikan pada S7: Mesin B memiliki total cacat lebih rendah ($350$ vs $455$) karena $\sigma$ lebih kecil.</p>
</details>

<details>
  <summary><h3>E. Latihan memakai tabel sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih kecepatan interpolasi linear pada tabel cetak $\Phi(z)$ ketika peluang tidak muncul tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan dua nilai peluang terdekat yang mengapit $p$.</li>
    <li>Rumus interpolasi linear di antara $z_1$ dan $z_2$.</li>
    <li>Mengecek hasil interpolasi terhadap nilai eksak komputasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear: $z \approx z_1 + \frac{p - \Phi(z_1)}{\Phi(z_2) - \Phi(z_1)} (z_2 - z_1)$ untuk $\Phi(z_1) \lt p \lt \Phi(z_2)$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu dua pasangan titik pengapit di atas dan di bawah $p$, lalu substitusi ke rumus proporsi linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $p = 0{,}9500$, nilai tabel mengapit $\Phi(1{,}64)=0{,}9495$ dan $\Phi(1{,}65)=0{,}9505$, sehingga interpolasi tepat di tengah memberikan $z = 1{,}6450$. Latihan: interpolasi $z$ untuk $p = 0{,}9000$ antara $z=1{,}28$ dan $z=1{,}29$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya interpolasi linear tingkat satu; sudah sangat memadai untuk kebutuhan S1.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pengerjaan ujian kertas tanpa kalkulator statistik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik pembilang dan penyebut pada pecahan proporsi interpolasi.</p>
  <p><strong>Catatan:</strong> Selalu pastikan hasil $z$ interpolasi jatuh di antara $z_1$ dan $z_2$.</p>
</details>

<details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kekeliruan antara $\sigma$ dan $\sigma^2$ pada notasi latihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan notasi $N(500, 16)$ (ragam) vs $N(500, 4^2)$ (eksplisit SD).</li>
    <li>Kebiasaan menuliskan $\mu = \dots, \sigma = \dots$ sebelum mulai menghitung.</li>
    <li>Meninjau kembali soal yang rawan jebakan ragam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sebagian besar buku statistika, angka kedua pada $N(\mu, \sigma^2)$ adalah <em>ragam</em>, sehingga simpangan baku adalah $\sigma = \sqrt{\sigma^2}$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali bertemu notasi $N(a, b)$, tanyakan dulu apakah $b$ dinyatakan dengan kuadrat atau tanpa kuadrat, lalu cek satuan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada penulisan $N(100, 225)$, simpangan bakunya adalah $\sqrt{225} = 15$, bukan $225$. Pada soal S2 di atas, jika keliru memakai $225$, maka $z$ untuk $130$ menjadi $0{,}13$ alih-alih $2{,}00$. Latihan: periksa notasi ragam pada empat buku rujukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konvensi penulisan notasi Normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan kebiasaan notasi yang rapi dan aman.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda kuadrat atau satuan kuadrat (mis. $\text{mL}^2$) pada data soal.</p>
  <p><strong>Catatan:</strong> Menulis $N(500, 4^2)$ secara eksplisit selalu lebih aman dari $N(500, 16)$.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Latihan eksponensial dan gamma</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengasah keterampilan menghitung peluang waktu tunggu tunggal (Eksponensial), jumlah beberapa kejadian (Gamma), serta sifat tanpa ingatan.</p>

<details>
  <summary><h3>A. Soal waktu tunggu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan peluang waktu tunggu satu kejadian dan pemanfaatan sifat tanpa ingatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang antre kurang dari $3$ menit dan lebih dari $10$ menit.</li>
    <li>Peluang bersyarat setelah sudah menunggu beberapa menit.</li>
    <li>Kuantil waktu tunggu ke-90.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $S(t) = e^{-\lambda t}$ untuk peluang ekor kanan dan $t_p = -\ln(1-p)/\lambda$ untuk kuantil (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi dulu rata-rata ke laju $\lambda = 1/E[T]$ pada satuan menit yang seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal 1: loket dengan rata-rata tunggu $5$ menit ($\lambda = 0{,}2$/menit); hitung $P(T \lt 3)$, $P(T \gt 10)$, dan $P(T \gt 14 \mid T \gt 4)$. Soal 2: tentukan batas waktu tunggu yang hanya dilampaui $10\%$ pelanggan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu antrean tunggal tanpa parameter banyak pelayan.</p>
  <h4>Keterkaitan</h4>
  <p>Pembahasan lengkap tersaji pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan waktu yang sudah berlalu ke eksponen saat menerapkan sifat tanpa ingatan.</p>
  <p><strong>Catatan:</strong> Pada soal tanpa ingatan, waktu yang telah lewat dapat langsung dicoret.</p>
</details>

<details>
  <summary><h3>B. Soal jumlah waktu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan rata-rata, simpangan baku, modus, dan peluang pada sebaran Gamma/Erlang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu total $3$ layanan berurutan masing-masing rata-rata $4$ menit.</li>
    <li>Penggunaan rumus ekor Erlang untuk $\alpha = 3$.</li>
    <li>Perbandingan waktu total rata-rata terhadap waktu paling sering muncul (modus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $S \sim \mathrm{Gamma}(3, \beta)$, $P(S \gt x) = e^{-x/\beta}\!\left(1 + \frac{x}{\beta} + \frac{(x/\beta)^2}{2}\right)$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $u = x/\beta$ dengan teliti, evaluasi tiga suku polinomial di dalam kurung, lalu kalikan dengan $e^{-u}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal 3: pada $\mathrm{Gamma}(3, 4)$ menit, hitung $E[S]$, $\sigma$, modus, $P(S \le 10)$, dan $P(S \gt 20)$. Soal 4: jika tiap layanan rata-rata $2$ menit dan ada $4$ tahap ($\mathrm{Gamma}(4, 2)$), berapa $E[S]$ dan $\sigma$?</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $\alpha$ besar, cukup gunakan pendekatan perangkat lunak atau rumus jumlah Poisson.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung teori Bab 5 dengan praktik soal.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di suku $j = \alpha$ alih-alih $j = \alpha - 1$ pada deret Poisson-Erlang.</p>
  <p><strong>Catatan:</strong> Untuk $\mathrm{Gamma}(\alpha, \beta)$ bulat, jumlah suku di dalam kurung tepat sebanyak $\alpha$ suku.</p>
</details>

<details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan dalam satu soal kapan harus memakai Eksponensial, kapan Gamma, dan kapan Normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan waktu $1$ panggilan vs $3$ panggilan berurutan.</li>
    <li>Menentukan model tepat untuk masa pakai rata-rata $800$ jam.</li>
    <li>Mengecek perubahan peluang setelah terjadi konversi satuan jam ke hari.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi satuan: $\mathrm{Exp}(1/800\text{ jam}^{-1})$ pada $t = 20{,}83\text{ hari}$ sama dengan $t = 500\text{ jam}$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dahulu apakah peristiwa melibatkan $1$ kejadian (Eksponensial) atau $k$ kejadian (Gamma), lalu seragamkan satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal 5: lampu memiliki masa pakai $\mathrm{Exp}(1/800\text{ jam}^{-1})$; hitung peluang rusak sebelum $500$ jam dan peluang bertahan lebih dari $1200$ jam. Soal 6: bandingkan peluang bertahan $500$ jam lagi bila sudah menyala $700$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan keausan mekanis pada lampu dalam model Eksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan studi kasus lengkap lampu pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah satuan $t$ tanpa mengubah satuan $\lambda$.</p>
  <p><strong>Catatan:</strong> Selalu uji kembali bahwa hasil kali $\lambda t$ bebas dari satuan.</p>
</details>

<details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan kunci jawaban terverifikasi empat desimal untuk Soal 1 hingga Soal 6.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembahasan rinci Soal 1–2 (Eksponensial).</li>
    <li>Pembahasan rinci Soal 3–4 (Gamma/Erlang).</li>
    <li>Pembahasan rinci Soal 5–6 (lampu dan tanpa ingatan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua eksponensial dan jumlah Poisson dievaluasi tepat dengan `math.exp` dan `math.log` (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap angka antara hasil hitungan Anda dan kunci berikut untuk menemukan lokasi salah hitung bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: S1 ($0{,}4512$; $0{,}1353$; $0{,}1353$), S2 ($-5\ln 0{,}10 = 11{,}5129$ menit), S3 ($12$; $6{,}9282$; $8$; $0{,}4562$; $0{,}1247$), S4 ($8$ menit; $\sqrt{16} = 4$ menit), S5 ($0{,}4647$; $0{,}2231$), S6 ($e^{-500/800} = 0{,}5353$).</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi pembulatan manual $\pm 0{,}0005$ dapat diterima.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup latihan Eksponensial/Gamma sebelum masuk ke cerita lampu penuh Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai peluang bertahan $0{,}5353$ dengan peluang gagal $0{,}4647$.</p>
  <p><strong>Catatan:</strong> Perhatikan S5 dan S6: $0{,}4647 + 0{,}5353 = 1.0000$, bukti langsung sifat tanpa ingatan.</p>
</details>

<details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi ulang satuan dan jenis parameterisasi pada seluruh jawaban latihan Bab 14.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi $\lambda = 1/\beta$ untuk Soal 1, 2, 5, dan 6.</li>
    <li>Verifikasi $\alpha$ dan $\beta$ untuk Soal 3 dan 4.</li>
    <li>Cek keselarasan hasil terhadap logika waktu tunggu nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathrm{Gamma}(4, 2)$, koefisien variasi turun menjadi $CV = 1/\sqrt{4} = 0{,}5000$ dibanding $1.0000$ pada Eksponensial tunggal (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $CV$ antar-soal untuk melihat bagaimana penjumlahan tahap membuat variasi relatif menyempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika tahap bertambah dari $\alpha = 1$ (loket) ke $\alpha = 3$ (S3) lalu $\alpha = 4$ (S4), $CV$ turun berturut-turut dari $1.0000 \to 0{,}5774 \to 0{,}5000$. Latihan: berapa $\alpha$ agar $CV = 0{,}25$?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis variasi relatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi konvergensi bentuk Gamma menuju lonceng Normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ragam ikut mengecil padahal ragam justru bertambah linear ($\alpha\beta^2$).</p>
  <p><strong>Catatan:</strong> Ragam <em>bertambah</em> saat tahap ditambah, tetapi koefisien variasi relatif ($CV$) <em>mengecil</em>.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita masa pakai lampu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas satu soal cerita lengkap masa pakai lampu dari membaca data, membandingkan kandidat model, menghitung risiko garansi, hingga menyimpulkan keputusan.</p>

<details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekstrak fakta inti, target garansi, dan satuan dari narasi masalah produsen lampu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata masa pakai yang diklaim sebesar $800$ jam.</li>
    <li>Batas klaim garansi kegagalan dini pada $500$ jam.</li>
    <li>Ambang ketahanan premium pada $1200$ jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama cerita: $E[T] = 800$ jam, batas bawah garansi $t_L = 500$ jam, batas atas $t_U = 1200$ jam (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan informasi terukur dari klaim pemasaran, dan catat apakah ada informasi simpangan baku atau tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Narasi hanya menyebutkan rata-rata $800$ jam untuk lampu LED tanpa keausan bertahap, namun tim pesaing mengusulkan asumsi Normal $N(800, 150^2)$ sebagai pembanding. Latihan: identifikasi parameter tambahan apa yang dibutuhkan agar klaim garansi dapat diuji lebih akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Data disederhanakan untuk latihan analisis model, bukan laporan uji pabrik sesungguhnya.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan pola pembandingan dua lengkung dari Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih rumus tanpa membaca apakah data mencantumkan simpangan baku.</p>
  <p><strong>Catatan:</strong> Membaca soal cerita secara terstruktur memisahkan fakta wajib dari asumsi tambahan.</p>
</details>

<details>
  <summary><h3>B. Memilih sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih dan membandingkan kandidat Eksponensial($1/800$) terhadap Normal($800, 150^2$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan Eksponensial tepat bagi kegagalan elektronik acak.</li>
    <li>Alasan Normal lebih tepat bagi komponen filamen yang aus seragam.</li>
    <li>Konsekuensi garansi dari kedua pilihan tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksponensial memiliki laju kegagalan konstan $h(t) = \lambda = 1/800$ per jam, sedangkan Normal memiliki laju kegagalan menanjak tajam mendekati $\mu$ (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sifat mekanisme rusak barang (acak murni vs aus seiring waktu) sebagai dasar memilih model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila komponen gagal mendadak akibat lonjakan listrik acak, gunakan $\mathrm{Exp}(1/800)$. Bila filamen menipis seragam dan rata-rata putus sekitar $800 \pm 150$ jam, gunakan $N(800, 150^2)$. Latihan: usulkan model kompromi bila kegagalan terjadi setelah beberapa tahap keausan (Gamma).</p>
  <h4>Batas Cakupan</h4>
  <p>Sebaran Weibull dibahas sekadar sebagai pengayaan konsep keausan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas peranan mekanisme fisik dari Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap garansi $500$ jam aman bagi semua produk berata-rata $800$ jam.</p>
  <p><strong>Catatan:</strong> Jika model sebenarnya Eksponensial, memberi garansi $500$ jam sangat berisiko tinggi.</p>
</details>

<details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung secara berdampingan peluang klaim garansi dan peluang ketahanan tinggi kedua model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $P(T \lt 500)$ dan $P(T \gt 1200)$ untuk $\mathrm{Exp}(1/800)$.</li>
    <li>Evaluasi $P(T \lt 500)$ dan $P(T \gt 1200)$ untuk $N(800, 150^2)$.</li>
    <li>Penerjemahan ke jumlah lampu rusak per $1000$ unit terjual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathrm{Exp}(1/800)$: $P(T \lt 500) = 1 - e^{-0{,}625}$, $P(T \gt 1200) = e^{-1{,}5}$. Pada $N(800, 150^2)$: $z_L = -2{,}00$, $z_U = +2{,}67$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keempat peluang dalam satu tabel sejajar agar rasio perbedaannya langsung terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model Eksponensial memberi klaim garansi $46{,}47\%$ ($465$ lampu per $1000$) dan tahan lama $22{,}31\%$ ($223$ lampu). Model Normal memberi klaim garansi $2{,}28\%$ ($23$ lampu per $1000$) dan tahan lama $0{,}38\%$ ($4$ lampu). Latihan: hitung rasio selisih klaim garansi kedua model.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi lot tidak melibatkan pengembalian sebagian atau penundaan klaim.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan dampak langsung dari pemilihan model pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai peluang $P(T \lt 500)$ dengan $P(T \gt 500)$ saat menyusun estimasi biaya.</p>
  <p><strong>Catatan:</strong> Perbedaan $465$ vs $23$ lampu per seribu adalah bukti nyata betapa mahalnya salah pilih sebaran.</p>
</details>

<details>
  <summary><h3>D. Menyimpulkan bentuk sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan rekomendasi manajerial yang mencantumkan ketidakpastian model dan langkah verifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menolak penetapan garansi $500$ jam sebelum data uji hidup terkumpul.</li>
    <li>Menyarankan pengecekan rasio $s/\bar{x}$ dari sampel uji dipercepat.</li>
    <li>Menetapkan batas aman garansi berdasarkan kuantil $p = 0{,}05$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas garansi $5\%$ klaim adalah $t_{0{,}05} = -800\ln(0{,}95) = 41{,}03$ jam pada Eksponensial, vs $800 - 1{,}645(150) = 553{,}27$ jam pada Normal (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan kedua skenario dalam rekomendasi singkat lalu usulkan uji sampel awal untuk memutuskan mana yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keputusan terbaik adalah mengumpulkan $n \ge 30$ data uji hidup untuk membedakan $s/\bar{x} \approx 1$ (Eksponensial) dari $s/\bar{x} \approx 0{,}19$ (Normal) sebelum mengunci masa garansi. Latihan: tuliskan memo dua kalimat untuk direktur mutu.</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan uji hidup tersensor (<em>censored data</em>) berada di buku keandalan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pola laporan keputusan pada Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata kedua angka garansi ($41$ dan $553$ jam) secara sembarangan.</p>
  <p><strong>Catatan:</strong> Jangan pernah merata-ratakan prediksi dari dua model yang mekanisme fisiknya bertentangan.</p>
</details>

<details>
  <summary><h3>E. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekam ringkasan skenario perbandingan lampu ke dalam satu tabel keputusan rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom model, parameter, $P(T \lt 500)$, $P(T \gt 1200)$, dan kuantil $5\%$.</li>
    <li>Penandaan asumsi risiko di catatan kaki tabel.</li>
    <li>Keutuhan satuan jam dan persen di setiap kolom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ringkas: Exp ($46{,}47\%$, $22{,}31\%$, $41{,}03$ jam); Normal ($2{,}28\%$, $0{,}38\%$, $553{,}27$ jam) (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan semua angka diambil dari langkah hitung Subbab C dan D tanpa perubahan pembulatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel perbandingan ini memudahkan direktur melihat secara instan selisih $13$ kali lipat pada batas garansi aman $5\%$. Latihan: tambahkan baris ketiga untuk $\mathrm{Gamma}(4, 200)$ ($E[T]=800$, $\sigma=400$ jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada format tabel ringkas untuk komunikasi teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Format serupa digunakan kembali pada laporan kasus botol Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan satuan jam di kolom kuantil sehingga tertukar dengan nilai persen.</p>
  <p><strong>Catatan:</strong> Tabel keputusan yang kuat memampatkan perhitungan satu halaman menjadi satu pandangan mata.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Menaksir peluang melewati batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan perhatian pada analisis ekor (<em>exceedance probability</em>): menaksir peluang sebuah ukuran melampaui batas aman atas maupun batas bawah.</p>

<details>
  <summary><h3>A. Contoh dua lengkung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan peluang melewati batas kritis pada dua proses atau dua model berpusat sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $N(500, 4^2)$ terhadap $N(501{,}5, 3{,}5^2)$ di batas $508$ mL.</li>
    <li>Dampak pergeseran kecil rata-rata terhadap ekor kanan.</li>
    <li>Kejutan lonjakan relatif di daerah ekor dibandingkan perubahan di pusat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peluang melewati batas atas adalah $P(X \gt U)$, sedangkan melewati batas bawah adalah $P(X \lt L)$; total melewati batas $P_{\text{luar}} = P(X \lt L) + P(X \gt U)$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung baik selisih absolut maupun rasio relatif kedua peluang ekor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika rata-rata botol bergeser dari $500$ ke $501{,}5$ mL (naik hanya $0{,}3\%$), peluang melewati $508$ mL melonjak dari $2{,}28\%$ ke $3{,}16\%$ (naik $39\%$ relatif!), meski $\sigma$ turun ke $3{,}5$ mL. Latihan: hitung rasio perubahan di batas bawah $492$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori nilai ekstrem (GEV) untuk bencana ratusan tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung indeks kapabilitas mutu Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan rata-rata sebesar $0{,}3\%$ hanya berdampak $0{,}3\%$ pula pada risiko ekor.</p>
  <p><strong>Catatan:</strong> Di daerah ekor, pergeseran kecil pusat proses dapat melipatgandakan peluang kegagalan.</p>
</details>

<details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kewajaran taksiran peluang ekstrem agar tidak salah tafsir akibat ekstrapolasi model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waspada bila $|z| \gt 3{,}5$ di mana bentuk ekor nyata sering menyimpang dari Normal.</li>
    <li>Membandingkan taksiran model dengan frekuensi historis kejadian melewati batas.</li>
    <li>Menyertakan kalimat kehati-hatian ketika ekor sangat tipis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $z \gt 3$, $\Phi(-z)$ turun sangat cepat ($\Phi(-3)=0{,}00135$; $\Phi(-4)=0{,}0000317$), sehingga sangat sensitif terhadap asumsi normalitas (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap taksiran di bawah $0{,}001$ sebagai <em>ekstrapolasi sensitif</em> dan cek keberadaan pencilan pada data asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol $N(501{,}5, 3{,}5^2)$, skor $z_L = -2{,}7143$ menghasilkan $P(X \lt 492) = 0{,}0033$, masih cukup wajar untuk dilaporkan tetapi tetap perlu dipantau di lapangan. Latihan: jelaskan risiko melaporkan $P(Z \gt 5) = 2{,}9 \times 10^{-7}$ tanpa bukti data sangat besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan sensitivitas bersifat praktis tanpa teorema <em>large deviations</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kewajaran kesesuaian Bab 8 dengan batas mutu Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka $1$ dalam $1$ juta sebagai jaminan mutlak bebas cacat.</p>
  <p><strong>Catatan:</strong> Semakin jauh ke daerah ekor, semakin besar ketergantungan angka pada asumsi bentuk kurva.</p>
</details>

<details>
  <summary><h3>C. Menyimpulkan bentuk sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan ketebalan ekor (ringan vs berat) dengan pemilihan model saat menaksir risiko.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekor tipis (Seragam terbatas, Normal) vs ekor panjang (Eksponensial, Gamma).</li>
    <li>Efek salah pilih model terhadap kesalahan alokasi cadangan risiko.</li>
    <li>Rekomendasi memilih model konservatif bila konsekuensi melewati batas sangat mahal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi laju gagal $h(x) = f(x)/S(x)$ membedakan ekor konstan Eksponensial ($h(x)=\lambda$) dari ekor makin cepat turun Normal (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan laju gagal atau peluang melampaui batas kedua kandidat sebelum menentukan cadangan kapasitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ambang tinggi $1200$ jam di kasus lampu, Eksponensial memprediksi $22{,}31\%$ masih menyala sedangkan Normal hanya $0{,}38\%$. Untuk waktu tunggu layanan $\mathrm{Exp}(0{,}2)$, $13{,}53\%$ pelanggan menunggu lebih dari dua kali rata-ratanya ($10$ menit). Latihan: bandingkan dengan $U(10, 22)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis <em>heavy-tailed</em> Pareto atau Cauchy secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pertimbangan strategis pada Bab 15 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai simpangan baku sama untuk mengasumsikan kedua sebaran punya risiko ekor sama.</p>
  <p><strong>Catatan:</strong> Bentuk ekor menentukan seberapa sering kejadian ekstrem tak terduga muncul.</p>
</details>

<details>
  <summary><h3>D. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan peluang melewati batas dalam persen dan PPM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom batas kritis, skor $z$ (jika Normal), peluang desimal, persen, dan PPM.</li>
    <li>Pemisahan tegas antara cacat bawah ($LSL$) dan cacat atas ($USL$).</li>
    <li>Baris total luar batas dan baris lulus batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi eksak: $\text{PPM} = 10^6 \times P_{\text{luar}}$ dan persentase lulus $= 100\% \times (1 - P_{\text{luar}})$ (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kontribusi $LSL$ dan $USL$ agar tim produksi langsung tahu arah perbaikan mesin yang paling mendesak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol $N(501{,}5, 3{,}5^2)$: bawah $LSL=492$ menyumbang $3.320{,}9$ PPM ($0{,}33\%$), atas $USL=508$ menyumbang $31.645{,}4$ PPM ($3{,}16\%$), total $34.966{,}4$ PPM (dibulatkan dari nilai eksak) (lulus $96{,}50\%$). Latihan: susun baris serupa untuk $N(500, 4^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi pembulatan PPM sampai 1 desimal.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada perhitungan kapabilitas Bab 17 dan laporan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan cacat bawah dan atas sebelum memeriksa sisi mana yang dominan.</p>
  <p><strong>Catatan:</strong> Hampir $90\%$ cacat pada Mesin B terjadi di sisi <em>atas</em> batas mutu karena pusatnya terlalu tinggi.</p>
</details>

<details>
  <summary><h3>E. Latihan memakai tabel sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas aman baru agar peluang melewati batas tidak melampaui target $\alpha$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari batas atas $U$ sehingga $P(X \gt U) = 0{,}01$.</li>
    <li>Mencari batas waktu layanan SLA sehingga hanya $5\%$ melampauinya.</li>
    <li>Menghitung selang $99\%$ aman untuk waktu tunggu total Gamma.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk target risiko $\alpha$: $U = \mu + z_{1-\alpha}\sigma$ (Normal) dan $U = -\ln(\alpha)/\lambda$ (Eksponensial) (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan memakai $1 - \alpha$ pada tabel kumulatif Normal dan $\alpha$ langsung di dalam $-\ln(\alpha)$ pada Eksponensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk target hanya $5\%$ pelanggan menunggu lebih dari $U$ pada $\mathrm{Exp}(0{,}2)$, diperoleh $U = -5\ln(0{,}05) = 14{,}9787$ menit. Pada botol $N(500, 4^2)$, $99\%$ tidak melewati batas $U = 500 + 2{,}3263(4) = 509{,}31$ mL. Latihan: cari $U$ untuk $\alpha = 0{,}02$.</p>
  <h4>Batas Cakupan</h4>
  <p>Cukup kasus satu sisi; analisis alokasi $\alpha$ dua sisi tak simetris di luar lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan penentuan spesifikasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $\alpha = 0{,}05$ langsung ke $\Phi^{-1}$ sehingga mendapatkan batas kiri, bukan atas.</p>
  <p><strong>Catatan:</strong> Batas atas dengan ekor kanan $5\%$ berkorespondensi dengan luas kiri $95\%$ ($z = +1{,}645$).</p>
</details>

<details>
  <summary><h3>F. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa sensitivitas peluang melewati batas terhadap galat kecil pada $\mu$ dan $\sigma$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan efek kenaikan $\mu$ sebesar $0{,}5$ mL vs kenaikan $\sigma$ sebesar $0{,}5$ mL.</li>
    <li>Menilai parameter mana yang paling perlu dikendalikan ketat.</li>
    <li>Menyajikan rentang skenario terbaik dan terburuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan batas $z_U = (U - \mu)/\sigma$ jauh lebih peka terhadap perubahan $\sigma$ ketika $z_U$ sudah besar (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji sensitivitas sederhana: geser $\mu$ naik $10\%$ dari $\sigma$ dan $\sigma$ naik $10\%$, lalu bandingkan perubahan PPM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $N(500, 4^2)$: jika $\mu$ bergeser $1{,}0$ mL ($501$), $P(X \gt 508)$ naik dari $2{,}28\%$ ke $4{,}01\%$. Jika $\sigma$ naik $1{,}0$ mL ($5$), $P(X \gt 508)$ naik ke $5{,}48\%$. Latihan: ulangi pada batas $506$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis sensitivitas dua titik sederhana tanpa turunan parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat rekomendasi pengendalian mutu di Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fluktuasi $\sigma$ saat memantau mesin pengisian.</p>
  <p><strong>Catatan:</strong> Menekan variasi ($\sigma$) memberikan perlindungan dua sisi sekaligus di batas bawah dan batas atas.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Sebaran kontinu dan batas mutu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan pemodelan sebaran kontinu langsung ke konsep kapabilitas proses industri ($C_p$ dan $C_{pk}$) menggunakan batas spesifikasi $[LSL, USL]$.</p>

<details>
  <summary><h3>A. Contoh data ukur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali istilah batas spesifikasi ($LSL, USL$), target ($T$), dan rentang toleransi alami ($6\sigma$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan batas spesifikasi pelanggan ($LSL, USL$) vs batas sebaran proses ($\mu \pm 3\sigma$).</li>
    <li>Arti proses mampu (<em>capable</em>) ketika $6\sigma \lt USL - LSL$.</li>
    <li>Kasus berjalan botol $[492, 508]$ mL dengan target $500$ mL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kapabilitas potensial $C_p = \frac{USL - LSL}{6\sigma}$ dan indeks kapabilitas aktual $C_{pk} = \min\!\left(\frac{USL - \mu}{3\sigma}, \frac{\mu - LSL}{3\sigma}\right)$ (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu lebar toleransi $USL - LSL$, bandingkan dengan $6\sigma$, lalu evaluasi kedua sisi $C_{pk}$ untuk melihat arah pergeseran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol $N(500, 4^2)$ dengan $[492, 508]$: $C_p = 16/(6 \cdot 4) = 0{,}6667$ dan $C_{pk} = 0{,}6667$. Karena $C_p \lt 1$, variasi mesin belum memadai meskipun pusatnya tepat di target. Latihan: hitung $C_p$ bila $\sigma$ ditekan menjadi $2$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada indeks kapabilitas klasik untuk data Normal stabil; indeks non-normal hanya disinggung.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang langsung dalam kajian kasus akhir Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur batas spesifikasi pelanggan dengan batas kendali grafik $\bar{X}$.</p>
  <p><strong>Catatan:</strong> Nilai $C_p = C_{pk}$ terjadi tepat ketika rata-rata proses berada di tengah $[LSL, USL]$.</p>
</details>

<details>
  <summary><h3>B. Memeriksa luas daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan langsung angka $C_{pk}$ dengan persentase lulus dan PPM cacat di luar batas mutu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi $C_{pk} = 1{,}00$ setara $3\sigma$ ($99{,}73\%$ lulus / $2700$ PPM).</li>
    <li>Konversi $C_{pk} = 1{,}33$ setara $4\sigma$ ($99{,}9937\%$ lulus / $63$ PPM).</li>
    <li>Perhitungan aktual untuk $C_{pk} = 0{,}6667$ dan $0{,}6190$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proses terpusat ($C_p = C_{pk}$), peluang lulus tepat di dalam spesifikasi adalah $2\Phi(3 C_p) - 1$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $3 C_p$ untuk memperoleh batas $z$, baca $\Phi(z)$, lalu hitung total cacat $2(1 - \Phi(3 C_p)) \times 10^6$ PPM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada botol $N(500, 4^2)$ ($C_p = 0{,}6667$), $3 C_p = 2{,}00$, sehingga lulus $= 95{,}45\%$ ($45.500{,}3$ PPM). Jika $\sigma$ ditekan menjadi $2$ mL ($C_p = 1{,}3333$), $3 C_p = 4{,}00$ dan cacat anjlok ke $63{,}3$ PPM. Latihan: hitung PPM untuk $C_p = 1{,}00$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan pergeseran $1{,}5\sigma$ jangka panjang yang dipakai pada konvensi Six Sigma komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali tabel PPM di Bab 16.D ke metrik manajemen mutu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $C_{pk} = 0{,}67$ sudah cukup baik karena mendekati $1$.</p>
  <p><strong>Catatan:</strong> Setiap kenaikan $C_p$ sebesar $0{,}33$ menambah satu simpangan baku ruang aman di tiap sisi batas.</p>
</details>

<details>
  <summary><h3>C. Menyimpulkan bentuk sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah data mutu benar-benar layak memakai $C_p/C_{pk}$ berbasis Normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian simetri dan Q-Q plot sebagai syarat sah $C_{pk}$ klasik.</li>
    <li>Bahaya memakai $C_{pk}$ Normal pada data waktu tunggu menceng kanan.</li>
    <li>Prioritas perbaikan: persempit $\sigma$ dulu atau geser $\mu$ ke target.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $C_p - C_{pk}$ mengukur besarnya kerugian kapabilitas akibat ketidakpusatan rata-rata proses (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $C_p \gt 1{,}33$ tetapi $C_{pk} \lt 1$, cukup pusatkan ulang mesin. Jika $C_p \lt 1$, mesin wajib diperbaiki agar variasinya turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Mesin B $N(501{,}5, 3{,}5^2)$: $C_p = 16/21 = 0{,}7619$ dan $C_{pk} = 6{,}5/10{,}5 = 0{,}6190$. Selisih $0{,}1429$ menandakan kerugian akibat pusat terlalu tinggi, namun perbaikan utama tetap harus menurunkan $\sigma$. Latihan: rumuskan prioritas jika $C_p = 1{,}50$ dan $C_{pk} = 0{,}80$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup indeks kapabilitas nonparametrik berbasis persentil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan keputusan teknis Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proses bebas masalah hanya karena $C_p$ tinggi tanpa memeriksa $C_{pk}$.</p>
  <p><strong>Catatan:</strong> Indeks $C_p$ adalah potensi terbaik mesin; $C_{pk}$ adalah kinerja nyata yang diterima pelanggan.</p>
</details>

<details>
  <summary><h3>D. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan dua konfigurasi mesin pada spesifikasi mutu yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom mesin, $\mu$, $\sigma$, $C_p$, $C_{pk}$, lulus (%), dan cacat (PPM).</li>
    <li>Perbandingan langsung Mesin A ($500, 4$), Mesin B ($501{,}5, 3{,}5$), dan Target Ideal ($500, 2$).</li>
    <li>Catatan singkat tindakan perbaikan tiap baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target ideal $\sigma = 2$ mL dicapai dengan memecahkan $\frac{16}{6\sigma} = \frac{4}{3} \implies \sigma = 2{,}00$ mL (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan baris dari kinerja terendah hingga target ideal untuk memudahkan presentasi manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel mutu menampilkan: Mesin A ($C_p=0{,}67, C_{pk}=0{,}67, 45.500$ PPM), Mesin B ($C_p=0{,}76, C_{pk}=0{,}62, 34.966$ PPM), dan Target ($C_p=1{,}33, C_{pk}=1{,}33, 63$ PPM). Latihan: tambahkan baris untuk $N(500, 2{,}67^2)$ ($C_p = 1{,}00$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyertakan perhitungan teoritis tanpa biaya perombakan mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Dituangkan penuh ke laporan akhir Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak membedakan pembulatan 2 desimal pada $C_{pk}$ dengan 4 desimal saat menghitung PPM.</p>
  <p><strong>Catatan:</strong> Hitung PPM memakai nilai $C_{pk}$ atau $z$ tak terbulat sebelum membulatkan untuk tampilan.</p>
</details>

<details>
  <summary><h3>E. Memeriksa parameternya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mewaspadai kesalahan akibat menganggap taksiran sampel $(\bar{x}, s)$ sebagai parameter pasti $(\mu, \sigma)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakpastian sampel ketika $n$ masih kecil.</li>
    <li>Perbedaan antara $\sigma$ dalam jangka pendek dan jangka panjang.</li>
    <li>Saran ukuran sampel minimal untuk pelaporan awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang ketidakpastian taksiran parameter mengecil sebanding dengan $1/\sqrt{n}$, sehingga sampel besar menghasilkan $C_{pk}$ yang lebih stabil (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat ukuran sampel $n$ di samping setiap angka $C_{pk}$ dan berikan catatan apakah data diambil dari satu shift atau lintas shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melaporkan $C_{pk} = 1{,}35$ dari hanya $10$ botol bisa menipu karena satu data ekstrem belum muncul. Kumpulkan minimal $n = 50$ hingga $100$ botol lintas waktu sebelum mengunci klaim kapabilitas. Latihan: jelaskan risiko bias jika sampel hanya diambil saat mesin baru diservis.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang kepercayaan eksak untuk $C_{pk}$ (distribusi non-sentral $t$) tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kerendahan hati statistik sebelum menyimpulkan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan mahal perombakan lini dari sampel terlalu kecil.</p>
  <p><strong>Catatan:</strong> Angka $C_{pk}$ yang baik selalu mencantumkan jumlah sampel dan rentang waktu pengambilannya.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus ketepatan pengisian botol</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh teknik buku ke dalam satu kajian kasus utuh: menilai ketepatan pengisian botol $500$ mL pada spesifikasi $[492, 508]$ mL.</p>

<details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum profil kasus pengisian botol, batas spesifikasi $[492, 508]$ mL, dan dua konfigurasi mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi resmi: target $T = 500$ mL, $LSL = 492$ mL, $USL = 508$ mL.</li>
    <li>Mesin A (lama): $\mu = 500{,}0$ mL, $\sigma = 4{,}0$ mL.</li>
    <li>Mesin B (baru belum dikalibrasi pusat): $\mu = 501{,}5$ mL, $\sigma = 3{,}5$ mL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang spesifikasi simetris berlebar $USL - LSL = 16$ mL dengan setengah toleransi $d = 8$ mL di kiri dan kanan target (Montgomery, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan kembali semua batas dan satuan, konfirmasi tidak ada pelanggaran domain ($500 \gg 3\sigma$), dan tetapkan model awal Normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selain Mesin A dan B, didefinisikan skenario pembanding Mesin C (Mesin B setelah dikalibrasi ulang ke pusat $500{,}0$ mL dengan $\sigma = 3{,}5$ mL) untuk mengukur manfaat murni kalibrasi. Latihan: tulis pernyataan masalah satu paragraf untuk laporan mutu.</p>
  <h4>Batas Cakupan</h4>
  <p>Data parameter merupakan skenario kajian terintegrasi berbasis model Normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kasus berjalan dari Bab 1, 2, 3, 7, 13, 16, dan 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah batas $LSL/USL$ tanpa persetujuan pelanggan untuk membuat angka tampak bagus.</p>
  <p><strong>Catatan:</strong> Pemisahan masalah <em>pusat</em> (kalibrasi) dan <em>variasi</em> (perawatan mesin) adalah inti kajian ini.</p>
</details>

<details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan seluruh perhitungan peluang cacat, lulus, PPM, $C_p$, dan $C_{pk}$ untuk Mesin A, B, dan C.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor $z_L, z_U$ dan peluang tiap ekor untuk ketiga mesin.</li>
    <li>Total cacat dalam persen dan PPM per $10.000$ botol.</li>
    <li>Perhitungan indeks kapabilitas $C_p$ dan $C_{pk}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Mesin C ($N(500, 3{,}5^2)$): $z_U = 8/3{,}5 = 2{,}2857$, sehingga $P(\text{luar}) = 2(1 - \Phi(2{,}2857)) = 0{,}0223$ ($22.272$ PPM) dan $C_p = C_{pk} = 0{,}7619$ (Devore, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan langkah terstandar yang sama pada ketiga mesin agar angka dapat dibandingkan langsung tanpa bias pembulatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan hitung: Mesin A ($45.500$ PPM, $C_p=C_{pk}=0{,}6667$); Mesin B ($34.966$ PPM, $C_p=0{,}7619, C_{pk}=0{,}6190$); Mesin C ($22.272$ PPM, $C_p=C_{pk}=0{,}7619$). Kalibrasi pusat saja memotong cacat Mesin B lebih dari sepertiga! Latihan: hitung penghematan botol per $100.000$ unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan estimasi biaya per mL isi berlebih (<em>overfill cost</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi kembali langkah hitung yang dilatih di Bab 3 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Mesin B lebih buruk dari Mesin A sebelum melihat total PPM.</p>
  <p><strong>Catatan:</strong> Hanya dengan memusatkan Mesin B ke $500{,}0$ mL, total cacat turun dari $350$ menjadi $223$ botol per $10.000$.</p>
</details>

<details>
  <summary><h3>C. Menyimpulkan bentuk sebaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah sasaran mutu dapat dicapai lewat kalibrasi saja atau butuh penurunan variasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan hasil Mesin C ($22.272$ PPM) terhadap target industri $C_{pk} \ge 1{,}33$.</li>
    <li>Menghitung $\sigma$ wajib ($\sigma = 2{,}00$ mL untuk $C_{pk}=1{,}33$; $\sigma = 2{,}67$ mL untuk $C_{pk}=1{,}00$).</li>
    <li>Menyimpulkan status Normal tetap cocok tetapi variasi masih terlalu besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target $C_p = 1{,}00$ mensyaratkan $\sigma \le 16/6 = 2{,}6667$ mL; target $C_p = 1{,}3333$ mensyaratkan $\sigma \le 16/8 = 2.0000$ mL (Walpole dkk., 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\sigma$ saat ini ($3{,}5$ mL) dengan target ($2{,}67$ dan $2{,}00$ mL) dalam persentase penurunan yang harus dikejar tim teknik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin C tetap memerlukan penurunan variasi sebesar $23{,}8\%$ untuk mencapai $C_p = 1{,}00$ dan $42{,}9\%$ untuk mencapai $C_p = 1{,}33$. Rekomendasi bertahap: segera kalibrasi pusat Mesin B, lalu jadwalkan perbaikan katup pengisi. Latihan: hitung ulang jika pelanggan melonggarkan toleransi ke $[490, 510]$ mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek finansial perbaikan katup pengisi dicatat sebagai bahan studi lanjut tim operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab penuh pertanyaan pokok sejak Bab 1 tentang fungsi praktis sebaran kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kalibrasi pusat lalu mengira pabrik sudah memenuhi standar mutu tinggi.</p>
  <p><strong>Catatan:</strong> Kalibrasi adalah solusi cepat jangka pendek; penurunan variasi adalah solusi permanen jangka panjang.</p>
</details>

<details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun struktur laporan teknis empat bagian yang siap dibaca manajer produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1 berisi Konteks, Spesifikasi $[492, 508]$ mL, dan Asumsi Normal.</li>
    <li>Bagian 2 memuat Tabel Perbandingan Mesin A, B, dan C beserta angka PPM dan $C_{pk}$.</li>
    <li>Bagian 3 dan 4 menyajikan Rekomendasi Bertahap serta Batasan Analisis (sampel dan keausan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan yang efektif memadukan angka presisi ($\text{PPM}, C_p, C_{pk}$) dengan terjemahan operasional (jumlah botol cacat per lot $10.000$ unit) (Hogg dkk., 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kalimat langsung tanpa jargon berlebihan, tempatkan tabel ringkas di tengah, dan tutup dengan satu tindakan segera yang terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kalimat pembuka rekomendasi: <em>Kalibrasi ulang Mesin B ke $500{,}0$ mL segera menurunkan potensi cacat dari $350$ menjadi $223$ botol per $10.000$ unit (hemat $36{,}3\%$); tahap berikutnya menargetkan $\sigma \le 2{,}67$ mL.</em> Latihan: tulis ringkasan eksekutif lima baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Format laporan merupakan templat ringkas 1–2 halaman untuk pembaca non-statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengadaptasi prinsip tabel ringkas dari Bab 11 dan Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk perhitungan panjang aljabar di halaman depan sehingga pembaca kehilangan inti keputusan.</p>
  <p><strong>Catatan:</strong> Mulailah laporan dengan temuan dan rekomendasi utama, lalu letakkan rincian hitung di lampiran.</p>
</details>

<details>
  <summary><h3>E. Mencatat nilai tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekam tabel induk hasil kajian kasus botol secara utuh untuk arsip dan audit mutu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris lengkap untuk Mesin A, Mesin B, Mesin C, dan Target $C_p = 1{,}33$.</li>
    <li>Kolom $\mu$, $\sigma$, $P(\text{bawah})$, $P(\text{atas})$, total PPM, $C_p$, dan $C_{pk}$.</li>
    <li>Verifikasi silang bahwa seluruh angka konsisten dengan perhitungan Bab 18.B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekam target akhir $N(500{,}0, 2{,}0^2)$: $P(\lt 492) = P(\gt 508) = 0{,}0000317$, total $63{,}3$ PPM, $C_p = C_{pk} = 1{,}3333$ (Casella &amp; Berger, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi seluruh angka dari baris pertama hingga terakhir dan cantumkan tanggal analisis serta batas cakupan buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Arsip akhir memuat empat baris lengkap dari $45.500$ PPM (Mesin A) hingga $63{,}3$ PPM (Target $\sigma=2{,}0$ mL). Latihan: gunakan templat tabel ini untuk menganalisis satu proses pengukuran nyata di sekitar Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsip hanya mencakup satu variabel volume pengisian tanpa analisis multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab <em>Sebaran Kontinu sebagai Alat Inferensi</em> sebelum lanjut ke Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pencatatan tanggal, ukuran sampel, dan batas spesifikasi di kepala tabel arsip.</p>
  <p><strong>Catatan:</strong> Tabel arsip yang lengkap memungkinkan pembandingan kinerja mesin secara jujur dari bulan ke bulan.</p>
</details>

</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (2nd ed.). Duxbury.</li>
  <li>Devore, J. L. (2016). <em>Probability and Statistics for Engineering and the Sciences</em> (9th ed.). Cengage Learning.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson.</li>
  <li>Montgomery, D. C. (2019). <em>Introduction to Statistical Quality Control</em> (8th ed.). Wiley.</li>
  <li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2017). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (9th ed.). Pearson.</li>
</ul>
