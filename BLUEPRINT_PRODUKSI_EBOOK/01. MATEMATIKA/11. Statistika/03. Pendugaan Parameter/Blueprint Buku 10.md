<h1>Pendugaan Titik: Metode Momen dan Maksimum Likelihood</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> pendugaan titik dengan metode momen dan maksimum likelihood untuk rerata, proporsi, dan varians. Kualitas serta sifat penduga menjadi milik Buku 11, selang kepercayaan menjadi milik Buku 12–13.</p>

<details>
<summary><h2>Bab 1: Gagasan Pendugaan Titik dan Kerangka Sampel Acak</h2></summary>

<p><strong>Catatan:</strong> Membedakan parameter dan statistik, penduga dan dugaan, ruang parameter, asumsi i.i.d., tiga target utama, serta batas cakupan seri Statistika.</p>

  <details>
  <summary><h3>A. Perbedaan parameter populasi dan statistik sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan besaran tetap yang tidak diketahui pada populasi (parameter) dari besaran yang dihitung dari data sampel (statistik).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik parameter: tetap, tidak acak, tidak teramati secara langsung (mis. $\mu, p, \sigma^2$).</li>
    <li>Karakteristik statistik: fungsi terukur dari sampel acak $(X_1,\dots,X_n)$, bersifat peubah acak.</li>
    <li>Pasangan padanan utama: $(\mu, \bar{X})$, $(p, \hat{p})$, dan $(\sigma^2, S^2)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Parameter</strong> $\theta$ adalah besaran numerik tetap yang mencirikan distribusi populasi, sedangkan <strong>statistik</strong> $T(X_1,\dots,X_n)$ adalah fungsi terukur dari sampel acak yang tidak bergantung pada parameter tak diketahui (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi apakah nilai berasal dari seluruh populasi (parameter) atau sebagian amatan teramati (statistik).</li>
    <li>Tulis notasi huruf Yunani ($\mu, \sigma^2, \lambda, \theta$) untuk parameter dan huruf Latin atau bertopi ($\bar{X}, S^2, \hat{\theta}$) untuk statistik.</li>
    <li>Periksa bahwa rumus statistik tidak memuat parameter yang belum diketahui.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari $n=50$ mahasiswa diperoleh rerata nilai $\bar{x}=78{,}4$; nilai $78{,}4$ adalah statistik sampel, sedangkan rerata sejati seluruh mahasiswa $\mu$ adalah parameter populasi.</li>
    <li>Latihan: dari $200$ lampu yang diuji, $14$ lampu padam sebelum $1000$ jam sehingga $\hat{p}=0{,}07$; apakah $0{,}07$ parameter atau statistik? (jawaban: statistik sampel, karena dihitung dari sampel $200$ lampu untuk menduga proporsi populasi $p$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi kualitas statistik seperti takbias atau varians minimum yang menjadi milik Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Meletakkan pembedaan notasi dasar sebelum mendefinisikan penduga titik di Subbab 1B (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\mu=78{,}4$ untuk rerata sampel, padahal seharusnya $\bar{x}=78{,}4$.</li>
    <li>Memasukkan parameter tak diketahui ke dalam definisi statistik sampel.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Penduga titik (estimator) versus nilai dugaan (estimate)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penduga sebagai aturan acak sebelum data dikumpulkan dan nilai dugaan sebagai bilangan realisasi setelah data diamati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Penduga</strong> (<em>estimator</em>): peubah acak $\hat{\theta}=T(X_1,\dots,X_n)$.</li>
    <li><strong>Dugaan</strong> (<em>estimate</em>): bilangan tunggal $\hat{\theta}_{\mathrm{obs}}=T(x_1,\dots,x_n)$.</li>
    <li>Peran huruf besar ($X_i$) untuk peubah acak dan huruf kecil ($x_i$) untuk realisasi angka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Penduga titik</strong> adalah statistik $W(X_1,\dots,X_n)$ yang digunakan untuk menghampiri parameter $\theta$, sedangkan <strong>dugaan titik</strong> adalah nilai numerik $W(x_1,\dots,x_n)$ yang diperoleh dari sampel teramati (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan aturan hitung sebagai fungsi dari peubah acak $X_1,\dots,X_n$.</li>
    <li>Substitusikan realisasi data $x_1,\dots,x_n$ setelah percobaan selesai.</li>
    <li>Laporkan dugaan titik lengkap dengan satuan besaran yang sama seperti parameter.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: aturan $\bar{X}=\frac{1}{n}\sum_{i=1}^n X_i$ adalah penduga titik bagi $\mu$; untuk data $\{4, 6, 8\}$, nilai $\bar{x}=6$ adalah dugaan titiknya.</li>
    <li>Latihan: untuk sampel acak Bernoulli $(X_1,\dots,X_{10})$ dengan jumlah sukses teramati $\sum x_i = 7$, sebutkan penduga dan dugaan titik bagi $p$! (jawaban: penduganya adalah $\hat{p}=\frac{1}{10}\sum_{i=1}^{10} X_i$, dan dugaannya adalah $0{,}7$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi sampling dari penduga titik secara mendalam (milik Buku 08–09) maupun MSE (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan huruf besar/kecil yang dipakai konsisten sepanjang Bab 2–18 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap dugaan titik $0{,}7$ memiliki varians atau sebaran probabilitas (yang punya sebaran adalah penduga acaknya, bukan angkanya).</li>
    <li>Mencampuradukkan notasi $\hat{\theta}$ sebagai rumus dan sebagai angka dalam satu kalimat tanpa kejelasan konteks.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Ruang parameter $\Theta$ dan dukungan distribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ruang parameter $\Theta$ yang sah serta dukungan (support) sampel untuk model parametrik baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh ruang parameter: $p\in[0,1]$ atau $(0,1)$, $\lambda&gt;0$, $\mu\in\mathbb{R}$, $\sigma^2&gt;0$, $\theta&gt;0$.</li>
    <li>Definisi dukungan distribusi $\mathcal{X}=\{x: f(x\mid\theta)&gt;0\}$.</li>
    <li>Pembedaan dukungan tetap (Normal, Poisson) dari dukungan bergantung parameter (Seragam $[0,\theta]$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Ruang parameter</strong> $\Theta$ adalah himpunan seluruh nilai parameter $\theta$ yang mungkin dalam model parametrik $\{f(x;\theta):\theta\in\Theta\}$, sedangkan <strong>dukungan</strong> adalah himpunan nilai $x$ dengan nilai kepadatan atau massa positif (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan seluruh kendala fisik dan matematis parameter (mis. peluang wajib di $[0,1]$, varians wajib positif).</li>
    <li>Tentukan daerah $x$ tempat $f(x;\theta)&gt;0$ menggunakan fungsi indikator $\mathbf{1}(x\in\mathcal{X})$.</li>
    <li>Periksa apakah batas dukungan memuat $\theta$ karena hal itu menentukan validitas metode kalkulus di Bab 6 dan Bab 11.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\mathrm{Eksponensial}(\lambda)$ dengan $f(x;\lambda)=\lambda e^{-\lambda x}\mathbf{1}(x&gt;0)$, ruang parameternya $\Theta=(0,\infty)$ dan dukungannya $(0,\infty)$.</li>
    <li>Latihan: tentukan ruang parameter $\Theta$ dan dukungan bagi model $\mathrm{Seragam}(0,\theta)$! (jawaban: ruang parameter $\Theta=(0,\infty)$ dan dukungan $\mathcal{X}=(0,\theta)$ yang bergantung pada $\theta$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang parameter nonparametrik berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat validitas saat menyelesaikan persamaan momen dan mencari maksimum likelihood di Bab 3–11 (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerima nilai dugaan $\hat{\theta}$ yang berada di luar $\Theta$ (mis. $\hat{p}=1{,}2$ atau $\hat{\sigma}^2=-0{,}5$).</li>
    <li>Lupa menuliskan fungsi indikator $\mathbf{1}(0\le x\le\theta)$ sehingga turunan diterapkan secara keliru pada Bab 11.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Model parametrik dan asumsi sampel acak i.i.d.</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan asumsi bebas dan berdistribusi identik (i.i.d.) beserta bentuk kepadatan bersama sampel acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti i.i.d.: setiap $X_i$ memiliki distribusi yang sama $f(x;\theta)$ dan saling bebas.</li>
    <li>Faktorisasi kepadatan bersama: $f(x_1,\dots,x_n;\theta)=\prod_{i=1}^n f(x_i;\theta)$.</li>
    <li>Contoh pelanggaran i.i.d. dalam praktik: sampel berpasangan, deret waktu berkorelasi, atau pencuplikan tanpa pengembalian dari populasi kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sampel acak berukuran $n$ dari model parametrik $f(x;\theta)$ memenuhi asumsi <strong>independen dan berdistribusi identik (i.i.d.)</strong> sehingga fungsi massa/kepadatan bersama terfaktorisasi menjadi $f(\mathbf{x};\theta)=\prod_{i=1}^{n} f(x_i;\theta)$ (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah setiap amatan diambil dengan mekanisme yang sama (identik).</li>
    <li>Periksa apakah hasil satu amatan tidak memengaruhi amatan lain (independen).</li>
    <li>Kalikan seluruh $f(x_i;\theta)$ menjadi produk bersama sebagai titik awal konstruksi likelihood.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $n=3$ amatan i.i.d. $\mathrm{Bernoulli}(p)$ dengan data $(1,0,1)$, peluang bersamanya adalah $p(1-p)p=p^2(1-p)$.</li>
    <li>Latihan: mengapa suhu harian kota selama $30$ hari berurutan umumnya melanggar asumsi i.i.d.? (jawaban: karena suhu hari ini berkorelasi dengan suhu kemarin sehingga melanggar kebebasan, dan dapat memiliki tren musiman).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan dependensi deret waktu maupun pencuplikan kompleks berstrata.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi rumus fungsi likelihood pada Bab 5 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan kepadatan marginal secara otomatis pada data yang sebenarnya saling berkorelasi.</li>
    <li>Menganggap ukuran sampel besar otomatis memulihkan bias akibat data yang tidak identik.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Tiga target utama pendugaan: rerata, proporsi, dan varians</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga besaran target utama buku ini (rerata $\mu$, proporsi $p$, varians $\sigma^2$) ke keluarga distribusi standarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rerata $\mu$: muncul pada Normal, Poisson ($\lambda=\mu$), Eksponensial ($1/\lambda$ atau $\beta$).</li>
    <li>Proporsi $p$: muncul pada Bernoulli, Binomial, Geometrik, Multinomial.</li>
    <li>Varians $\sigma^2$: muncul pada Normal, Gamma, serta hubungan $\sigma^2=p(1-p)$ pada Bernoulli.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus pendugaan titik dalam buku ini mencakup tiga parameter sentral statistika terapan: <strong>rerata</strong> $\mu=\mathbb{E}[X]$, <strong>proporsi</strong> $p=P(A)$, dan <strong>varians</strong> $\sigma^2=\mathrm{Var}(X)$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi tipe data: cacah biner (proporsi), cacah kejadian (laju/rerata), atau data kontinu (rerata dan varians).</li>
    <li>Pilih keluarga distribusi parametrik yang sesuai dengan tipe data dan dukungannya.</li>
    <li>Tentukan apakah metode momen atau maksimum likelihood yang paling sesuai untuk parameter tersebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: tinggi badan orang dewasa dimodelkan Normal$(\mu,\sigma^2)$ dengan dua target sekaligus yaitu rerata $\mu$ dan varians $\sigma^2$.</li>
    <li>Latihan: pada data jumlah panggilan masuk per jam ke pusat layanan, parameter utama apakah yang diduga? (jawaban: laju atau rerata panggilan per jam $\lambda$ dalam model Poisson).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendugaan koefisien regresi multivariat atau matriks kovariansi dimensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta benang merah yang diuji ulang pada perbandingan terpadu Bab 16 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan model Bernoulli untuk data cacah yang bisa bernilai lebih dari $1$.</li>
    <li>Tertukar antara parameter laju $\lambda$ dan rerata $\mu=1/\lambda$ pada distribusi Eksponensial.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Notasi buku dan batas cakupan terhadap Buku 11–13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batasan konstruksi penduga titik (Buku 10) versus evaluasi sifat penduga (Buku 11) dan selang kepercayaan (Buku 12–13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus Buku 10: bagaimana <em>membangun dan menghitung</em> penduga titik via MoM dan MLE.</li>
    <li>Ruang Buku 11: bias, varians, MSE, konsistensi, kecukupan, dan batas Cramér-Rao.</li>
    <li>Ruang Buku 12–13: selang kepercayaan parameter tunggal dan dua populasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 10 membatasi kajian pada konstruksi dan perhitungan <strong>penduga titik</strong> menggunakan metode momen dan maksimum likelihood; evaluasi kualitas penduga berada di Buku 11 dan pendugaan selang berada di Buku 12–13 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan setiap penurunan berhenti pada rumus $\hat{\theta}$ yang valid di dalam $\Theta$ beserta nilai numeriknya.</li>
    <li>Gunakan catatan batas cakupan secara disiplin bila muncul istilah seperti 'takbias' atau 'pembagi $n-1$'.</li>
    <li>Simpan pertanyaan ketepatan atau margin galat untuk Buku 11–13.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Bab 9, kita menurunkan $\hat{\sigma}^2_{\mathrm{MLE}}=\frac{1}{n}\sum (X_i-\bar{X})^2$ dan membandingkan pembaginya dengan $n-1$, tanpa membuktikan teorema Rao-Blackwell.</li>
    <li>Latihan: buku manakah yang membahas batas bawah varians Cramér-Rao dan selang kepercayaan $95\%$? (jawaban: kualitas/sifat penduga di Buku 11, dan selang kepercayaan di Buku 12–13).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis formal (nilai-$p$, kuasa uji) maupun inferensi Bayesian penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi alur seri Statistika dari pendugaan titik menuju evaluasi dan interval (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menuntut sebuah penduga titik untuk langsung melaporkan 'tingkat kepercayaan $95\%$'.</li>
    <li>Mencampuradukkan prosedur derivasi MLE dengan pembuktian asimtotik lengkap efisiensi Fisher.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 2: Momen Populasi dan Momen Sampel</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan momen asal dan momen pusat populasi maupun sampel, hubungan varians dengan momen kedua, intuisi hukum bilangan besar, dan ekuivalensi aljabar sistem momen.</p>

  <details>
  <summary><h3>A. Momen asal populasi ($\mu'_k$) dan ekspektasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen ke-$k$ terhadap titik asal untuk distribusi diskret maupun kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\mu'_k(\theta)=\mathbb{E}_\theta[X^k]$ untuk $k=1,2,3,\dots$.</li>
    <li>Momen pertama $\mu'_1=\mathbb{E}[X]=\mu$ (rerata populasi).</li>
    <li>Syarat eksistensi momen: $\mathbb{E}[|X|^k]&lt;\infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Momen populasi ke-$k$ terhadap titik asal</strong> didefinisikan sebagai $\mu'_k(\theta)=\mathbb{E}_\theta[X^k]$, yaitu $\sum_x x^k p(x;\theta)$ untuk peubah diskret atau $\int_{-\infty}^{\infty} x^k f(x;\theta)\,dx$ untuk peubah kontinu, asalkan $\mathbb{E}_\theta[|X|^k]&lt;\infty$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis rumus ekspektasi $\mathbb{E}[X^k]$ sesuai sifat diskret atau kontinu model.</li>
    <li>Evaluasi jumlah atau integral terhadap seluruh dukungan distribusi.</li>
    <li>Periksa apakah hasil merupakan fungsi eksplisit dari parameter $\theta$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $X\sim\mathrm{Eksponensial}(\lambda)$ dengan $f(x)=\lambda e^{-\lambda x}$ ($x&gt;0$), diperoleh $\mu'_1=1/\lambda$ dan $\mu'_2=2/\lambda^2$.</li>
    <li>Latihan: hitung $\mu'_1$ dan $\mu'_2$ bagi $X\sim\mathrm{Seragam}(0,\theta)$! (jawaban: $\mu'_1=\theta/2$ dan $\mu'_2=\int_0^\theta (x^2/\theta)\,dx=\theta^2/3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pembangkit momen (MGF) secara menyeluruh (milik Probabilitas).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sisi populasi yang akan disamakan dengan momen sampel pada metode momen di Bab 3–4 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap setiap distribusi pasti memiliki momen (misalnya distribusi Cauchy tidak memiliki $\mu'_1$).</li>
    <li>Salah menukar parameter laju $\lambda$ dan skala $\beta$ pada $\mu'_1$ Eksponensial.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Momen pusat populasi ($\mu_k$) dan varians</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen pusat ke-$k$ dan menghubungkannya dengan momen asal melalui identitas $\sigma^2=\mu'_2-(\mu'_1)^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\mu_k(\theta)=\mathbb{E}_\theta[(X-\mu)^k]$.</li>
    <li>Momen pusat pertama selalu $\mu_1=0$, momen pusat kedua adalah varians $\mu_2=\sigma^2$.</li>
    <li>Identitas aljabar penting: $\mu_2 = \mu'_2 - (\mu'_1)^2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Momen pusat populasi ke-$k$</strong> adalah $\mu_k(\theta)=\mathbb{E}_\theta[(X-\mu)^k]$; untuk $k=2$, $\mu_2=\mathrm{Var}(X)=\sigma^2$ memenuhi hubungan $\sigma^2=\mu'_2-(\mu'_1)^2$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $\mu'_1$ dan $\mu'_2$ terlebih dahulu jika lebih mudah daripada mengintegralkan $(x-\mu)^2$.</li>
    <li>Substitusikan ke rumus $\mu_2 = \mu'_2 - (\mu'_1)^2$.</li>
    <li>Pastikan hasil selalu non-negatif untuk semua nilai parameter dalam $\Theta$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $X\sim\mathrm{Seragam}(0,\theta)$, $\mu_2=\frac{\theta^2}{3}-\left(\frac{\theta}{2}\right)^2=\frac{\theta^2}{12}$.</li>
    <li>Latihan: untuk $X\sim\mathrm{Bernoulli}(p)$ dengan $\mu'_1=p$ dan $\mu'_2=p$, hitung momen pusat kedua $\mu_2$! (jawaban: $\mu_2=p-p^2=p(1-p)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kemencengan (skewness $\mu_3/\sigma^3$) dan kurtosis ($\mu_4/\sigma^4$) secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan penyamaan rerata dan varians secara lebih ringkas pada metode momen dua parameter di Bab 4 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengkuadratkan $\mu'_1$ saat menggunakan rumus $\mu_2=\mu'_2-(\mu'_1)^2$.</li>
    <li>Mendapat nilai varians negatif akibat kesalahan tanda aljabar.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Momen sampel ($m'_k$ dan $m_k$) dari data teramati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen asal sampel dan momen pusat sampel secara eksak dari data berukuran $n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen asal sampel: $m'_k = \frac{1}{n}\sum_{i=1}^{n} X_i^k$.</li>
    <li>Momen pusat sampel: $m_k = \frac{1}{n}\sum_{i=1}^{n} (X_i-\bar{X})^k$.</li>
    <li>Hubungan praktis: $m_2 = \frac{1}{n}\sum_{i=1}^{n} X_i^2 - \bar{X}^2 = m'_2 - (m'_1)^2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak $(X_1,\dots,X_n)$, <strong>momen sampel ke-$k$ terhadap titik asal</strong> adalah $m'_k=\frac{1}{n}\sum_{i=1}^{n} X_i^k$, sedangkan <strong>momen pusat sampel ke-$k$</strong> adalah $m_k=\frac{1}{n}\sum_{i=1}^{n}(X_i-\bar{X})^k$ (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $m'_1=\bar{X}=\frac{1}{n}\sum X_i$.</li>
    <li>Hitung $m'_2=\frac{1}{n}\sum X_i^2$ dengan mengkuadratkan tiap data terlebih dahulu sebelum dijumlahkan.</li>
    <li>Hitung $m_2=m'_2-\bar{X}^2$ (perhatikan pembaginya adalah $n$, bukan $n-1$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk data $\{2,4,6,8\}$, diperoleh $m'_1=5$, $m'_2=(4+16+36+64)/4=30$, dan $m_2=30-25=5$.</li>
    <li>Latihan: untuk data $\{1,3,5\}$, hitung $m'_1$, $m'_2$, dan $m_2$! (jawaban: $m'_1=3$, $m'_2=(1+9+25)/3=35/3$, dan $m_2=35/3-9=8/3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas momen sampel terkoreksi takbias (pembagi $n-1$) sebagai topik evaluasi Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan besaran sisi data yang disamakan dengan momen populasi pada Bab 3–4 (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan $(\sum X_i)^2$ dengan $\sum X_i^2$.</li>
    <li>Memakai pembagi $n-1$ secara otomatis pada definisi momen pusat sampel $m_2$ padahal metode momen murni memakai $n$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Intuisi hukum bilangan besar di balik penyamaan momen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa menyamakan momen populasi dengan momen sampel menghasilkan penduga yang masuk akal saat $n$ besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi dalam peluang: $m'_k = \frac{1}{n}\sum X_i^k \xrightarrow{P} \mathbb{E}[X^k] = \mu'_k$.</li>
    <li>Prinsip plug-in: ganti momen populasi yang tak diketahui dengan padanan empiris sampelnya.</li>
    <li>Konsekuensi untuk sampel kecil: momen sampel bisa menyimpang cukup jauh dari momen populasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan hukum bilangan besar lemah, momen sampel $m'_k$ mendekati momen populasi $\mu'_k(\theta)$ seiring membesarnya ukuran sampel $n$; hal inilah yang mendasari <strong>prinsip penyamaan momen</strong> (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Nyatakan parameter $\theta$ sebagai fungsi dari momen populasi $\theta=h(\mu'_1,\dots,\mu'_p)$.</li>
    <li>Ganti setiap $\mu'_k$ dengan momen sampel $m'_k$ untuk memperoleh $\hat{\theta}_{\mathrm{MoM}}=h(m'_1,\dots,m'_p)$.</li>
    <li>Amati bahwa makin besar $n$, makin rapat sebaran $m'_k$ di sekitar $\mu'_k$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: karena $\mathbb{E}[X]=\mu$ dan $\bar{X}\xrightarrow{P}\mu$, mengganti $\mu$ dengan $\bar{X}$ merupakan dugaan titik alami bagi rerata populasi.</li>
    <li>Latihan: bila distribusi populasi tidak memiliki momen pertama (seperti Cauchy), apakah prinsip penyamaan momen berlaku? (jawaban: tidak, karena $\mu'_1$ tidak ada sehingga $\bar{X}$ tidak konvergen ke parameter pusat).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal konsistensi penduga momen (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi dasar konseptual bagi seluruh algoritma metode momen di Bab 3 dan Bab 4 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira penyamaan momen selalu menghasilkan penduga terbaik untuk semua ukuran sampel.</li>
    <li>Melupakan syarat eksistensi momen $\mathbb{E}[|X|^k]&lt;\infty$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Perbandingan singkat momen asal dan momen pusat dalam pemecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara sistem momen asal $(\mu'_1,\mu'_2)=(m'_1,m'_2)$ atau sistem momen pusat $(\mu'_1,\mu_2)=(m'_1,m_2)$ agar aljabar lebih ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan solusi: karena $m_2=m'_2-(m'_1)^2$ dan $\mu_2=\mu'_2-(\mu'_1)^2$, kedua sistem selalu memberi solusi yang identik.</li>
    <li>Untuk distribusi lokasi-skala seperti Normal dan Seragam $[a,b]$, memakai $\mu_2=m_2$ jauh lebih cepat.</li>
    <li>Untuk distribusi seperti Beta atau Gamma, kedua bentuk sama-sama mudah diselesaikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyamakan $(\mu'_1,\mu'_2)=(m'_1,m'_2)$ bersifat <strong>ekuivalen secara aljabar</strong> dengan menyamakan $(\mu'_1,\mu_2)=(m'_1,m_2)$, sehingga pengguna bebas memilih bentuk yang paling menyederhanakan eliminasi parameter (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis kedua persamaan momen populasi.</li>
    <li>Jika salah satu parameter hanya bergantung pada varians (mis. $\sigma^2$ atau $b-a$), gunakan $\mu_2=m_2$.</li>
    <li>Substitusikan kembali untuk memperoleh parameter sisanya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Normal$(\mu,\sigma^2)$, persamaan $\mu_2=\sigma^2=m_2$ langsung memberi $\hat{\sigma}^2_{\mathrm{MoM}}=m_2$ dalam satu baris.</li>
    <li>Latihan: apakah mengganti sistem $(\mu'_1,\mu'_2)=(m'_1,m'_2)$ dengan $(\mu'_1,\mu_2)=(m'_1,m_2)$ pernah menghasilkan jawaban dugaan berbeda? (jawaban: tidak, keduanya selalu menghasilkan nilai dugaan identik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode momen tergeneralisasi (GMM) dengan jumlah momen lebih banyak daripada parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoptimalkan perhitungan praktis untuk Bab 3 dan Bab 4 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap momen pusat memberi solusi berbeda daripada momen asal.</li>
    <li>Lupa bahwa $\mu_2=m_2$ tetap menggunakan pembagi $n$ pada $m_2$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 3: Metode Momen untuk Satu Parameter</h2></summary>

<p><strong>Catatan:</strong> Menerapkan algoritma metode momen satu parameter pada Bernoulli/Binomial, Poisson, Eksponensial, Geometrik, dan Seragam [0, theta] beserta kasus cacat dukungan.</p>

  <details>
  <summary><h3>A. Algoritma metode momen untuk satu parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan langkah sistematis metode momen (MoM) untuk menduga satu parameter tak diketahui $\theta$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: hitung $\mu'_1(\theta)=\mathbb{E}_\theta[X]$.</li>
    <li>Langkah 2: samakan $\mu'_1(\theta)=m'_1=\bar{X}$.</li>
    <li>Langkah 3: selesaikan persamaan untuk $\theta$ dan cek apakah $\hat{\theta}_{\mathrm{MoM}}\in\Theta$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model berparameter tunggal $\theta$, <strong>penduga metode momen</strong> $\hat{\theta}_{\mathrm{MoM}}$ diperoleh dengan menyelesaikan persamaan $\mathbb{E}_\theta[X]=\bar{X}$; jika $\mu'_1$ tidak memuat $\theta$ (seperti distribusi simetris berpusat nol), gunakan momen kedua $\mu'_2(\theta)=m'_2$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis rumus ekspektasi pertama $\mu'_1(\theta)$ sebagai fungsi dari $\theta$.</li>
    <li>Samakan $\mu'_1(\theta)=\bar{X}$ dan isolasi $\theta$.</li>
    <li>Periksa bahwa solusi berada di dalam ruang parameter $\Theta$ (bila tidak, catat kegagalan momen pertama atau evaluasi kasus batas).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $f(x;\theta)=\theta x^{\theta-1}$ ($0&lt;x&lt;1$, $\theta&gt;0$), $\mu'_1=\frac{\theta}{\theta+1}=\bar{X}$ menghasilkan $\hat{\theta}_{\mathrm{MoM}}=\frac{\bar{X}}{1-\bar{X}}$.</li>
    <li>Latihan: pada model tersebut, jika $\bar{x}=0{,}75$, hitung dugaan titik $\hat{\theta}_{\mathrm{MoM}}$! (jawaban: $\frac{0{,}75}{1-0{,}75}=3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat asimtotik varians penduga momen (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada distribusi Bernoulli, Poisson, Eksponensial, Geometrik, dan Seragam di Subbab 3B–E (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa berpindah ke $\mu'_2=m'_2$ saat $\mu'_1$ tidak mengandung $\theta$ (mis. $\mathrm{Normal}(0,\sigma^2)$).</li>
    <li>Lupa memeriksa apakah $\hat{\theta}_{\mathrm{MoM}}$ berada di dalam $\Theta$ (mis. $\bar{x}&gt;0$ agar $\hat{\theta}&gt;0$).</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Metode momen untuk proporsi: Bernoulli dan Binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan penduga metode momen proporsi sukses $p$ pada model Bernoulli dan Binomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bernoulli$(p)$: $\mathbb{E}[X]=p=\bar{X}\implies \hat{p}_{\mathrm{MoM}}=\bar{X}$.</li>
    <li>Binomial$(m,p)$ dengan $m$ diketahui: $\mathbb{E}[X]=mp=\bar{X}\implies \hat{p}_{\mathrm{MoM}}=\bar{X}/m$.</li>
    <li>Interpretasi alami: proporsi kejadian sukses yang teramati di sampel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak $X_1,\dots,X_n\sim\mathrm{Bernoulli}(p)$, penduga metode momen bagi proporsi adalah $\hat{p}_{\mathrm{MoM}}=\bar{X}=\frac{1}{n}\sum_{i=1}^n X_i$; untuk $X_i\sim\mathrm{Binomial}(m,p)$ dengan $m$ diketahui, $\hat{p}_{\mathrm{MoM}}=\frac{\bar{X}}{m}$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung rerata sampel $\bar{x}$ dari data biner atau data cacah sukses.</li>
    <li>Untuk Bernoulli ($m=1$), langsung tetapkan $\hat{p}=\bar{x}$; untuk Binomial($m,p$), bagi dengan $m$.</li>
    <li>Pastikan nilai $\hat{p}\in[0,1]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: $n=5$ batch masing-masing berukuran $m=20$ menghasilkan cacah cacat $\{2,1,3,0,4\}$ dengan $\bar{x}=2$, maka $\hat{p}_{\mathrm{MoM}}=2/20=0{,}10$.</li>
    <li>Latihan: dari survei $n=120$ responden biner diperoleh $48$ menjawab 'ya'; hitung $\hat{p}_{\mathrm{MoM}}$! (jawaban: $48/120=0{,}40$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus dua parameter Binomial$(m,p)$ dengan $m$ tak diketahui secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Nantinya pada Bab 7 terlihat bahwa $\hat{p}_{\mathrm{MoM}}$ tepat sama dengan $\hat{p}_{\mathrm{MLE}}$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa membagi $\bar{X}$ dengan jumlah percobaan $m$ pada model Binomial.</li>
    <li>Salah memakai $m$ sebagai ukuran sampel $n$ dalam penyebut $\bar{X}$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Metode momen untuk laju Poisson dan Eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan penduga metode momen untuk parameter laju $\lambda$ pada Poisson dan parameter laju/skala pada Eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poisson$(\lambda)$: $\mathbb{E}[X]=\lambda=\bar{X}\implies \hat{\lambda}_{\mathrm{MoM}}=\bar{X}$.</li>
    <li>Eksponensial laju $(\lambda)$: $\mathbb{E}[X]=1/\lambda=\bar{X}\implies \hat{\lambda}_{\mathrm{MoM}}=1/\bar{X}$.</li>
    <li>Eksponensial skala $(\beta)$: $\mathbb{E}[X]=\beta=\bar{X}\implies \hat{\beta}_{\mathrm{MoM}}=\bar{X}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X_i\sim\mathrm{Poisson}(\lambda)$ berlaku $\hat{\lambda}_{\mathrm{MoM}}=\bar{X}$; sedangkan untuk $X_i\sim\mathrm{Eksponensial}$ dengan kepadatan $\lambda e^{-\lambda x}$ berlaku $\hat{\lambda}_{\mathrm{MoM}}=1/\bar{X}$ (atau $\hat{\beta}_{\mathrm{MoM}}=\bar{X}$ bila diparameterisasi dengan skala $\beta=1/\lambda$) (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan konvensi parameterisasi Eksponensial (laju $\lambda$ atau skala $\beta$) tertulis jelas di awal soal.</li>
    <li>Hitung rerata sampel $\bar{x}$.</li>
    <li>Untuk Poisson atau skala Eksponensial gunakan $\bar{x}$; untuk laju Eksponensial gunakan kebalikannya $1/\bar{x}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: waktu antar-kedatangan $4$ pelanggan (menit) adalah $\{3,5,4,8\}$ dengan $\bar{x}=5$ menit, sehingga $\hat{\beta}_{\mathrm{MoM}}=5$ menit dan $\hat{\lambda}_{\mathrm{MoM}}=1/5=0{,}2$ pelanggan/menit.</li>
    <li>Latihan: dalam $10$ selang waktu satu jam tercatat total $34$ pesan masuk (model Poisson); berapakah $\hat{\lambda}_{\mathrm{MoM}}$? (jawaban: $34/10=3{,}4$ pesan/jam).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kecocokan distribusi Poisson terhadap data.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesamaan hasil MoM dan MLE untuk Poisson serta Eksponensial (dibahas ulang di Bab 8 dan 10) (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\hat{\lambda}=\bar{x}$ pada Eksponensial padahal rumus kepadatannya memakai laju $\lambda e^{-\lambda x}$.</li>
    <li>Melupakan satuan kebalikan pada laju $\hat{\lambda}$ (mis. per menit vs. menit).</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Metode momen untuk distribusi Geometrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua konvensi distribusi Geometrik dan menurunkan penduga metode momen bagi $p$ pada keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi 1 (jumlah percobaan hingga sukses pertama, $x\in\{1,2,\dots\}$): $\mathbb{E}[X]=1/p\implies \hat{p}_{\mathrm{MoM}}=1/\bar{X}$.</li>
    <li>Konvensi 2 (jumlah gagal sebelum sukses pertama, $x\in\{0,1,2,\dots\}$): $\mathbb{E}[X]=(1-p)/p\implies \hat{p}_{\mathrm{MoM}}=1/(\bar{X}+1)$.</li>
    <li>Konsistensi ruang parameter: kedua rumus selalu menjamin $\hat{p}_{\mathrm{MoM}}\in(0,1]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk distribusi <strong>Geometrik</strong>, bila $X\in\{1,2,\dots\}$ menghitung total percobaan hingga sukses pertama maka $\hat{p}_{\mathrm{MoM}}=\frac{1}{\bar{X}}$; bila $Y=X-1\in\{0,1,\dots\}$ menghitung kegagalan sebelum sukses pertama maka $\hat{p}_{\mathrm{MoM}}=\frac{1}{\bar{Y}+1}$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa dukungan data: apakah nilai terkecil yang mungkin adalah $1$ atau $0$.</li>
    <li>Pilih rumus ekspektasi yang tepat ($1/p$ atau $(1-p)/p$).</li>
    <li>Selesaikan untuk $p$ dan substitusikan $\bar{x}$ atau $\bar{y}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila jumlah lemparan koin hingga muncul angka pertama adalah $\{2,4,3,3\}$ ($\bar{x}=3$, dukungan mulai $1$), maka $\hat{p}_{\mathrm{MoM}}=1/3$.</li>
    <li>Latihan: pada data jumlah gagal sebelum sukses pertama $\{1,3,2,2\}$ ($\bar{y}=2$), hitung $\hat{p}_{\mathrm{MoM}}$! (jawaban: $\frac{1}{2+1}=1/3$, tepat sama dengan contoh sebelumnya).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kebaikan suai Geometrik terhadap data cacah waktu tunggu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan langsung bagi penurunan MLE Geometrik pada Bab 7C (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai rumus $1/\bar{X}$ pada data yang dimulai dari $0$ (bisa menyebabkan pembagian dengan nol bila semua amatan $0$).</li>
    <li>Tidak menyebutkan konvensi dukungan Geometrik saat melaporkan hasil.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Metode momen untuk Seragam $[0,\theta]$ dan gejala melampaui batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\hat{\theta}_{\mathrm{MoM}}=2\bar{X}$ dan mengenali kelemahan ketika nilai dugaan ternyata lebih kecil daripada amatan maksimum $x_{(n)}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspektasi: $\mathbb{E}[X]=\theta/2=\bar{X}\implies \hat{\theta}_{\mathrm{MoM}}=2\bar{X}$.</li>
    <li>Gejala cacat praktis: mungkin terjadi $2\bar{x}&lt;x_{(n)}$ pada data menceng kanan.</li>
    <li>Kontras awal dengan MLE $\hat{\theta}_{\mathrm{MLE}}=X_{(n)}$ (Bab 11).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak $X_1,\dots,X_n\sim\mathrm{Seragam}(0,\theta)$, penduga metode momennya adalah $\hat{\theta}_{\mathrm{MoM}}=2\bar{X}$; namun penduga ini dapat bernilai <strong>tak konsisten secara dukungan</strong> apabila $2\bar{x}&lt;\max_i x_i$ (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung rerata sampel $\bar{x}$ dan catat pula amatan maksimum $x_{(n)}$.</li>
    <li>Hitung $\hat{\theta}_{\mathrm{MoM}}=2\bar{x}$.</li>
    <li>Bandingkan $2\bar{x}$ dengan $x_{(n)}$: bila $2\bar{x}&lt;x_{(n)}$, beri catatan bahwa hasil melanggar dukungan data yang diamati.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk data $\{1,1,1,10\}$, $\bar{x}=3{,}25$ sehingga $\hat{\theta}_{\mathrm{MoM}}=6{,}5$, padahal data $10$ jelas berada di dalam sampel!</li>
    <li>Latihan: untuk data $\{2,4,6,8\}$, hitung $\hat{\theta}_{\mathrm{MoM}}$ dan cek apakah melebihi $x_{(4)}$! (jawaban: $\bar{x}=5$, $\hat{\theta}_{\mathrm{MoM}}=10$, yang valid karena $10\ge 8$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan MSE dari $2\bar{X}$ terhadap $(n+1)X_{(n)}/n$ (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama mengapa metode maksimum likelihood sangat dibutuhkan pada Bab 5–11 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melaporkan $\hat{\theta}=6{,}5$ tanpa menyadari adanya amatan $10$ yang mustahil muncul di $[0,6{,}5]$.</li>
    <li>Mengira MoM selalu menghormati dukungan seluruh data sampel.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 4: Metode Momen untuk Dua Parameter</h2></summary>

<p><strong>Catatan:</strong> Menyusun sistem dua persamaan momen untuk Normal (mu, sigma^2), Seragam [a, b], Gamma (alpha, beta), dan Beta (alpha, beta) lengkap dengan pemeriksaan kelayakan ruang parameter.</p>

  <details>
  <summary><h3>A. Algoritma sistem metode momen untuk dua parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menyelesaikan sistem dua persamaan momen untuk menduga pasangan parameter $(\theta_1,\theta_2)$ secara simultan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan persamaan: $\mu'_1(\theta_1,\theta_2)=m'_1$ dan $\mu'_2(\theta_1,\theta_2)=m'_2$ (atau $\mu_2=m_2$).</li>
    <li>Strategi eliminasi atau substitusi satu parameter ke persamaan kedua.</li>
    <li>Pemeriksaan kelayakan akhir: $(\hat{\theta}_1,\hat{\theta}_2)\in\Theta_1\times\Theta_2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk model dengan dua parameter $\theta=(\theta_1,\theta_2)$, <strong>metode momen</strong> menyamakan dua momen populasi pertama dengan dua momen sampel pertama: $\mu'_1(\theta)=m'_1$ dan $\mu_2(\theta)=m_2$ (ekuivalen dengan $\mu'_2(\theta)=m'_2$) (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $\mu'_1(\theta_1,\theta_2)$ dan $\mu_2(\theta_1,\theta_2)$ secara simbolis.</li>
    <li>Samakan dengan $\bar{X}$ dan $m_2=\frac{1}{n}\sum (X_i-\bar{X})^2$.</li>
    <li>Selesaikan sistem aljabar untuk $(\hat{\theta}_1,\hat{\theta}_2)$ dan uji kembali kedua persamaan awal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada model lokasi-skala dengan $\mathbb{E}[X]=a$ dan $\mathrm{Var}(X)=b^2$ ($b&gt;0$), sistem langsung memberi $\hat{a}=\bar{X}$ dan $\hat{b}=\sqrt{m_2}$.</li>
    <li>Latihan: mengapa diperlukan dua persamaan momen ketika ada dua parameter tak diketahui? (jawaban: karena satu persamaan dengan dua peubah tak diketahui umumnya memiliki tak hingga banyak pasangan solusi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemecahan numerik GMM untuk sistem lebih dari dua persamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan penurunan khusus untuk Normal, Seragam $[a,b]$, Gamma, dan Beta di Subbab 4B–E (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencampurkan $m_2$ (pembagi $n$) dengan $s^2$ (pembagi $n-1$) dalam penurunan MoM murni.</li>
    <li>Lupa mengecek akar kuadrat positif saat menyelesaikan parameter skala/simpangan baku.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Metode momen untuk Normal $(\mu, \sigma^2)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan penduga metode momen bagi rerata $\mu$ dan varians $\sigma^2$ distribusi Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen populasi: $\mu'_1=\mu$ dan $\mu_2=\sigma^2$.</li>
    <li>Penyamaan: $\hat{\mu}_{\mathrm{MoM}}=\bar{X}$ dan $\hat{\sigma}^2_{\mathrm{MoM}}=\frac{1}{n}\sum_{i=1}^n (X_i-\bar{X})^2$.</li>
    <li>Alternatif lewat momen asal: $\mu'_2=\mu^2+\sigma^2=m'_2\implies \hat{\sigma}^2=m'_2-\bar{X}^2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sampel acak $X_1,\dots,X_n\sim\mathrm{Normal}(\mu,\sigma^2)$, metode momen menghasilkan $\hat{\mu}_{\mathrm{MoM}}=\bar{X}$ dan $\hat{\sigma}^2_{\mathrm{MoM}}=m_2=\frac{1}{n}\sum_{i=1}^n(X_i-\bar{X})^2$ (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $\bar{x}$ sebagai dugaan bagi $\mu$.</li>
    <li>Hitung $m_2=\frac{1}{n}\sum (x_i-\bar{x})^2$ sebagai dugaan bagi $\sigma^2$.</li>
    <li>Jika seluruh data identik sehingga $m_2=0$, catat bahwa solusi jatuh di batas $\sigma^2=0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk data $\{10,12,14,16\}$, $\bar{x}=13$ dan $m_2=(9+1+1+9)/4=5$, sehingga $(\hat{\mu},\hat{\sigma}^2)=(13,5)$.</li>
    <li>Latihan: pada data $\{5,7,9\}$, hitung $\hat{\mu}_{\mathrm{MoM}}$ dan $\hat{\sigma}^2_{\mathrm{MoM}}$! (jawaban: $\hat{\mu}_{\mathrm{MoM}}=7$ dan $\hat{\sigma}^2_{\mathrm{MoM}}=(4+0+4)/3=8/3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi bias Bessel ($n/(n-1)$) secara mendalam (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Pada Bab 9 akan dibuktikan bahwa MLE Normal juga menghasilkan pasangan $(\bar{X}, m_2)$ yang identik (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan varians sampel $s^2$ (pembagi $n-1$) saat diminta penduga metode momen.</li>
    <li>Lupa mengkuadratkan simpangan $(x_i-\bar{x})$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Metode momen untuk Seragam $[a, b]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan penduga metode momen batas bawah $a$ dan batas atas $b$ menggunakan rerata dan simpangan baku sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen populasi: $\mu'_1=(a+b)/2$ dan $\mu_2=(b-a)^2/12$.</li>
    <li>Penyelesaian eksplisit: $\hat{a}_{\mathrm{MoM}}=\bar{X}-\sqrt{3m_2}$ dan $\hat{b}_{\mathrm{MoM}}=\bar{X}+\sqrt{3m_2}$.</li>
    <li>Pengecekan dukungan: uji apakah $\hat{a}\le x_{(1)}$ dan $\hat{b}\ge x_{(n)}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak $X_1,\dots,X_n\sim\mathrm{Seragam}(a,b)$, penduga metode momennya adalah $\hat{a}_{\mathrm{MoM}}=\bar{X}-\sqrt{3m_2}$ dan $\hat{b}_{\mathrm{MoM}}=\bar{X}+\sqrt{3m_2}$, di mana $m_2=\frac{1}{n}\sum (X_i-\bar{X})^2$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Dari $(b-a)^2/12=m_2$, peroleh $b-a=2\sqrt{3m_2}$.</li>
    <li>Dari $(a+b)/2=\bar{X}$, peroleh $a+b=2\bar{X}$.</li>
    <li>Kurangkan dan jumlahkan kedua persamaan lalu bagi $2$ untuk mendapatkan $\hat{a}$ dan $\hat{b}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk data $\{2,4,6,8\}$, $\bar{x}=5$ dan $m_2=5$, sehingga $\hat{a}=5-\sqrt{15}\approx 1{,}127$ dan $\hat{b}=5+\sqrt{15}\approx 8{,}873$.</li>
    <li>Latihan: pada contoh tersebut, apakah selang $[\hat{a},\hat{b}]$ memuat seluruh data sampel? (jawaban: ya, karena $1{,}127\le 2$ dan $8{,}873\ge 8$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat efisiensi batas ekstrem $X_{(1)}$ dan $X_{(n)}$ (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Akan dibandingkan langsung dengan MLE $\hat{a}=X_{(1)}, \hat{b}=X_{(n)}$ pada Bab 11B (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menulis koefisien menjadi $\sqrt{12m_2}$ alih-alih $\sqrt{3m_2}$ (lupa membagi $2$).</li>
    <li>Menukar tanda minus dan plus sehingga menghasilkan $\hat{a}&gt;\hat{b}$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Metode momen untuk Gamma $(\alpha, \beta)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus tertutup metode momen bagi parameter bentuk $\alpha$ dan skala $\beta$ (serta laju $r=1/\beta$) distribusi Gamma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi skala: $\mathbb{E}[X]=\alpha\beta$ dan $\mathrm{Var}(X)=\alpha\beta^2$.</li>
    <li>Solusi tertutup: $\hat{\alpha}_{\mathrm{MoM}}=\bar{X}^2/m_2$ dan $\hat{\beta}_{\mathrm{MoM}}=m_2/\bar{X}$.</li>
    <li>Parameterisasi laju ($r=1/\beta$): $\hat{r}_{\mathrm{MoM}}=\bar{X}/m_2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $X_1,\dots,X_n\sim\mathrm{Gamma}(\alpha,\beta)$ (bentuk $\alpha&gt;0$, skala $\beta&gt;0$), metode momen menghasilkan rumus tertutup $\hat{\alpha}_{\mathrm{MoM}}=\frac{\bar{X}^2}{m_2}$ dan $\hat{\beta}_{\mathrm{MoM}}=\frac{m_2}{\bar{X}}$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\alpha\beta=\bar{X}$ dan $\alpha\beta^2=m_2$.</li>
    <li>Bagi persamaan kedua oleh persamaan pertama untuk langsung memperoleh $\hat{\beta}=m_2/\bar{X}$.</li>
    <li>Substitusikan $\hat{\beta}$ kembali ke $\alpha\beta=\bar{X}$ untuk memperoleh $\hat{\alpha}=\bar{X}^2/m_2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $\bar{x}=6$ dan $m_2=12$, maka $\hat{\beta}_{\mathrm{MoM}}=12/6=2$ dan $\hat{\alpha}_{\mathrm{MoM}}=36/12=3$ (cek: $\alpha\beta=6$, $\alpha\beta^2=12$).</li>
    <li>Latihan: pada contoh tersebut, berapakah dugaan parameter laju $\hat{r}=1/\hat{\beta}$? (jawaban: $\hat{r}=1/2=0{,}5$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komputasi fungsi gamma tak lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal iterasi numerik (<em>starting value</em>) yang sangat ideal bagi MLE Gamma pada Bab 13 dan 15 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira Gamma memiliki parameter $\beta$ sebagai laju padahal soal memakai skala (atau sebaliknya).</li>
    <li>Mendapat nilai tak valid bila $m_2=0$ atau $\bar{x}\le 0$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Metode momen untuk Beta $(\alpha, \beta)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus tertutup metode momen bagi dua parameter bentuk $(\alpha,\beta)$ distribusi Beta pada $(0,1)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen populasi: $\mu'_1=\frac{\alpha}{\alpha+\beta}$ dan $\mu_2=\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$.</li>
    <li>Variabel bantu $s=\alpha+\beta=\frac{\bar{X}(1-\bar{X})}{m_2}-1$.</li>
    <li>Solusi akhir: $\hat{\alpha}_{\mathrm{MoM}}=\bar{X}\cdot s$ dan $\hat{\beta}_{\mathrm{MoM}}=(1-\bar{X})\cdot s$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X_1,\dots,X_n\sim\mathrm{Beta}(\alpha,\beta)$ dengan $0&lt;\bar{X}&lt;1$ dan $0&lt;m_2&lt;\bar{X}(1-\bar{X})$, metode momen menghasilkan $\hat{\alpha}_{\mathrm{MoM}}=\bar{X}\left(\frac{\bar{X}(1-\bar{X})}{m_2}-1\right)$ dan $\hat{\beta}_{\mathrm{MoM}}=(1-\bar{X})\left(\frac{\bar{X}(1-\bar{X})}{m_2}-1\right)$ (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Amati bahwa $\mu_2 = \frac{\mu'_1(1-\mu'_1)}{\alpha+\beta+1}$.</li>
    <li>Ganti $\mu'_1$ dengan $\bar{X}$ dan $\mu_2$ dengan $m_2$, lalu isolasi $\alpha+\beta$.</li>
    <li>Kalikan $\alpha+\beta$ dengan $\bar{X}$ dan $(1-\bar{X})$ untuk memperoleh $\hat{\alpha}$ dan $\hat{\beta}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $\bar{x}=0{,}5$ dan $m_2=0{,}05$, maka $s=\frac{0{,}25}{0{,}05}-1=4$, sehingga $\hat{\alpha}_{\mathrm{MoM}}=2$ dan $\hat{\beta}_{\mathrm{MoM}}=2$.</li>
    <li>Latihan: apa yang terjadi bila $m_2\ge \bar{x}(1-\bar{x})$ pada data proporsi? (jawaban: nilai $s\le 0$ sehingga menghasilkan $\hat{\alpha},\hat{\beta}\le 0$ yang berada di luar ruang parameter $\alpha,\beta&gt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan prior Beta-Binomial Bayesian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok metode momen Bab 2–4 sebelum masuk ke fungsi likelihood di Bab 5 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengurangi $1$ pada faktor $\left(\frac{\bar{X}(1-\bar{X})}{m_2}-1\right)$.</li>
    <li>Menerapkan rumus ini ketika data mengandung nilai di luar $(0,1)$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 5: Fungsi Likelihood dan Log-Likelihood</h2></summary>

<p><strong>Catatan:</strong> Membangun fungsi likelihood dan log-likelihood dari sampel i.i.d., mengabaikan konstanta bebas-parameter, membaca kurva likelihood, dan meringkas indikator dukungan.</p>

  <details>
  <summary><h3>A. Perspektif terbalik: dari kepadatan $f(x;\theta)$ ke likelihood $L(\theta;x)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kepadatan/massa probabilitas sebagai fungsi dari data $x$ dengan fungsi likelihood sebagai fungsi dari parameter $\theta$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sama dalam rumus, berbeda dalam peubah bebas: $f(\mathbf{x};\theta)$ memandang $\theta$ tetap, $L(\theta;\mathbf{x})$ memandang data $\mathbf{x}$ tetap.</li>
    <li>Likelihood <strong>bukan</strong> distribusi probabilitas terhadap $\theta$ ($\int L(\theta;\mathbf{x})\,d\theta$ tidak harus $1$).</li>
    <li>Interpretasi relatif: rasio $L(\theta_1;\mathbf{x})/L(\theta_2;\mathbf{x})$ mengukur seberapa lebih mendukung data terhadap $\theta_1$ dibanding $\theta_2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan realisasi sampel $\mathbf{x}=(x_1,\dots,x_n)$ dari model $f(\mathbf{x};\theta)$, <strong>fungsi likelihood</strong> didefinisikan sebagai $L(\theta\mid\mathbf{x})=f(\mathbf{x};\theta)$ yang dipandang sebagai fungsi dari parameter $\theta\in\Theta$ dengan data $\mathbf{x}$ dipegang tetap (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan fungsi massa/kepadatan bersama $f(x_1,\dots,x_n;\theta)$.</li>
    <li>Ganti seluruh $X_i$ dengan angka teramati $x_i$.</li>
    <li>Baca ekspresi yang tersisa sebagai fungsi dari peubah $\theta$ saja.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $1$ pelemparan koin dengan hasil $x=1$ (sukses), $L(p\mid x=1)=p$ untuk $p\in[0,1]$; perhatikan $\int_0^1 p\,dp = 0{,}5 \neq 1$.</li>
    <li>Latihan: mengapa nilai $L(\theta\mid\mathbf{x})$ pada model kontinu boleh lebih besar dari $1$? (jawaban: karena $L$ berasal dari kepadatan peluang $f(\mathbf{x};\theta)$ yang memang tidak dibatasi di atas oleh $1$, bukan probabilitas titik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prinsip likelihood filosofis maupun uji rasio likelihood (milik Buku 14–15).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama seluruh konstruksi MLE dari Bab 6 hingga Bab 15 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menuntut $\int_\Theta L(\theta\mid\mathbf{x})\,d\theta=1$.</li>
    <li>Mengira $L(\theta\mid\mathbf{x})=P(\Theta=\theta\mid\mathbf{X}=\mathbf{x})$ (itu adalah distribusi posterior Bayesian).</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Fungsi likelihood untuk sampel i.i.d. diskret dan kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi likelihood hasil kali untuk sampel acak berukuran $n$ beserta statistik ringkas yang muncul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum: $L(\theta\mid\mathbf{x})=\prod_{i=1}^n f(x_i;\theta)$.</li>
    <li>Penyederhanaan pangkat dan eksponensial menggunakan $\sum x_i$ dan $\sum x_i^2$.</li>
    <li>Penyertaan indikator dukungan untuk menjaga ketepatan domain $\theta$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak i.i.d. $\mathbf{x}=(x_1,\dots,x_n)$, <strong>fungsi likelihood</strong> berbentuk produk $L(\theta\mid\mathbf{x})=\prod_{i=1}^n f(x_i;\theta)\mathbf{1}(x_i\in\mathcal{X}_\theta)$ (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis rumus $f(x_i;\theta)$ lengkap dengan indikator dukungannya.</li>
    <li>Kalikan sebanyak $n$ suku dan gabungkan eksponen yang sejenis.</li>
    <li>Sederhanakan produk indikator menjadi fungsi batas ekstrem seperti $\mathbf{1}(x_{(n)}\le\theta)$ bila dukungan memuat $\theta$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $n$ amatan i.i.d. $\mathrm{Poisson}(\lambda)$, $L(\lambda\mid\mathbf{x})=\prod_{i=1}^n \frac{e^{-\lambda}\lambda^{x_i}}{x_i!}=\frac{e^{-n\lambda}\lambda^{\sum x_i}}{\prod x_i!}$.</li>
    <li>Latihan: tuliskan bentuk ringkas $L(\lambda\mid\mathbf{x})$ untuk $n$ amatan i.i.d. $\mathrm{Eksponensial}(\lambda)$! (jawaban: $L(\lambda\mid\mathbf{x})=\lambda^n e^{-\lambda\sum_{i=1}^n x_i}$ untuk $\lambda&gt;0$ dan semua $x_i&gt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema faktorisasi Neyman untuk kecukupan (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk produk untuk ditransformasi menjadi log-likelihood di Subbab 5C (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memangkatkan konstanta pengali dengan $n$ (mis. menulis $\lambda$ alih-alih $\lambda^n$).</li>
    <li>Menghilangkan fungsi indikator dukungan saat menyusun produk $L(\theta)$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Transformasi log-likelihood $\ell(\theta)=\ln L(\theta)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan log-likelihood untuk mengubah perkalian menjadi penjumlahan tanpa mengubah lokasi nilai maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Monotonisitas ketat fungsi logaritma natural: $\arg\max_\theta L(\theta)=\arg\max_\theta \ln L(\theta)$.</li>
    <li>Aturan aljabar: $\ln\prod f(x_i;\theta)=\sum \ln f(x_i;\theta)$.</li>
    <li>Stabilitas numerik: menghindari <em>underflow</em> perkalian peluang kecil saat $n$ besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Fungsi log-likelihood</strong> didefinisikan sebagai $\ell(\theta\mid\mathbf{x})=\ln L(\theta\mid\mathbf{x})$; karena $\ln$ adalah fungsi naik ketat pada $(0,\infty)$, titik maksimum $\ell(\theta)$ selalu sama dengan titik maksimum $L(\theta)$ (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan $L(\theta)&gt;0$ pada wilayah $\theta$ yang ditinjau.</li>
    <li>Terapkan $\ln$ pada tiap faktor perkalian lalu ubah menjadi penjumlahan.</li>
    <li>Turunkan pangkat ke depan logaritma ($\ln(\lambda^n)=n\ln\lambda$) agar turunan jauh lebih mudah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari $L(\lambda)=\lambda^n e^{-\lambda\sum x_i}$, log-likelihoodnya adalah $\ell(\lambda)=n\ln\lambda - \lambda\sum x_i$.</li>
    <li>Latihan: mengapa log-likelihood memakai logaritma natural ($\ln$) daripada basis $10$? (jawaban: karena turunan $\frac{d}{d\theta}\ln g(\theta)=\frac{g'(\theta)}{g(\theta)}$ bersih tanpa faktor pengali $1/\ln 10$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi logaritma pada kasus $L(\theta)=0$ di luar dukungan (di luar itu $\ell=-\infty$).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fungsi objektif utama untuk diturunkan pada persamaan skor di Bab 6 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\ln(a+b)=\ln a+\ln b$ saat berhadapan dengan bentuk penjumlahan di dalam PDF.</li>
    <li>Mengira nilai maksimum $\ell(\hat{\theta})$ sama dengan nilai maksimum $L(\hat{\theta})$ (yang sama adalah lokasi argmax $\hat{\theta}$, bukan tingginya).</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Pengabaian faktor konstanta yang bebas dari parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan likelihood dan log-likelihood dengan menandai suku yang tidak bergantung pada $\theta$ sebagai konstanta $C$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor perkalian $c(\mathbf{x})&gt;0$ pada $L(\theta)$ menjadi suku penjumlahan $\ln c(\mathbf{x})$ pada $\ell(\theta)$.</li>
    <li>Turunan suku bebas-$\theta$ terhadap $\theta$ selalu nol.</li>
    <li>Contoh: $\binom{n}{x}$ pada Binomial dan $\frac{1}{\prod x_i!}$ pada Poisson tidak memengaruhi $\hat{\theta}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $L(\theta\mid\mathbf{x})=c(\mathbf{x})\,h(\theta;\mathbf{x})$ dengan $c(\mathbf{x})&gt;0$ bebas dari $\theta$, maka memaksimumkan $h(\theta;\mathbf{x})$ atau $\ln h(\theta;\mathbf{x})$ menghasilkan <strong>penduga MLE yang persis sama</strong> (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pisahkan setiap faktor yang hanya memuat data $x_i$ dan bilangan tetap ($\pi, e, 2$, faktorial data).</li>
    <li>Tulis $\ell(\theta)=C + \sum \text{(suku yang memuat }\theta\text{)}$.</li>
    <li>Abaikan $C$ ketika mencari $\arg\max_\theta$, namun simpan bila menghitung nilai penuh $\ell(\theta)$ untuk keperluan uji lain.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Binomial$(n,p)$, $\ell(p)=\ln\binom{n}{x}+x\ln p+(n-x)\ln(1-p)$; cukup maksimumkan $x\ln p+(n-x)\ln(1-p)$.</li>
    <li>Latihan: pada model Normal$(\mu,\sigma^2)$ dengan $\sigma^2$ diketahui, suku mana yang boleh masuk ke konstanta $C$? (jawaban: suku $-\frac{n}{2}\ln(2\pi\sigma^2)$ karena tidak memuat $\mu$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemakaian nilai log-likelihood penuh untuk kriteria informasi AIC/BIC.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan manipulasi kalkulus pada Bab 7–13 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membuang faktor $\frac{1}{\sqrt{2\pi\sigma^2}}$ ketika parameter yang diduga justru $\sigma^2$.</li>
    <li>Membuang tanda minus pada $-n\ln\sigma$ saat menganggapnya konstanta.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Membaca kurva likelihood dan log-likelihood secara visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan puncak tunggal, kurva datar, dan kelengkungan tajam pada grafik fungsi likelihood/log-likelihood.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak global menandai lokasi MLE $\hat{\theta}$.</li>
    <li>Kurva yang makin runcing (umumnya saat $n$ membesar) menandai data makin memusat pada satu rentang sempit parameter.</li>
    <li>Kemungkinan beberapa puncak lokal (multimodal) pada model non-reguler seperti Cauchy.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik $\ell(\theta)$ memperlihatkan <strong>struktur optimasi</strong> pendugaan titik: puncak tunggal cekung menjamin solusi unik, sedangkan beberapa puncak lokal mewaspadakan adanya jebakan akar semu persamaan skor (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi $\ell(\theta)$ pada beberapa titik grid dalam $\Theta$.</li>
    <li>Amati apakah kurva naik lalu turun secara cekung ($\ell''&lt;0$) atau naik terus hingga batas dukungan.</li>
    <li>Konfirmasi puncak global dengan membandingkan seluruh kandidat titik kritis dan titik batas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\mathrm{Bernoulli}(p)$ dengan $n=10$ dan $x=7$, $L(p)=p^7(1-p)^3$ memuncak di $p=0{,}7$ dan bernilai $0$ di $p=0$ maupun $p=1$.</li>
    <li>Latihan: bagaimanakah bentuk grafik $L(p)$ untuk $\mathrm{Bernoulli}(p)$ bila $n=10$ dan $x=10$ (semua sukses)? (jawaban: $L(p)=p^{10}$, naik monoton tanpa puncak stasioner di dalam $(0,1)$, memuncak tepat di batas $p=1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi kurva kelengkungan sebagai informasi Fisher (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi grafis sebelum mempelajari syarat turunan dan titik batas di Bab 6 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap kurva likelihood berbentuk lonceng simetris.</li>
    <li>Melewatkan puncak global ketika grafik memotong batas ruang parameter.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Fungsi indikator ketika batas dukungan bergantung parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis fungsi likelihood secara lengkap menggunakan indikator agar tidak keliru mengira puncak berada di luar batas sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan minimum/maksimum: $\prod_{i=1}^n \mathbf{1}(x_i\le\theta) = \mathbf{1}(x_{(n)}\le\theta)$.</li>
    <li>Aturan batas bawah: $\prod_{i=1}^n \mathbf{1}(x_i\ge a) = \mathbf{1}(a\le x_{(1)})$.</li>
    <li>Likelihood bernilai tepat $0$ di luar wilayah yang konsisten dengan seluruh data.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dukungan distribusi bergantung pada parameter $\theta$, produk indikator harus diringkas memakai <strong>statistik urutan ekstrem</strong> $x_{(1)}=\min_i x_i$ dan $x_{(n)}=\max_i x_i$ sehingga $L(\theta)=0$ di wilayah yang mustahil bagi data (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan indikator dukungan untuk setiap $x_i$ (mis. $0\le x_i\le\theta$).</li>
    <li>Gabungkan seluruh $n$ pertidaksamaan menjadi satu pertidaksamaan terhadap $x_{(1)}$ dan/atau $x_{(n)}$.</li>
    <li>Tetapkan $L(\theta)=0$ di luar wilayah tersebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\mathrm{Seragam}(0,\theta)$, $L(\theta)=\theta^{-n}\mathbf{1}(\theta\ge x_{(n)})$, yang bernilai $0$ untuk $\theta&lt;x_{(n)}$ dan turun monoton untuk $\theta\ge x_{(n)}$.</li>
    <li>Latihan: sederhanakan produk $\prod_{i=1}^n \mathbf{1}(x_i\ge \mu)$ untuk Eksponensial tergeser dengan ambang $\mu$! (jawaban: $\mathbf{1}(\mu\le x_{(1)})$, karena agar semua $x_i\ge\mu$ cukup nilai terkecil $x_{(1)}\ge\mu$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori distribusi statistik urutan secara penuh (milik Probabilitas).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi Bab 11 (MLE pada dukungan bergantung parameter) (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $L(\theta)=\theta^{-n}$ tanpa indikator lalu salah menyimpulkan $\hat{\theta}\to 0$.</li>
    <li>Tertukar antara syarat $\theta\ge x_{(n)}$ dan $\theta\ge x_{(1)}$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 6: Prinsip dan Prosedur Maksimum Likelihood</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan MLE secara formal, menurunkan persamaan skor, uji turunan kedua dan Hessian, pemeriksaan titik batas non-reguler, serta perbandingan awal MoM dan MLE.</p>

  <details>
  <summary><h3>A. Definisi formal penduga maksimum likelihood (MLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi formal MLE sebagai pemaksimum fungsi likelihood pada ruang parameter $\Theta$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: $\hat{\theta}_{\mathrm{MLE}}(\mathbf{x}) = \arg\max_{\theta\in\Theta} L(\theta\mid\mathbf{x})$.</li>
    <li>Keberadaan dan ketunggalan: MLE tidak selalu ada (mis. ruang terbuka dengan batas ekstrem) dan tidak selalu tunggal.</li>
    <li>Prinsip pemilihan: pilih nilai parameter yang membuat data yang diamati paling mungkin terjadi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Penduga maksimum likelihood (MLE)</strong> dari parameter $\theta\in\Theta$ adalah nilai $\hat{\theta}(\mathbf{x})\in\Theta$ yang memaksimumkan fungsi likelihood (atau ekuivalennya log-likelihood) atas seluruh ruang parameter: $L(\hat{\theta}\mid\mathbf{x})\ge L(\theta\mid\mathbf{x})$ untuk setiap $\theta\in\Theta$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun $L(\theta\mid\mathbf{x})$ lengkap dengan domain $\theta\in\Theta$ dan indikator dukungan.</li>
    <li>Cari nilai maksimum global $\hat{\theta}$ (dengan kalkulus, monotonisitas batas, atau metode numerik).</li>
    <li>Pastikan $\hat{\theta}\in\Theta$ dan bukan sekadar titik kritis lokal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\mathrm{Bernoulli}(p)$ dengan $x=7$ dari $n=10$, $\hat{p}_{\mathrm{MLE}}=0{,}7$ memaksimumkan $p^7(1-p)^3$ pada $[0,1]$.</li>
    <li>Latihan: mengapa pada model $\mathrm{Seragam}(0,\theta)$ dengan ruang parameter terbuka $\Theta=(0,\infty)$, MLE $\hat{\theta}=x_{(n)}$ hanya tercapai bila $\theta$ boleh sama dengan $x_{(n)}$? (jawaban: karena untuk $f(x;\theta)=\frac{1}{\theta}\mathbf{1}(0\le x\le\theta)$, titik maksimum $x_{(n)}$ tepat berada pada batas tutup dukungan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat asimtotik konsistensi maupun kenormalan asimtotik MLE (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi operasional bagi seluruh Bab 7–15 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap MLE harus selalu ditemukan lewat $\ell'(\theta)=0$.</li>
    <li>Menulis $\hat{\theta}$ sebagai hasil integral atau ekspektasi, bukan argmax.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Fungsi skor dan persamaan skor $S(\theta)=\ell'(\theta)=0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi skor $S(\theta)$ dan menyelesaikan persamaan skor untuk menemukan kandidat titik stasioner interior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi skor: $S(\theta)=\frac{\partial}{\partial\theta}\ell(\theta\mid\mathbf{x})$.</li>
    <li>Persamaan skor: $S(\hat{\theta})=0$ sebagai syarat perlu titik maksimum interior yang terdiferensialkan.</li>
    <li>Kasus multiparameter: vektor gradien skor $\nabla\ell(\boldsymbol{\theta})=\mathbf{0}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $\ell(\theta)$ terdiferensialkan pada titik interior $\theta\in\Theta$, turunan pertamanya disebut <strong>fungsi skor</strong> $S(\theta)=\ell'(\theta)$, dan setiap titik maksimum lokal interior wajib memenuhi <strong>persamaan skor</strong> $S(\hat{\theta})=0$ (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(\theta)$ tanpa konstanta bebas-$\theta$.</li>
    <li>Turunkan terhadap $\theta$ (atau tiap komponen $\theta_j$ untuk vektor parameter).</li>
    <li>Tetapkan sama dengan nol dan selesaikan untuk memperoleh kandidat titik kritis.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\mathrm{Eksponensial}(\lambda)$, $\ell(\lambda)=n\ln\lambda-\lambda\sum x_i$, sehingga $S(\lambda)=\frac{n}{\lambda}-\sum x_i=0$ memberi $\hat{\lambda}=n/\sum x_i=1/\bar{x}$.</li>
    <li>Latihan: tuliskan fungsi skor $S(\lambda)$ bagi $\mathrm{Poisson}(\lambda)$ dari $\ell(\lambda)=-n\lambda+(\sum x_i)\ln\lambda+C$! (jawaban: $S(\lambda)=-n+\frac{\sum x_i}{\lambda}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat $\mathbb{E}[S(\theta)]=0$ atau varians skor sebagai informasi Fisher (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan secara berulang pada Bab 7–10 dan diselesaikan secara numerik di Bab 15 (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Berhenti setelah menyelesaikan $S(\hat{\theta})=0$ tanpa memverifikasi apakah itu maksimum global.</li>
    <li>Menerapkan $S(\theta)=0$ pada fungsi nilai mutlak atau batas indikator yang tidak terdiferensialkan.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Uji turunan kedua dan kecekungan global $\ell''(\theta)&lt;0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bahwa kandidat dari persamaan skor benar-benar titik maksimum menggunakan uji turunan kedua atau matriks Hessian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1 parameter: periksa $\ell''(\hat{\theta})&lt;0$ (atau lebih kuat $\ell''(\theta)&lt;0$ untuk semua $\theta\in\Theta$).</li>
    <li>Jika $\ell(\theta)$ cekung ketat pada seluruh $\Theta$, maka titik stasioner tunggal otomatis maksimum global.</li>
    <li>Kasus 2 parameter: uji matriks Hessian $H(\hat{\theta})$ negatif definit ($H_{11}&lt;0$ dan $\det H&gt;0$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan titik kritis $\hat{\theta}$ merupakan <strong>maksimum lokal</strong>, periksa $\ell''(\hat{\theta})&lt;0$ (atau matriks Hessian negatif definit pada kasus multiparameter); apabila $\ell''(\theta)&lt;0$ di seluruh domain $\Theta$, maka $\hat{\theta}$ adalah <strong>maksimum global tunggal</strong> (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Turunkan fungsi skor sekali lagi untuk memperoleh $\ell''(\theta)$.</li>
    <li>Substitusikan $\hat{\theta}$ atau periksa tanda negatif pada seluruh selang $\Theta$.</li>
    <li>Untuk dua parameter, hitung $H_{11}=\frac{\partial^2\ell}{\partial\theta_1^2}$, $H_{22}=\frac{\partial^2\ell}{\partial\theta_2^2}$, dan $H_{12}=\frac{\partial^2\ell}{\partial\theta_1\partial\theta_2}$, lalu pastikan $H_{11}&lt;0$ dan $H_{11}H_{22}-H_{12}^2&gt;0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\mathrm{Eksponensial}(\lambda)$, $\ell''(\lambda)=-\frac{n}{\lambda^2}&lt;0$ untuk semua $\lambda&gt;0$, sehingga $\hat{\lambda}=1/\bar{x}$ adalah maksimum global tunggal.</li>
    <li>Latihan: hitung $\ell''(\lambda)$ untuk $\mathrm{Poisson}(\lambda)$ bila $\sum x_i&gt;0$ dan simpulkan sifat maksimumnya! (jawaban: $\ell''(\lambda)=-\frac{\sum x_i}{\lambda^2}&lt;0$ untuk semua $\lambda&gt;0$, sehingga $\hat{\lambda}=\bar{x}$ maksimum global tunggal).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat matriks informasi Fisher harapan (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah wajib verifikasi dalam seluruh contoh MLE Bab 7–10 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengecek tanda $\ell''(\hat{\theta})$ sehingga tidak sengaja memilih titik minimum lokal.</li>
    <li>Salah memeriksa syarat Hessian dua parameter ($H_{11}&lt;0$ saja belum cukup tanpa $\det H&gt;0$).</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan titik batas dan kasus non-reguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan MLE berada pada batas ruang parameter dan cara menanganinya dengan uji monotonisitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat MLE tidak hanya dari $S(\theta)=0$, melainkan juga dari titik batas $\partial\Theta$ dan titik tak terdiferensialkan.</li>
    <li>Contoh batas: $x=0$ atau $x=n$ pada Binomial; $x_{(1)}$ dan $x_{(n)}$ pada Seragam $[a,b]$.</li>
    <li>Evaluasi langsung $L(\theta)$ di semua titik kandidat untuk memilih nilai terbesar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila persamaan skor $S(\theta)=0$ tidak memiliki akar di dalam interior $\Theta$, atau dukungan bergantung pada $\theta$, <strong>MLE</strong> dicari dengan memeriksa kemonotonan $L(\theta)$ dan membandingkan nilai $L(\theta)$ pada titik-titik batas serta titik tak terdiferensialkan (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cek tanda turunan $\ell'(\theta)$ bila tidak memiliki akar: bila selalu positif, maksimum di batas atas; bila selalu negatif, maksimum di batas bawah.</li>
    <li>Identifikasi titik-titik tak terdiferensialkan (mis. sudut fungsi nilai mutlak).</li>
    <li>Bandingkan nilai $L(\theta)$ pada seluruh kandidat dan pilih yang terbesar.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $\mathrm{Bernoulli}(p)$ dengan $x=0$ (seluruh amatan gagal), $L(p)=(1-p)^n$ turun monoton pada $[0,1]$ sehingga $\hat{p}_{\mathrm{MLE}}=0$ (batas bawah).</li>
    <li>Latihan: pada $\mathrm{Poisson}(\lambda)$ dengan $\Theta=[0,\infty)$ dan seluruh amatan $x_i=0$, berapakah $\hat{\lambda}_{\mathrm{MLE}}$? (jawaban: $L(\lambda)=e^{-n\lambda}$ turun monoton sehingga $\hat{\lambda}_{\mathrm{MLE}}=0$ pada batas bawah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian penuh keluarga dukungan bergantung parameter (dirinci di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan kalkulus interior Subbab 6B–C sebelum memasuki studi kasus per distribusi (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan 'MLE tidak ada' ketika $S(\theta)=0$ tidak memiliki akar di interior, padahal MLE ada di titik batas.</li>
    <li>Menerapkan $\ln(0)$ secara ceroboh tanpa kembali ke fungsi asli $L(\theta)$ saat memeriksa titik batas.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Perbandingan awal filosofi MoM versus MLE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan prinsip kerja, kemudahan hitung, dan jaminan dukungan antara metode momen dan maksimum likelihood.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MoM: menyamakan ringkasan rata-rata teoritis dan empiris; aljabar sering sangat mudah.</li>
    <li>MLE: memaksimumkan peluang munculnya seluruh data teramati; selalu menghormati dukungan sampel.</li>
    <li>Kasus identik: keduanya sering memberi rumus sama (Bernoulli, Poisson, Eksponensial, Normal), tetapi bisa berbeda (Seragam, Gamma, Beta).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Metode momen</strong> bertumpu pada penyamaan momen populasi dan sampel, sedangkan <strong>maksimum likelihood</strong> bertumpu pada pemaksimuman fungsi kepadatan/massa bersama data teramati; keduanya sering identik pada keluarga eksponensial baku tetapi berbeda pada distribusi batas seperti Seragam (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah kedua metode memberi rumus tertutup pada model yang sedang dikerjakan.</li>
    <li>Bandingkan apakah hasil sama-sama menghormati dukungan seluruh data teramati.</li>
    <li>Jika MLE tak tertutup, gunakan MoM sebagai tebakan awal iterasi numerik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $\mathrm{Seragam}(0,\theta)$ dengan data $\{1,1,1,10\}$, $\hat{\theta}_{\mathrm{MoM}}=6{,}5$ melanggar dukungan, sedangkan $\hat{\theta}_{\mathrm{MLE}}=10$ valid.</li>
    <li>Latihan: pada model distribusi manakah di Bab 3–4 MoM dan MLE dipastikan sama? (jawaban: Bernoulli/Binomial, Poisson, Eksponensial, dan Normal).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan varians atau MSE secara kuantitatif (milik Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok dasar Bab 1–6 dan membuka seri penurunan MLE lengkap Bab 7–14 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira MoM dan MLE selalu menghasilkan angka yang berbeda (atau selalu sama).</li>
    <li>Menganggap MLE tidak memerlukan asumsi model parametrik (justru MLE sangat bergantung pada bentuk $f(x;\theta)$).</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 7: MLE Proporsi: Bernoulli, Binomial, Geometrik</h2></summary>

<p><strong>Catatan:</strong> Penurunan penduga maksimum likelihood untuk berbagai skema pengambilan sampel biner beserta kasus batasnya.</p>

  <details>
  <summary><h3>A. MLE proporsi Bernoulli dan interpretasi sampel biner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood untuk peluang sukses $p$ pada sampel acak Bernoulli yang independen dan identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi likelihood gabungan dari $n$ peubah acak Bernoulli $X_1,\dots,X_n$</li>
    <li>Menurunkan fungsi log-likelihood serta turunan pertama terhadap $p$</li>
    <li>Memeriksa kecekungan ketat log-likelihood dan menangani kasus batas $0$ atau $n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \text{Bernoulli}(p)$ dengan ruang parameter $p \in (0,1)$, jumlah sukses ditulis $S = \sum_{i=1}^n X_i$ dan proporsi sampel $\bar{X} = S/n$. Kerangka inferensi titik ini mengikuti perumusan likelihood biner baku (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan likelihood $L(p) = \prod_{i=1}^n p^{x_i}(1-p)^{1-x_i} = p^s (1-p)^{n-s}$, dengan $s = \sum_{i=1}^n x_i$.</li>
    <li>Ambil logaritma alami: $\ell(p) = s \ln p + (n-s)\ln(1-p)$ untuk $0 \lt p \lt 1$.</li>
    <li>Turunkan terhadap $p$: $\ell'(p) = \frac{s}{p} - \frac{n-s}{1-p} = 0$, sehingga diperoleh $\hat{p} = \frac{s}{n} = \bar{x}$.</li>
    <li>Verifikasi turunan kedua: $\ell''(p) = -\frac{s}{p^2} - \frac{n-s}{(1-p)^2} \lt 0$, memastikan maksimum global pada $0 \lt s \lt n$.</li>
    <li>Untuk kasus batas pada ruang tertutup $[0,1]$, jika $s=0$ maka $L(p)=(1-p)^n$ maksimum di $\hat{p}=0$, dan jika $s=n$ maka $L(p)=p^n$ maksimum di $\hat{p}=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari $n = 20$ pemeriksaan komponen diperoleh $s = 15$ komponen lolos uji. Maka $\hat{p}_{\text{MLE}} = 15/20 = 0{,}75$.</li>
    <li>Latihan 1: dalam $n = 50$ survei pelanggan terdapat $s = 18$ jawaban setuju; tentukan nilai MLE peluang setuju (jawaban: $\hat{p} = 18/50 = 0{,}36$).</li>
    <li>Latihan 2: jika seluruh $n = 12$ percobaan berakhir gagal ($s = 0$), tentukan nilai MLE pada ruang parameter tertutup $[0,1]$ (jawaban: $\hat{p} = 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan dan perhitungan penduga titik $\hat{p}$; analisis ketakbiasan, ragam, dan batas Cramér-Rao dibahas pada Buku 11, sedangkan selang kepercayaan proporsi pada Buku 12 sampai 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani prosedur umum maksimum likelihood dari Bab 6 ke kasus diskret paling mendasar sebelum diperluas ke sebaran binomial dan geometrik (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai aturan turunan pertama secara mekanis saat $s=0$ atau $s=n$ sehingga terjadi pembagian dengan nol.</li>
    <li>Menukar posisi eksponen $s$ dan $n-s$ pada suku $\ln p$ dan $\ln(1-p)$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. MLE proporsi pada data binomial tunggal dan terkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penduga maksimum likelihood peluang sukses $p$ dari satu amatan binomial maupun beberapa kelompok binomial dengan ukuran percobaan berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membentuk likelihood dari amatan $Y \sim \text{Binomial}(n, p)$</li>
    <li>Memperluas ke $k$ kelompok independen $Y_j \sim \text{Binomial}(n_j, p)$</li>
    <li>Menunjukkan bahwa koefisien binomial dapat diabaikan dalam optimasi terhadap $p$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika data dicatat sebagai cacah sukses $Y_j \sim \text{Binomial}(n_j, p)$ secara independen untuk indeks $j = 1,\dots,k$ dengan total percobaan $N = \sum_{j=1}^k n_j$ dan total sukses $S = \sum_{j=1}^k Y_j$, maka parameter $p \in [0,1]$ dapat diduga dari likelihood gabungan (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(p) = \prod_{j=1}^k \binom{n_j}{y_j} p^{y_j}(1-p)^{n_j-y_j} = C \cdot p^S (1-p)^{N-S}$, dengan $C$ tidak bergantung pada $p$.</li>
    <li>Abaikan konstanta $\ln C$ dalam log-likelihood: $\ell(p) = S \ln p + (N-S)\ln(1-p)$.</li>
    <li>Selesaikan $\ell'(p) = 0$ untuk memperoleh $\hat{p}_{\text{MLE}} = \frac{\sum_{j=1}^k y_j}{\sum_{j=1}^k n_j} = \frac{S}{N}$.</li>
    <li>Bandingkan dengan rata-rata tak terbobot $\frac{1}{k}\sum_{j=1}^k (y_j/n_j)$ yang umumnya berbeda bila $n_j$ tidak seragam.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua jalur produksi mencatat $y_1=8$ cacat dari $n_1=100$ unit dan $y_2=12$ cacat dari $n_2=400$ unit. Nilai $\hat{p}_{\text{MLE}} = (8+12)/(100+400) = 20/500 = 0{,}04$.</li>
    <li>Latihan 1: tiga cabang melaporkan sukses $(y_1,n_1)=(6,20)$, $(y_2,n_2)=(15,50)$, dan $(y_3,n_3)=(9,30)$; hitung MLE peluang sukses gabungan (jawaban: $\hat{p} = 30/100 = 0{,}30$).</li>
    <li>Latihan 2: satu amatan $Y \sim \text{Binomial}(40,p)$ menghasilkan $y=14$; tentukan MLE $p$ (jawaban: $\hat{p} = 14/40 = 0{,}35$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung penduga titik gabungan $p$ dengan asumsi homoskedastisitas peluang antar kelompok; uji kesamaan proporsi bukan bagian buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa agregasi total sukses dibagi total percobaan adalah konsekuensi langsung dari prinsip likelihood, selaras dengan pendekatan (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Merata-ratakan proporsi tiap kelompok tanpa bobot ukuran sampel $n_j$.</li>
    <li>Mencoba menurunkan koefisien binomial $\binom{n_j}{y_j}$ terhadap $p$ padahal bernilai konstan.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. MLE parameter peluang pada sebaran geometrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan MLE parameter $p$ pada sebaran geometrik untuk konvensi jumlah percobaan hingga sukses pertama maupun konvensi jumlah gagal sebelum sukses pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan dua konvensi fungsi massa peluang geometrik di literatur</li>
    <li>Menurunkan $\hat{p}$ dari sampel acak $X_1,\dots,X_n$ pada kedua konvensi</li>
    <li>Memverifikasi kecekungan log-likelihood pada domain $p \in (0,1)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada konvensi jumlah percobaan hingga sukses pertama, $X_i \in \{1,2,\dots\}$ dengan $P(X_i=x) = p(1-p)^{x-1}$ untuk $p \in (0,1)$. Pada konvensi jumlah gagal sebelum sukses pertama, $Y_i = X_i - 1 \in \{0,1,2,\dots\}$ dengan $P(Y_i=y) = p(1-p)^y$. Perbedaan konvensi ini dijelaskan secara eksplisit pada rujukan statistika matematika (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk $X_i \ge 1$, tulis $L(p) = \prod_{i=1}^n p(1-p)^{x_i-1} = p^n (1-p)^{\sum_{i=1}^n x_i - n}$.</li>
    <li>Ambil log-likelihood: $\ell(p) = n\ln p + (n\bar{x}-n)\ln(1-p)$.</li>
    <li>Selesaikan $\ell'(p) = \frac{n}{p} - \frac{n(\bar{x}-1)}{1-p} = 0$, sehingga $\hat{p}_{\text{MLE}} = \frac{1}{\bar{x}}$.</li>
    <li>Untuk $Y_i \ge 0$, diperoleh $\ell(p) = n\ln p + n\bar{y}\ln(1-p)$, yang menghasilkan $\hat{p}_{\text{MLE}} = \frac{1}{\bar{y}+1}$.</li>
    <li>Periksa bahwa $\ell''(p) = -\frac{n}{p^2} - \frac{n(\bar{x}-1)}{(1-p)^2} \lt 0$ untuk $\bar{x} \gt 1$ (dan $\hat{p}=1$ bila $\bar{x}=1$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: waktu tunggu (dalam percobaan hingga sukses pertama) dari 4 sampel adalah $2, 4, 3, 7$, sehingga $\bar{x}=4$ dan $\hat{p}_{\text{MLE}}=1/4=0{,}25$.</li>
    <li>Latihan 1: jika jumlah gagal sebelum sukses pertama dari 5 sampel adalah $0, 2, 1, 3, 4$, tentukan MLE $p$ (jawaban: $\bar{y}=2$, sehingga $\hat{p}=1/(2+1)=1/3$).</li>
    <li>Latihan 2: jika 6 sampel geometrik (konvensi $X_i \ge 1$) memiliki total $\sum_{i=1}^6 x_i = 15$, hitung MLE $p$ (jawaban: $\bar{x}=2{,}5$, maka $\hat{p}=0{,}4$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pendugaan titik parameter $p$; pembahasan efisiensi atau bias kecil sampel $\hat{p}=1/\bar{x}$ diserahkan ke Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keselarasan antara hasil metode momen pada Bab 3 dan hasil MLE untuk sebaran geometrik (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencampurkan rumus $1/\bar{x}$ pada data yang dicatat sebagai jumlah gagal sebelum sukses pertama.</li>
    <li>Lupa menangani kasus batas ketika semua amatan bernilai $x_i = 1$ (atau $y_i = 0$) yang memberi $\hat{p} = 1$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. MLE proporsi dengan data binomial negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood peluang sukses $p$ ketika jumlah sukses $r$ ditetapkan terlebih dahulu dan jumlah percobaan dicatat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi massa peluang binomial negatif untuk $r$ diketahui</li>
    <li>Menurunkan $\hat{p}_{\text{MLE}}$ dari sampel acak $X_1,\dots,X_n$</li>
    <li>Membandingkan struktur likelihood binomial negatif dengan binomial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jumlah sukses tetap $r \in \{1,2,\dots\}$, peubah acak $X_i$ menyatakan total percobaan hingga sukses ke-$r$ dengan $P(X_i=x) = \binom{x-1}{r-1} p^r (1-p)^{x-r}$ untuk $x = r, r+1, \dots$. Prinsip likelihood memastikan bahwa faktor kombinatorial tidak mengubah lokasi maksimum (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(p) = \left[\prod_{i=1}^n \binom{x_i-1}{r-1}\right] p^{nr} (1-p)^{\sum_{i=1}^n x_i - nr}$.</li>
    <li>Ambil log-likelihood tanpa konstanta: $\ell(p) = nr \ln p + n(\bar{x}-r)\ln(1-p)$.</li>
    <li>Turunkan terhadap $p$: $\ell'(p) = \frac{nr}{p} - \frac{n(\bar{x}-r)}{1-p} = 0$.</li>
    <li>Selesaikan hingga diperoleh $\hat{p}_{\text{MLE}} = \frac{r}{\bar{x}} = \frac{nr}{\sum_{i=1}^n x_i}$.</li>
    <li>Untuk konvensi jumlah gagal $Y_i = X_i - r$, substitusikan $\bar{x} = \bar{y} + r$ sehingga $\hat{p}_{\text{MLE}} = \frac{r}{\bar{y}+r}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: ditetapkan target $r = 3$ sukses. Dari $n = 4$ sesi diperoleh total percobaan $x = (5, 7, 6, 6)$ sehingga $\bar{x} = 6$ dan $\hat{p}_{\text{MLE}} = 3/6 = 0{,}50$.</li>
    <li>Latihan 1: dengan $r = 2$ dan data jumlah gagal $y = (1, 3, 2, 2)$ untuk $n=4$, hitung MLE $p$ (jawaban: $\bar{y}=2$, $\hat{p} = 2/(2+2) = 0{,}50$).</li>
    <li>Latihan 2: satu amatan binomial negatif dengan $r=5$ membutuhkan $x=20$ percobaan; hitung MLE $p$ (jawaban: $\hat{p} = 5/20 = 0{,}25$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Parameter $r$ dianggap diketahui; pendugaan bersama $(r, p)$ yang memerlukan optimasi numerik tidak dibahas pada subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keluarga pendugaan proporsi bersama subbab A sampai C dan mengilustrasikan mengapa nilai penduga titik binomial dan binomial negatif identik saat dinyatakan sebagai total sukses dibagi total percobaan (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $n$ sebagai jumlah sukses per amatan alih-alih $r$.</li>
    <li>Salah menerapkan konvensi $x$ (total percobaan) dengan $y$ (jumlah gagal).</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Perbandingan kasus batas dan aturan henti pada pendugaan proporsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil MLE proporsi lintas eksperimen Bernoulli, binomial, geometrik, dan binomial negatif serta menangani kasus ekstrem nol sukses atau seluruh sukses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi kesamaan bentuk akhir total sukses dibagi total percobaan</li>
    <li>Menangani kasus batas $s=0$ atau $s=n$ secara matematis tepat</li>
    <li>Menyusun verifikasi nilai MLE dengan memeriksa domain parameter $[0,1]$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di keempat model proporsi, inti fungsi likelihood memiliki bentuk kernel $p^S (1-p)^F$ dengan $S$ menyatakan total sukses dan $F$ menyatakan total gagal. Prinsip bahwa bentuk kernel menentukan lokasi MLE merupakan gagasan kunci statistika parametrik (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi total sukses $S$ dan total gagal $F$ dari desain pengambilan data.</li>
    <li>Jika $S \gt 0$ dan $F \gt 0$, terapkan solusi interior $\hat{p}_{\text{MLE}} = \frac{S}{S+F}$.</li>
    <li>Jika $S = 0$ dan $F \gt 0$, amati bahwa $L(p)=(1-p)^F$ turun ketat pada $[0,1]$, sehingga $\hat{p}_{\text{MLE}} = 0$.</li>
    <li>Jika $S \gt 0$ dan $F = 0$, amati bahwa $L(p)=p^S$ naik ketat pada $[0,1]$, sehingga $\hat{p}_{\text{MLE}} = 1$.</li>
    <li>Pastikan selalu mengonfirmasi ruang parameter tertutup $[0,1]$ atau terbuka $(0,1)$ karena pada $(0,1)$ nilai batas bukan anggota domain.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dalam $n = 10$ uji prototipe, seluruh unit gagal ($S=0, F=10$). Pada domain terbuka $(0,1)$ MLE tidak tercapai, sedangkan pada $[0,1]$ diperoleh $\hat{p}_{\text{MLE}} = 0$.</li>
    <li>Latihan 1: sebuah uji binomial menghasilkan $S = 0, F = 25$; sebutkan nilai MLE pada $[0,1]$ dan alasan mengapa turunan pertama tidak dipakai (jawaban: $\hat{p} = 0$, karena fungsi turun ketat pada $[0,1]$ dan turunan pertama tak bernilai nol di interior).</li>
    <li>Latihan 2: rangkum kernel likelihood untuk 3 sampel geometrik dengan $x = (2, 1, 5)$ (jawaban: $S=3$, $F=5$, sehingga kernel $p^3(1-p)^5$ dan $\hat{p}=3/8=0{,}375$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas identifikasi titik maksimum likelihood; isu pengujian hipotesis dan penaksiran selang untuk proporsi ekstrem berada di luar Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan sintesis lintas skema proporsi sebelum beralih ke parameter laju dan vektor proporsi multinomial di Bab 8 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyatakan MLE tidak ada sama sekali pada data bernilai nol tanpa memeriksa apakah domain parameter tertutup $[0,1]$.</li>
    <li>Lupa bahwa solusi $\hat{p}=S/(S+F)$ hanya berlaku bila $S$ dan $F$ keduanya dihitung konsisten dari seluruh amatan.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 8: MLE Laju & Parameter Diskret: Poisson dan Multinomial</h2></summary>

<p><strong>Catatan:</strong> Penurunan penduga maksimum likelihood untuk laju kejadian, eksposur tak seragam, vektor proporsi multinomial, serta parameter diskret.</p>

  <details>
  <summary><h3>A. MLE parameter laju Poisson dari sampel acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood untuk parameter laju $\lambda$ pada sampel acak Poisson yang independen dan identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membentuk fungsi likelihood gabungan dari $n$ amatan cacah Poisson</li>
    <li>Menurunkan $\ell(\lambda)$ dan menyelesaikan persamaan skor terhadap $\lambda$</li>
    <li>Memeriksa turunan kedua dan kasus batas ketika seluruh amatan bernilai nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \text{Poisson}(\lambda)$ dengan $P(X_i=x) = e^{-\lambda}\lambda^x / x!$ untuk $x \in \{0,1,2,\dots\}$ dan parameter $\lambda \gt 0$ (atau $\lambda \ge 0$ bila diperluas). Pendugaan titik laju kejadian ini menjadi dasar model cacah parametrik (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\lambda) = \prod_{i=1}^n \frac{e^{-\lambda}\lambda^{x_i}}{x_i!} = \frac{e^{-n\lambda}\lambda^{\sum_{i=1}^n x_i}}{\prod_{i=1}^n x_i!}$.</li>
    <li>Ambil logaritma alami: $\ell(\lambda) = -n\lambda + \left(\sum_{i=1}^n x_i\right)\ln \lambda - \sum_{i=1}^n \ln(x_i!)$.</li>
    <li>Turunkan terhadap $\lambda$: $\ell'(\lambda) = -n + \frac{\sum_{i=1}^n x_i}{\lambda} = 0$.</li>
    <li>Selesaikan hingga diperoleh $\hat{\lambda}_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^n x_i = \bar{x}$.</li>
    <li>Uji turunan kedua: $\ell''(\lambda) = -\frac{\sum_{i=1}^n x_i}{\lambda^2} \lt 0$ untuk $\sum_{i=1}^n x_i \gt 0$, menegaskan maksimum global tunggal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: cacah panggilan masuk per menit selama 5 menit adalah $3, 5, 2, 4, 6$. Maka $\hat{\lambda}_{\text{MLE}} = (3+5+2+4+6)/5 = 4$ panggilan per menit.</li>
    <li>Latihan 1: cacah gangguan jaringan per hari selama 8 hari adalah $1, 0, 2, 3, 1, 0, 2, 3$; hitung MLE laju harian (jawaban: $\hat{\lambda} = 12/8 = 1{,}5$).</li>
    <li>Latihan 2: bila semua 6 amatan Poisson bernilai nol dan ruang parameter $\lambda \in [0,\infty)$, tentukan MLE $\lambda$ (jawaban: $L(\lambda)=e^{-6\lambda}$ turun ketat, sehingga $\hat{\lambda}=0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan penduga titik $\hat{\lambda}$ pada laju konstan; inferensi varians, sifat penduga, dan selang kepercayaan dibahas pada Buku 11 sampai 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa untuk Poisson, penduga MLE identik dengan penduga metode momen yang diturunkan pada Bab 3 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $\prod_{i=1}^n e^{-\lambda} = e^{-n\lambda}$ bukan $e^{-\lambda}$.</li>
    <li>Mengabaikan kondisi $\sum_{i=1}^n x_i = 0$ saat membagi dengan $\lambda$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. MLE laju Poisson dengan eksposur tidak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung MLE laju kejadian per satuan eksposur ketika setiap amatan diamati pada durasi waktu atau luas area $t_i$ yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merumuskan model $X_i \sim \text{Poisson}(\lambda t_i)$ dengan $t_i \gt 0$ diketahui</li>
    <li>Menurunkan $\hat{\lambda}_{\text{MLE}}$ berbobot eksposur</li>
    <li>Membandingkan hasil MLE terhadap rata-rata tak terbobot $X_i/t_i$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam penerapan praktis, pengamatan ke-$i$ sering memiliki eksposur $t_i \gt 0$ (misalnya jam operasi atau jumlah kilometer), sehingga $X_i \sim \text{Poisson}(\lambda t_i)$ independen untuk $i = 1,\dots,n$. Penurunan likelihood terboboti eksposur menjaga efisiensi pemanfaatan informasi sampel (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\lambda) = \prod_{i=1}^n \frac{e^{-\lambda t_i}(\lambda t_i)^{x_i}}{x_i!}$.</li>
    <li>Ambil log-likelihood dan buang suku konstan terhadap $\lambda$: $\ell(\lambda) = -\lambda \sum_{i=1}^n t_i + \left(\sum_{i=1}^n x_i\right)\ln \lambda$.</li>
    <li>Turunkan terhadap $\lambda$: $\ell'(\lambda) = -\sum_{i=1}^n t_i + \frac{\sum_{i=1}^n x_i}{\lambda} = 0$.</li>
    <li>Dapatkan $\hat{\lambda}_{\text{MLE}} = \frac{\sum_{i=1}^n x_i}{\sum_{i=1}^n t_i}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mesin A mencatat $x_1=4$ henti dalam $t_1=20$ jam dan mesin B mencatat $x_2=14$ henti dalam $t_2=80$ jam. Maka $\hat{\lambda}_{\text{MLE}} = (4+14)/(20+80) = 0{,}18$ henti per jam.</li>
    <li>Latihan 1: tiga ruas jalan mencatat kecelakaan $(x_1,t_1)=(2,10)$, $(x_2,t_2)=(5,25)$, dan $(x_3,t_3)=(3,15)$ (dalam satuan km); hitung MLE laju per km (jawaban: $\hat{\lambda} = 10/50 = 0{,}20$).</li>
    <li>Latihan 2: jika $(x_1,t_1)=(1,2)$ dan $(x_2,t_2)=(9,18)$, bandingkan $\hat{\lambda}_{\text{MLE}}$ dengan rata-rata tak terbobot dari $x_i/t_i$ (jawaban: keduanya sama yaitu $0{,}50$ karena kedua laju rasio bernilai sama).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas laju tunggal $\lambda$ dengan eksposur $t_i$ tetap dan diketahui; model regresi Poisson bukan bagian dari buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kasus binomial terkelompok pada Bab 7B yang sama-sama menggabungkan total kejadian dibagi total eksposur (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $\frac{1}{n}\sum_{i=1}^n \frac{x_i}{t_i}$ sebagai MLE padahal tidak membobot eksposur secara proporsional.</li>
    <li>Menyertakan $\ln t_i$ sebagai variabel yang diturunkan terhadap $\lambda$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. MLE vektor proporsi pada sebaran multinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood untuk vektor peluang $(p_1,\dots,p_k)$ dengan kendala jumlah sama dengan satu memakai pengali Lagrange.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi massa peluang multinomial dengan $k$ kategori</li>
    <li>Membentuk fungsi Lagrangian untuk kendala $\sum_{j=1}^k p_j = 1$</li>
    <li>Menyelesaikan sistem persamaan untuk mendapatkan $\hat{p}_j = x_j/n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika vektor cacah $(X_1,\dots,X_k) \sim \text{Multinomial}(n; p_1,\dots,p_k)$ memenuhi $\sum_{j=1}^k X_j = n$ serta kendala parameter $\sum_{j=1}^k p_j = 1$ dengan $p_j \ge 0$, optimasi terkendala dibutuhkan untuk memperoleh penduga titik tiap kategori (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis log-likelihood tanpa konstanta multinomial: $\ell(p_1,\dots,p_k) = \sum_{j=1}^k x_j \ln p_j$.</li>
    <li>Bentuk fungsi Lagrangian: $\mathcal{L}(p,\gamma) = \sum_{j=1}^k x_j \ln p_j - \gamma\left(\sum_{j=1}^k p_j - 1\right)$.</li>
    <li>Turunkan terhadap tiap $p_j$: $\frac{\partial \mathcal{L}}{\partial p_j} = \frac{x_j}{p_j} - \gamma = 0 \implies p_j = \frac{x_j}{\gamma}$.</li>
    <li>Substitusikan ke kendala $\sum_{j=1}^k p_j = 1$: $\frac{1}{\gamma}\sum_{j=1}^k x_j = 1 \implies \gamma = n$.</li>
    <li>Diperoleh $\hat{p}_{j,\text{MLE}} = \frac{x_j}{n}$ untuk setiap $j = 1,\dots,k$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari $n=100$ responden, frekuensi pilihan A, B, C adalah $(45, 35, 20)$. Maka $(\hat{p}_1,\hat{p}_2,\hat{p}_3) = (0{,}45,\, 0{,}35,\, 0{,}20)$.</li>
    <li>Latihan 1: empat kategori dalam sampel $n=80$ memiliki cacah $(12, 28, 24, 16)$; tentukan vektor MLE peluangnya (jawaban: $(0{,}15,\, 0{,}35,\, 0{,}30,\, 0{,}20)$).</li>
    <li>Latihan 2: periksa nilai pengali Lagrange $\gamma$ jika total pengamatan multinomial adalah $n=250$ (jawaban: $\gamma = 250$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan vektor penduga titik $\hat{p}$; matriks kovarians dan uji khi-kuadrat kecocokan berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengeneralisasi hasil Bernoulli dan binomial dari Bab 7 ke lebih dari dua kategori dengan kendala sederhana (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menurunkan $\ell(p)$ tanpa memasukkan kendala $\sum_{j=1}^k p_j = 1$ sehingga menghasilkan solusi tak terbatas.</li>
    <li>Lupa memverifikasi bahwa hasil $\sum_{j=1}^k \hat{p}_j$ tepat sama dengan 1.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Parametrisasi bebas kendala untuk model multinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi hasil MLE multinomial melalui eliminasi langsung $p_k = 1 - \sum_{j=1}^{k-1} p_j$ tanpa pengali Lagrange.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan ulang log-likelihood hanya dalam $k-1$ parameter bebas</li>
    <li>Menurunkan sistem $k-1$ persamaan skor terhadap $p_1,\dots,p_{k-1}$</li>
    <li>Membuktikan kesamaan hasil dengan metode pengali Lagrange</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena kendala $\sum_{j=1}^k p_j = 1$ bersifat linear, salah satu peluang (misalnya $p_k$) dapat dinyatakan dalam $k-1$ parameter bebas $p_1,\dots,p_{k-1}$. Pendekatan ini mengonfirmasi bahwa penduga maksimum bersifat bebas terhadap pilihan parametrisasi (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusikan $p_k = 1 - \sum_{m=1}^{k-1} p_m$ ke log-likelihood: $\ell = \sum_{j=1}^{k-1} x_j \ln p_j + x_k \ln\left(1 - \sum_{m=1}^{k-1} p_m\right)$.</li>
    <li>Untuk setiap $j = 1,\dots,k-1$, hitung $\frac{\partial \ell}{\partial p_j} = \frac{x_j}{p_j} - \frac{x_k}{p_k} = 0$.</li>
    <li>Dapatkan hubungan rasio $\frac{p_j}{x_j} = \frac{p_k}{x_k} = c$ konstan untuk semua $j$.</li>
    <li>Jumlahkan $p_j = c x_j$ atas $j = 1,\dots,k$ untuk menemukan $c = 1/n$, sehingga $\hat{p}_j = x_j/n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $k=3$ dengan $(x_1,x_2,x_3)=(20,30,50)$, persamaan $\frac{20}{p_1}=\frac{30}{p_2}=\frac{50}{1-p_1-p_2}$ memberi $p_1=0{,}20, p_2=0{,}30, p_3=0{,}50$.</li>
    <li>Latihan 1: gunakan substitusi $p_3 = 1-p_1-p_2$ untuk data $(x_1,x_2,x_3)=(10,15,25)$; nyatakan nilai rasio $p_1/p_3$ (jawaban: $10/25 = 0{,}40$).</li>
    <li>Latihan 2: bila $k=4$ kategori, berapa banyak parameter bebas yang perlu diturunkan (jawaban: $3$ parameter bebas).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kendala linear sederhana $\sum_{j=1}^k p_j = 1$ dengan asumsi $x_j \gt 0$ pada solusi interior.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan konsistensi antara eliminasi kendala dan pengali Lagrange pada subbab C (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa aturan rantai (tanda negatif) saat menurunkan $\ln(1 - p_1 - \dots - p_{k-1})$ terhadap $p_j$.</li>
    <li>Menerapkan pembagian $p_j/x_j$ saat ada kategori dengan frekuensi $x_j = 0$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. MLE peluang titik pada sebaran hipergeometrik (cacah populasi $N$ atau sukses $K$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan penduga maksimum likelihood diskret untuk parameter cacah populasi $K$ pada pengambilan sampel tanpa pemulihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi likelihood diskret hipergeometrik terhadap parameter bulat $K$</li>
    <li>Menggunakan rasio $L(K)/L(K-1)$ sebagai pengganti turunan</li>
    <li>Mengenali kemungkinan dua nilai maksimum diskret bersebelahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $x$ menyatakan jumlah benda bertanda dalam sampel berukuran $n$ tanpa pemulihan dari populasi berukuran $N$ diketahui yang memuat $K$ benda bertanda, dengan $K \in \{x, x+1, \dots, N-n+x\}$. Karena $K$ bilangan bulat, kalkulus turunan tidak dapat dipakai sehingga digunakan uji rasio likelihood berurutan (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(K) = \frac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$.</li>
    <li>Bentuk rasio $R(K) = \frac{L(K)}{L(K-1)} = \frac{K(N-K-n+x+1)}{(K-x)(N-K+1)}$.</li>
    <li>Selesaikan ketidaksamaan $R(K) \ge 1$ untuk memperoleh $K \le \frac{(N+1)x}{n}$.</li>
    <li>Ambil bilangan bulat terbesar $\hat{K}_{\text{MLE}} = \lfloor \frac{(N+1)x}{n} \rfloor$; bila $\frac{(N+1)x}{n}$ bilangan bulat tepat, maka $\hat{K}$ dan $\hat{K}-1$ sama-sama memaksimumkan $L(K)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: $N=20$, $n=5$, diperoleh $x=2$. Hitung $(21)(2)/5 = 8{,}4$, sehingga $\hat{K}_{\text{MLE}} = \lfloor 8{,}4 \rfloor = 8$.</li>
    <li>Latihan 1: bila $N=30$, $n=6$, $x=2$, hitung MLE parameter $K$ (jawaban: $(31)(2)/6 = 10{,}33$, sehingga $\hat{K} = 10$).</li>
    <li>Latihan 2: bila $N=19$, $n=4$, $x=1$, tentukan nilai MLE $K$ dan periksa apakah terdapat dua solusi (jawaban: $(20)(1)/4 = 5$ bulat tepat, maka $\hat{K} = 4$ dan $5$ sama-sama maksimum).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pendugaan parameter $K$ ketika $N$ diketahui; pendugaan $N$ (tangkap-tangkap ulang) dapat dicatat sebagai analogi tanpa memperluas ke selang kepercayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa prinsip MLE tetap berlaku pada parameter diskret tanpa mengandalkan turunan (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencoba menurunkan fungsi faktorial terhadap $K$ seolah-olah $K$ variabel kontinu.</li>
    <li>Lupa mengecek apakah $(N+1)x/n$ bernilai bulat tepat sehingga melewatkan solusi ganda.</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Verifikasi numerik dan penanganan frekuensi nol pada data cacah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan dan konsistensi hasil MLE untuk sebaran Poisson dan multinomial saat dijumpai kategori berfrekuensi nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa total peluang dan non-negativitas hasil MLE multinomial</li>
    <li>Menangani kategori dengan $x_j = 0$ secara ketat pada domain tertutup</li>
    <li>Menyusun contoh verifikasi perbandingan nilai likelihood di sekitar titik optimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data cacah riil, tidak jarang muncul kategori multinomial atau interval waktu Poisson bernilai nol. Verifikasi langsung terhadap nilai fungsi likelihood asli memastikan bahwa penduga batas benar-benar memaksimumkan peluang data (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah semua $x_j \ge 0$ dan tidak ada nilai negatif atau pecahan yang salah ketik.</li>
    <li>Untuk kategori $x_j = 0$ pada multinomial, tetapkan $\hat{p}_j = 0$ dengan konvensi $0^0 = 1$ sehingga suku tersebut tidak membatalkan likelihood.</li>
    <li>Bandingkan nilai $\ell(\hat{\theta})$ dengan sedikit gangguan $\ell(\hat{\theta} \pm \delta)$ di dalam domain yang sah untuk memastikan nilai tertinggi.</li>
    <li>Dokumentasikan apakah $\hat{\theta}$ terletak pada titik interior atau batas ruang parameter.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: data multinomial $n=50$ dengan $(x_1,x_2,x_3)=(30,20,0)$ memberi $\hat{p}=(0{,}60, 0{,}40, 0)$. Menggeser $\hat{p}_3$ menjadi $0{,}01$ menurunkan nilai likelihood dari $0{,}6^{30}0{,}4^{20}$ ke nilai lebih kecil.</li>
    <li>Latihan 1: hitung $\hat{p}_{\text{MLE}}$ untuk data $(12, 0, 8)$ (jawaban: $(0{,}60,\, 0,\, 0{,}40)$).</li>
    <li>Latihan 2: pada 4 amatan Poisson $(0, 0, 0, 0)$, jelaskan nilai $\hat{\lambda}$ pada ruang $[0,\infty)$ (jawaban: $\hat{\lambda}=0$ sebagai batas bawah karena $L(\lambda)=e^{-4\lambda}$ mencapai nilai maksimum $1$ di $\lambda=0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemulusan Laplace atau prior Bayesian yang berada di luar kerangka MLE klasik Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok pendugaan parameter diskret pada Bab 7 dan 8 sebelum memasuki pendugaan rerata dan varians kontinu di Bab 9 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $\ln 0$ berarti likelihood menjadi tak terdefinisi dan membuang kategori bernilai nol dari total $n$.</li>
    <li>Tidak memeriksa ulang bahwa jumlah seluruh $\hat{p}_j$ sama dengan $1$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 9: MLE Rerata dan Varians Normal</h2></summary>

<p><strong>Catatan:</strong> Penurunan penduga maksimum likelihood rerata dan varians Normal baik secara terpisah maupun serempak beserta pembuktian maksimum global.</p>

  <details>
  <summary><h3>A. MLE rerata Normal saat varians diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood untuk parameter lokasi $\mu$ dari sampel acak Normal dengan varians $\sigma^2$ yang diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membentuk fungsi likelihood dari sampel acak $X_1,\dots,X_n \sim N(\mu,\sigma^2)$</li>
    <li>Menurunkan persamaan skor terhadap $\mu$ dan memperoleh $\bar{X}$</li>
    <li>Memeriksa bahwa $\hat{\mu}_{\text{MLE}}$ tidak bergantung pada nilai $\sigma^2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} N(\mu, \sigma^2)$ dengan $\mu \in \mathbb{R}$ tidak diketahui dan $\sigma^2 \gt 0$ diketahui, fungsi kerapatan tiap amatan adalah $f(x_i;\mu) = (2\pi\sigma^2)^{-1/2} \exp\left(-\frac{(x_i-\mu)^2}{2\sigma^2}\right)$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\mu) = (2\pi\sigma^2)^{-n/2} \exp\left(-\frac{1}{2\sigma^2}\sum_{i=1}^n (x_i-\mu)^2\right)$.</li>
    <li>Ambil log-likelihood: $\ell(\mu) = -\frac{n}{2}\ln(2\pi\sigma^2) - \frac{1}{2\sigma^2}\sum_{i=1}^n (x_i-\mu)^2$.</li>
    <li>Turunkan terhadap $\mu$: $\ell'(\mu) = \frac{1}{\sigma^2}\sum_{i=1}^n (x_i-\mu) = 0$.</li>
    <li>Selesaikan hingga diperoleh $\hat{\mu}_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^n x_i = \bar{x}$.</li>
    <li>Periksa turunan kedua: $\ell''(\mu) = -\frac{n}{\sigma^2} \lt 0$ untuk seluruh $\mu \in \mathbb{R}$, memastikan maksimum global.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari sampel berukuran 5 berupa $10, 12, 11, 14, 13$ dari sebaran Normal dengan $\sigma^2=4$, diperoleh $\hat{\mu}_{\text{MLE}} = 60/5 = 12$.</li>
    <li>Latihan 1: sampel $n=4$ dari $N(\mu, 9)$ adalah $21, 19, 24, 20$; hitung MLE $\mu$ (jawaban: $\hat{\mu} = 84/4 = 21$).</li>
    <li>Latihan 2: apakah nilai $\hat{\mu}_{\text{MLE}}$ berubah bila $\sigma^2$ diketahui diganti dari $9$ menjadi $25$ (jawaban: tidak berubah, tetap $\bar{x}$ karena $\sigma^2$ hanya menjadi pengali konstan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan penduga titik $\hat{\mu}$; selang kepercayaan $z$ dan uji hipotesis rerata dibahas pada buku terpisah (Buku 12 sampai 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa memaksimumkan likelihood Normal setara dengan meminimumkan jumlah kuadrat galat $\sum_{i=1}^n (x_i-\mu)^2$ (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Keliru mempertahankan tanda minus saat menurunkan $(x_i-\mu)^2$ terhadap $\mu$.</li>
    <li>Membagi jumlah data dengan $n-1$ alih-alih $n$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. MLE varians Normal saat rerata diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood untuk varians $\sigma^2$ dari sampel acak Normal ketika parameter rerata $\mu_0$ diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih parametrisasi $v = \sigma^2 \gt 0$ agar penurunan aljabar lebih ringkas</li>
    <li>Menurunkan $\ell(v)$ terhadap $v$ dan mendapatkan jumlah kuadrat deviasi terhadap $\mu_0$</li>
    <li>Membedakan pembagi $n$ terhadap kasus $\mu$ tak diketahui</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} N(\mu_0, v)$ dengan $\mu_0$ diketahui dan parameter $v = \sigma^2 \gt 0$ yang akan diduga. Memperlakukan $v$ sebagai satu variabel tunggal menghindari kekeliruan turunan rantai (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(v) = -\frac{n}{2}\ln(2\pi) - \frac{n}{2}\ln v - \frac{1}{2v}\sum_{i=1}^n (x_i - \mu_0)^2$.</li>
    <li>Turunkan terhadap $v$: $\ell'(v) = -\frac{n}{2v} + \frac{1}{2v^2}\sum_{i=1}^n (x_i - \mu_0)^2 = 0$.</li>
    <li>Kalikan kedua ruas dengan $2v^2$: $-nv + \sum_{i=1}^n (x_i - \mu_0)^2 = 0$.</li>
    <li>Diperoleh $\hat{v}_{\text{MLE}} = \hat{\sigma}^2_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^n (x_i - \mu_0)^2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dengan $\mu_0 = 50$ diketahui dan sampel $48, 52, 51, 49$, jumlah kuadrat deviasi adalah $(-2)^2+2^2+1^2+(-1)^2 = 10$, sehingga $\hat{\sigma}^2_{\text{MLE}} = 10/4 = 2{,}5$.</li>
    <li>Latihan 1: bila $\mu_0 = 10$ diketahui dan sampel berukuran 5 adalah $8, 12, 10, 9, 11$, hitung MLE varians (jawaban: $(4+4+0+1+1)/5 = 2{,}0$).</li>
    <li>Latihan 2: bila seluruh amatan tepat sama dengan $\mu_0$, jelaskan nilai MLE pada domain $v \gt 0$ (jawaban: tidak tercapai di $v \gt 0$ karena $L(v) \propto v^{-n/2}$ terus membesar saat $v \to 0^+$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung penduga titik $\hat{\sigma}^2$; pembuktian bahwa penduga ini tak bias saat $\mu_0$ diketahui adalah materi Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung sebelum menurunkan MLE bersama $(\mu, \sigma^2)$ pada subbab C (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengganti $\mu_0$ yang sudah diketahui dengan $\bar{x}$.</li>
    <li>Salah memakai pembagi $n-1$ alih-alih $n$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. MLE bersama rerata dan varians Normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan secara serempak penduga maksimum likelihood $(\hat{\mu}, \hat{\sigma}^2)$ menggunakan turunan parsial serta memverifikasi maksimum global.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis fungsi log-likelihood dua peubah $\ell(\mu, v)$ dengan $v = \sigma^2 \gt 0$</li>
    <li>Menyelesaikan sistem dua persamaan skor secara berurutan</li>
    <li>Memverifikasi maksimum global melalui pendekatan profil likelihood</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam situasi paling umum, baik $\mu \in \mathbb{R}$ maupun $v = \sigma^2 \gt 0$ tidak diketahui pada $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} N(\mu, v)$. Penyelesaian sistem dua persamaan parsial memberikan sepasang penduga titik serempak (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(\mu, v) = -\frac{n}{2}\ln(2\pi) - \frac{n}{2}\ln v - \frac{1}{2v}\sum_{i=1}^n (x_i-\mu)^2$.</li>
    <li>Selesaikan $\frac{\partial \ell}{\partial \mu} = \frac{1}{v}\sum_{i=1}^n (x_i-\mu) = 0$, sehingga $\hat{\mu} = \bar{x}$ untuk setiap $v \gt 0$.</li>
    <li>Substitusikan $\mu = \bar{x}$ ke $\frac{\partial \ell}{\partial v} = -\frac{n}{2v} + \frac{1}{2v^2}\sum_{i=1}^n (x_i-\bar{x})^2 = 0$.</li>
    <li>Diperoleh $\hat{v}_{\text{MLE}} = \hat{\sigma}^2_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^n (x_i-\bar{x})^2$.</li>
    <li>Buktikan maksimum global: untuk $v$ tetap, $\sum(x_i-\mu)^2 \ge \sum(x_i-\bar{x})^2$; lalu fungsi profil $\ell(\bar{x}, v)$ cekung ketat pada $v \gt 0$ di titik $\hat{v}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sampel $n=5$ adalah $4, 6, 8, 10, 12$. Diperoleh $\hat{\mu} = 8$ dan $\sum (x_i-8)^2 = 16+4+0+4+16 = 40$, sehingga $\hat{\sigma}^2_{\text{MLE}} = 40/5 = 8$.</li>
    <li>Latihan 1: hitung MLE $(\hat{\mu}, \hat{\sigma}^2)$ untuk data $2, 4, 4, 6$ (jawaban: $\hat{\mu} = 4$ dan $\hat{\sigma}^2 = (4+0+0+4)/4 = 2$).</li>
    <li>Latihan 2: jika seluruh $n=5$ data bernilai sama yaitu $7$, nyatakan kendala yang muncul pada MLE varians (jawaban: $\sum (x_i-\bar{x})^2 = 0$ sehingga $\hat{\sigma}^2 \to 0^+$ dan tidak tercapai di domain $v \gt 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi pembagi $n-1$ untuk ketakbiasan varians sampel maupun selang kepercayaan $t$ dan $\chi^2$ yang masuk Buku 11 sampai 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa $\hat{\sigma}^2_{\text{MLE}} = \frac{n-1}{n}S^2$ secara aljabar sama dengan penduga metode momen pada Bab 4 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap varians sampel tak bias $S^2$ dengan pembagi $n-1$ adalah MLE.</li>
    <li>Hanya memeriksa turunan parsial kedua di titik stasioner tanpa memeriksa bahwa $\hat{\mu}=\bar{x}$ meminimumkan kuadrat untuk semua $v \gt 0$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Verifikasi titik maksimum melalui log-likelihood profil dan matriks Hessian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan bahwa titik stasioner $(\bar{x}, \hat{v})$ benar-benar maksimum global dengan memadukan pemeriksaan Hessian dan argumen profil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung keempat elemen matriks Hessian $\ell(\mu, v)$ pada titik kritis</li>
    <li>Memeriksa determinan dan tanda elemen diagonal untuk syarat definit negatif</li>
    <li>Menjelaskan keuntungan argumen profil untuk menjamin maksimum global</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada optimasi dua parameter, syarat turunan pertama saja tidak menjamin maksimum. Pemeriksaan matriks Hessian definit negatif menjamin maksimum lokal, sedangkan argumen log-likelihood profil memperkuat kepastian maksimum global pada seluruh setengah bidang $\mathbb{R} \times (0,\infty)$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $\frac{\partial^2 \ell}{\partial \mu^2} = -\frac{n}{v}$, $\frac{\partial^2 \ell}{\partial \mu \partial v} = -\frac{1}{v^2}\sum_{i=1}^n (x_i-\mu)$, dan $\frac{\partial^2 \ell}{\partial v^2} = \frac{n}{2v^2} - \frac{1}{v^3}\sum_{i=1}^n (x_i-\mu)^2$.</li>
    <li>Evaluasi di $(\bar{x}, \hat{v})$ dengan $\sum (x_i-\bar{x})^2 = n\hat{v}$: turunan silang menjadi $0$, $\ell_{\mu\mu} = -\frac{n}{\hat{v}} \lt 0$, dan $\ell_{vv} = -\frac{n}{2\hat{v}^2} \lt 0$.</li>
    <li>Determinan Hessian bernilai $\det(H) = \frac{n^2}{2\hat{v}^3} \gt 0$ dengan $\ell_{\mu\mu} \lt 0$, membuktikan matriks definit negatif.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $n=10$ dan $\hat{v}=4$, elemen diagonal Hessian adalah $\ell_{\mu\mu} = -2{,}5$ dan $\ell_{vv} = -10/32 = -0{,}3125$, dengan turunan silang $0$ dan $\det(H) = 0{,}78125 \gt 0$.</li>
    <li>Latihan 1: hitung $\ell_{\mu\mu}$ dan $\ell_{vv}$ pada titik stasioner bila $n=8$ dan $\hat{v}=2$ (jawaban: $\ell_{\mu\mu} = -4$ dan $\ell_{vv} = -1$).</li>
    <li>Latihan 2: mengapa turunan silang $\ell_{\mu v}$ tepat bernilai nol di $(\bar{x}, \hat{v})$ (jawaban: karena $\sum_{i=1}^n (x_i-\bar{x}) = 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis sifat asimtotik dari invers negatif Hessian (informasi Fisher) dipelajari pada Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penurunan formal subbab C dengan pembuktian ketunggalan dan optimalitas (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengevaluasi kembali $\sum(x_i-\mu)^2 = n\hat{v}$ ke dalam $\ell_{vv}$, sehingga salah menyimpulkan tanda $\ell_{vv}$.</li>
    <li>Mengira determinan Hessian positif sudah cukup tanpa mengecek tanda elemen diagonal $\ell_{\mu\mu} \lt 0$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Perbandingan aljabar MLE terhadap varians sampel dan efek ukuran sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur selisih numerik antara $\hat{\sigma}^2_{\text{MLE}}$ dan $S^2$ untuk berbagai ukuran sampel $n$ serta menafsirkan implikasinya dalam pendugaan titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan hubungan tepat $\hat{\sigma}^2_{\text{MLE}} = \frac{n-1}{n}S^2$</li>
    <li>Menghitung persentase perbedaan relatif terhadap $S^2$ untuk sampel kecil dan besar</li>
    <li>Menyimpulkan alasan pelaporan eksplisit pembagi $n$ atau $n-1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun secara teori $\hat{\sigma}^2_{\text{MLE}}$ membagi dengan $n$ dan varians sampel lazim $S^2$ membagi dengan $n-1$, keduanya terhubung oleh rasio $\frac{\hat{\sigma}^2_{\text{MLE}}}{S^2} = \frac{n-1}{n}$. Kesadaran akan selisih ini penting saat membaca keluaran perangkat lunak statistika (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $S^2 = \frac{1}{n-1}\sum_{i=1}^n (x_i-\bar{x})^2$ dan $\hat{\sigma}^2_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^n (x_i-\bar{x})^2$.</li>
    <li>Hitung rasio $\frac{\hat{\sigma}^2_{\text{MLE}}}{S^2} = 1 - \frac{1}{n}$ untuk ukuran sampel yang diberikan.</li>
    <li>Evaluasi selisih relatif: sebesar $1/n$ (misalnya $20\%$ untuk $n=5$, tetapi hanya $1\%$ untuk $n=100$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $n=10$ dan $S^2=20$, maka $\hat{\sigma}^2_{\text{MLE}} = \frac{9}{10}(20) = 18$ (selisih relatif $10\%$).</li>
    <li>Latihan 1: jika $n=25$ dan $S^2=50$, hitung $\hat{\sigma}^2_{\text{MLE}}$ (jawaban: $\frac{24}{25}(50) = 48$).</li>
    <li>Latihan 2: pada ukuran sampel berapa rasio $\hat{\sigma}^2_{\text{MLE}}/S^2$ mencapai tepat $0{,}98$ (jawaban: $n = 50$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan rumus dan selisih aljabar; penilaian mana yang lebih baik menurut bias atau galat kuadrat tengah dibahas pada Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 9 dan penghubung ke sifat invariansi simpangan baku $\hat{\sigma}_{\text{MLE}} = \sqrt{\hat{\sigma}^2_{\text{MLE}}}$ di Bab 12 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap perbedaan $n$ dan $n-1$ selalu dapat diabaikan bahkan pada sampel sangat kecil ($n \le 10$).</li>
    <li>Salah menuliskan rasio menjadi $\frac{n}{n-1}S^2$ alih-alih $\frac{n-1}{n}S^2$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 10: MLE Kontinu Miring: Eksponensial, Laplace, dan Model Positif</h2></summary>

<p><strong>Catatan:</strong> Penurunan penduga maksimum likelihood untuk model kontinu miring dan tak terdiferensiasi seperti Eksponensial, Laplace, dan Rayleigh.</p>

  <details>
  <summary><h3>A. MLE laju pada sebaran Eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood parameter laju $\lambda$ dan membedakannya secara tegas dari parametrisasi skala $\beta = 1/\lambda$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi likelihood sebaran Eksponensial($\lambda$) untuk $x_i \gt 0$</li>
    <li>Menurunkan $\hat{\lambda}_{\text{MLE}} = 1/\bar{x}$ dan memverifikasi kecekungan</li>
    <li>Membedakan konvensi laju $\lambda e^{-\lambda x}$ dengan konvensi skala $\frac{1}{\beta}e^{-x/\beta}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada parametrisasi laju, $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \text{Exp}(\lambda)$ memiliki kerapatan $f(x;\lambda) = \lambda e^{-\lambda x}$ untuk $x \gt 0$ dan $\lambda \gt 0$. Pada parametrisasi skala $\beta = 1/\lambda$, kerapatannya menjadi $f(x;\beta) = \frac{1}{\beta}e^{-x/\beta}$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\lambda) = \lambda^n \exp\left(-\lambda \sum_{i=1}^n x_i\right)$ untuk $\lambda \gt 0$.</li>
    <li>Ambil log-likelihood: $\ell(\lambda) = n\ln \lambda - \lambda \sum_{i=1}^n x_i$.</li>
    <li>Selesaikan $\ell'(\lambda) = \frac{n}{\lambda} - \sum_{i=1}^n x_i = 0$, sehingga $\hat{\lambda}_{\text{MLE}} = \frac{n}{\sum_{i=1}^n x_i} = \frac{1}{\bar{x}}$.</li>
    <li>Periksa $\ell''(\lambda) = -\frac{n}{\lambda^2} \lt 0$ untuk seluruh $\lambda \gt 0$, menjamin maksimum global.</li>
    <li>Dalam parametrisasi skala $\beta$, penurunan langsung memberi $\hat{\beta}_{\text{MLE}} = \bar{x}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: waktu antar kedatangan (menit) adalah $2, 5, 3, 6$. Maka $\bar{x} = 4$ menit sehingga $\hat{\lambda}_{\text{MLE}} = 0{,}25$ kedatangan per menit dan $\hat{\beta}_{\text{MLE}} = 4$ menit.</li>
    <li>Latihan 1: lima masa pakai komponen (dalam jam) adalah $10, 14, 8, 12, 16$; hitung MLE laju kerusakan $\lambda$ (jawaban: $\bar{x}=12$, sehingga $\hat{\lambda} = 1/12 \approx 0{,}0833$ per jam).</li>
    <li>Latihan 2: bila total waktu dari $n=8$ amatan adalah $40$ jam, tentukan MLE parameter skala $\beta$ (jawaban: $\hat{\beta} = 40/8 = 5$ jam).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sebaran Eksponensial satu parameter dengan batas bawah $0$; Eksponensial tergeser dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa $\hat{\lambda}_{\text{MLE}} = 1/\bar{x}$ dan $\hat{\beta}_{\text{MLE}} = \bar{x}$ langsung mencerminkan sifat invariansi MLE (Bab 12) serta selaras dengan hasil metode momen Bab 3 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar antara konvensi laju $\lambda$ dan skala $\beta$ saat membaca tabel atau perangkat lunak.</li>
    <li>Lupa bahwa $\sum_{i=1}^n x_i \gt 0$ wajib dipenuhi agar MLE berhingga.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. MLE parameter lokasi pada sebaran Laplace (Eksponensial Ganda)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood parameter lokasi $\theta$ sebaran Laplace dengan meminimumkan jumlah simpangan mutlak menggunakan median sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi log-likelihood sebaran Laplace dengan skala $b$ diketahui</li>
    <li>Menghubungkan maksimasi likelihood dengan minimasi $\sum_{i=1}^n |x_i - \theta|$</li>
    <li>Membedakan kasus $n$ ganjil (median tunggal) dan $n$ genap (selang median)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran Laplace dengan lokasi $\theta \in \mathbb{R}$ dan skala $b \gt 0$ diketahui memiliki kerapatan $f(x;\theta) = \frac{1}{2b}\exp\left(-\frac{|x-\theta|}{b}\right)$. Karena fungsi nilai mutlak tidak terdiferensiasi di titik $x_i$, optimasi dilakukan lewat sifat garis potong linear sepotong-sepotong (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(\theta) = -n\ln(2b) - \frac{1}{b}\sum_{i=1}^n |x_i - \theta|$.</li>
    <li>Maksimasi $\ell(\theta)$ ekuivalen dengan meminimumkan $g(\theta) = \sum_{i=1}^n |x_i - \theta|$.</li>
    <li>Urutkan sampel menjadi $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$; kemiringan $g'(\theta)$ pada tiap selang sama dengan jumlah data di kiri $\theta$ dikurangi jumlah data di kanan $\theta$.</li>
    <li>Untuk $n = 2k+1$ ganjil, minimum tunggal tercapai di median $\hat{\theta}_{\text{MLE}} = x_{(k+1)}$.</li>
    <li>Untuk $n = 2k$ genap, $g(\theta)$ bernilai konstan minimum di seluruh selang $[x_{(k)}, x_{(k+1)}]$ sehingga setiap titik di selang tersebut adalah MLE.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sampel $3, 1, 9, 4, 2$ diurutkan menjadi $1, 2, 3, 4, 9$. Maka $\hat{\theta}_{\text{MLE}} = x_{(3)} = 3$ (berbeda dari rata-rata $3{,}8$).</li>
    <li>Latihan 1: tentukan MLE parameter lokasi $\theta$ sebaran Laplace dari data $7, 2, 5, 11, 4$ (jawaban: data terurut $2, 4, 5, 7, 11$, sehingga $\hat{\theta} = 5$).</li>
    <li>Latihan 2: tentukan himpunan seluruh MLE $\theta$ untuk data $1, 4, 6, 10$ (jawaban: selang tertutup $[4, 6]$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan titik lokasi $\theta$; perbandingan ketahanan terhadap pencilan (robustness) dianalisis secara mendalam pada mata kuliah lanjutan di luar Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam antara MLE Normal (rata-rata sampel) dan MLE Laplace (median sampel) (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencoba menyamakan turunan terhadap $\theta$ dengan nol seolah $|x_i-\theta|$ mulus di seluruh titik.</li>
    <li>Mengira MLE selalu tunggal pada data berukuran genap.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. MLE bersama lokasi dan skala pada sebaran Laplace</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan secara berurutan MLE $(\hat{\theta}, \hat{b})$ sebaran Laplace saat kedua parameter lokasi dan skala tidak diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun log-likelihood dua parameter $\ell(\theta, b)$ dengan $b \gt 0$</li>
    <li>Menunjukkan bahwa $\hat{\theta}$ tetap berupa median sampel untuk setiap $b \gt 0$</li>
    <li>Menurunkan $\hat{b}_{\text{MLE}}$ sebagai rata-rata simpangan mutlak terhadap median</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika baik $\theta \in \mathbb{R}$ maupun $b \gt 0$ tidak diketahui, maksimasi serempak $\ell(\theta, b) = -n\ln(2b) - \frac{1}{b}\sum_{i=1}^n |x_i-\theta|$ dapat dipecah menjadi dua tahap karena $\theta$ hanya muncul di dalam jumlah simpangan mutlak (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk $b \gt 0$ tetap, minimalkan $\sum_{i=1}^n |x_i-\theta|$ sehingga diperoleh $\hat{\theta} = \text{median}(x_1,\dots,x_n)$.</li>
    <li>Substitusikan $\hat{\theta}$ ke log-likelihood untuk memperoleh profil $\ell(\hat{\theta}, b) = -n\ln(2) - n\ln b - \frac{1}{b}\sum_{i=1}^n |x_i-\hat{\theta}|$.</li>
    <li>Turunkan terhadap $b$: $\frac{d}{db}\ell(\hat{\theta}, b) = -\frac{n}{b} + \frac{1}{b^2}\sum_{i=1}^n |x_i-\hat{\theta}| = 0$.</li>
    <li>Diperoleh $\hat{b}_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^n |x_i - \hat{\theta}|$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari data terurut $1, 2, 3, 4, 9$, diperoleh $\hat{\theta} = 3$. Simpangan mutlaknya adalah $2, 1, 0, 1, 6$, sehingga $\hat{b}_{\text{MLE}} = 10/5 = 2$.</li>
    <li>Latihan 1: hitung $(\hat{\theta}, \hat{b})$ untuk data $2, 5, 6, 8, 9$ (jawaban: $\hat{\theta} = 6$, simpangan mutlak $4,1,0,2,3$, maka $\hat{b} = 10/5 = 2$).</li>
    <li>Latihan 2: pada data genap $1, 4, 6, 10$, apakah nilai $\sum |x_i - \hat{\theta}|$ bergantung pada pilihan $\hat{\theta} \in [4,6]$ (jawaban: tidak, nilainya tetap $(3+0+2+6)=11$ sehingga $\hat{b} = 2{,}75$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan penduga titik bersama; sifat distribusi sampel kecil $\hat{b}$ berada di luar Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan gagasan profil likelihood dari Bab 9D dengan optimasi tak terdiferensiasi pada Bab 10B (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $\hat{b}$ memakai simpangan mutlak terhadap rata-rata $\bar{x}$ alih-alih median $\hat{\theta}$.</li>
    <li>Lupa bahwa untuk data genap seluruh titik pada selang median memberi nilai $\hat{b}$ yang persis sama.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. MLE sebaran Rayleigh dan sebaran setengah normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood parameter skala untuk sebaran kontinu positif tak simetris Rayleigh dan setengah normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi likelihood sebaran Rayleigh($\sigma$) untuk $x_i \gt 0$</li>
    <li>Menurunkan $\hat{\sigma}_{\text{MLE}}$ dalam bentuk akar rerata kuadrat</li>
    <li>Membandingkan hasil MLE terhadap metode momen yang melibatkan faktor $\sqrt{\pi/2}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran Rayleigh dengan parameter skala $\sigma \gt 0$ memiliki kerapatan $f(x;\sigma) = \frac{x}{\sigma^2}\exp\left(-\frac{x^2}{2\sigma^2}\right)$ untuk $x \gt 0$. Sebaran ini lazim memodelkan magnitudo vektor acak dua dimensi (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(\sigma) = \sum_{i=1}^n \ln x_i - 2n\ln \sigma - \frac{1}{2\sigma^2}\sum_{i=1}^n x_i^2$.</li>
    <li>Gunakan substitusi $u = \sigma^2 \gt 0$: $\ell(u) = C - n\ln u - \frac{1}{2u}\sum_{i=1}^n x_i^2$.</li>
    <li>Turunkan terhadap $u$: $\ell'(u) = -\frac{n}{u} + \frac{1}{2u^2}\sum_{i=1}^n x_i^2 = 0$, sehingga $\hat{u} = \frac{1}{2n}\sum_{i=1}^n x_i^2$.</li>
    <li>Ambil akar kuadrat: $\hat{\sigma}_{\text{MLE}} = \sqrt{\frac{1}{2n}\sum_{i=1}^n x_i^2}$.</li>
    <li>Untuk setengah normal $f(x;\sigma) = \frac{\sqrt{2}}{\sigma\sqrt{\pi}}\exp\left(-\frac{x^2}{2\sigma^2}\right)$, diperoleh $\hat{\sigma}_{\text{MLE}} = \sqrt{\frac{1}{n}\sum_{i=1}^n x_i^2}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: tiga amatan Rayleigh adalah $x = (2, 4, 4)$, sehingga $\sum x_i^2 = 4+16+16 = 36$ dan $\hat{\sigma}_{\text{MLE}} = \sqrt{36/6} = \sqrt{6} \approx 2{,}449$.</li>
    <li>Latihan 1: empat amatan Rayleigh adalah $x = (1, 3, 2, 2)$; hitung MLE $\sigma$ (jawaban: $\sum x_i^2 = 18$, $\hat{\sigma} = \sqrt{18/8} = 1{,}5$).</li>
    <li>Latihan 2: untuk data setengah normal $x = (3, 4)$, hitung MLE $\sigma$ (jawaban: $\sum x_i^2 = 25$, $\hat{\sigma} = \sqrt{25/2} \approx 3{,}536$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan MLE satu parameter skala; pengujian kecocokan model tidak dibahas dalam buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa dalam keluarga kontinu miring, penduga MLE sering lebih ringkas daripada penduga metode momen (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa faktor $2$ di penyebut pada rumus Rayleigh karena keliru menurunkan $-2n\ln\sigma$.</li>
    <li>Menyatukan koefisien $\sqrt{1/(2n)}$ Rayleigh dengan $\sqrt{1/n}$ milik setengah normal.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Perbandingan struktur fungsi skor pada model miring dan tak terdiferensiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kapan kalkulus turunan langsung berhasil (Eksponensial, Rayleigh) dan kapan analisis geometri/monotonisitas diperlukan (Laplace).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengelompokkan model kontinu berdasarkan keterdiferensialan log-likelihood</li>
    <li>Mengidentifikasi peranan statistik ringkas $\bar{x}$, median, dan rerata kuadrat</li>
    <li>Merumuskan langkah pemeriksaan awal sebelum memilih teknik optimasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga contoh utama pada Bab 10 menegaskan bahwa sifat analitis $\ell(\theta)$ menentukan teknik optimasi terbaik. Mengenali struktur fungsi sejak awal mencegah kesalahan penerapan turunan di titik patah (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah dukungan $x$ bergantung pada parameter $\theta$ (bila ya, lanjutkan ke teknik Bab 11).</li>
    <li>Periksa apakah $\ell(\theta)$ terdiferensiasi dua kali di seluruh interior ruang parameter.</li>
    <li>Jika mulus dan cekung ketat (Eksponensial, Rayleigh, setengah normal), selesaikan $\ell'(\theta)=0$ dan verifikasi $\ell''(\theta)\lt 0$.</li>
    <li>Jika memuat nilai mutlak $|x_i-\theta|$ (Laplace), gunakan sifat perubahan tanda kemiringan kiri dan kanan di titik-titik urutan $x_{(i)}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bandingkan dua amatan positif $x=(1, 9)$. Rata-ratanya $5$ (skala Eksponensial), mediannya $5$ (lokasi Laplace bila $n$ ganjil ditambah titik $5$), dan akar rerata setengah kuadratnya $\sqrt{(1+81)/2}=\sqrt{41}$ (skala Rayleigh).</li>
    <li>Latihan 1: sebutkan teknik optimasi yang tepat untuk mencari MLE $\theta$ pada $f(x;\theta) = \frac{1}{2}\exp(-|x-\theta|)$ (jawaban: analisis kemiringan fungsi jumlah simpangan mutlak/median sampel, bukan turunan pertama).</li>
    <li>Latihan 2: pada data Eksponensial positif $x=(2, 2, 2)$, jelaskan mengapa $\hat{\lambda}=0{,}5$ adalah maksimum global (jawaban: $\ell(\lambda)=3\ln\lambda-6\lambda$ cekung ketat dengan $\ell'(0{,}5)=0$ dan $\ell''(0{,}5)=-12\lt 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup kasus dukungan tetap; dukungan yang bergerak mengikuti parameter dikaji khusus pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual menuju kasus batas dukungan di Bab 11 (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap setiap kerapatan kontinu selalu memiliki log-likelihood yang terdiferensiasi di semua titik.</li>
    <li>Lupa mengecek apakah parameter $\lambda$ atau $\sigma$ dibatasi ketat positif.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 11: MLE Dukungan Bergantung Parameter</h2></summary>

<p><strong>Catatan:</strong> Teknik fungsi indikator dan statistik urutan untuk menurunkan penduga maksimum likelihood pada Seragam, Eksponensial tergeser, dan Pareto.</p>

  <details>
  <summary><h3>A. MLE batas atas pada sebaran Seragam $[0, \theta]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood untuk parameter $\theta$ pada sebaran Seragam $[0,\theta]$ menggunakan fungsi indikator dan kemonotonan likelihood.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis fungsi indikator $\mathbf{1}\{x_i \le \theta\}$ dalam bentuk statistik urutan maksimum $x_{(n)}$</li>
    <li>Menunjukkan mengapa $\ell'(\theta)=0$ gagal memberi solusi</li>
    <li>Membuktikan $\hat{\theta}_{\text{MLE}} = x_{(n)}$ sebagai maksimum global</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \text{Seragam}(0,\theta)$ dengan $\theta \gt 0$. Kerapatan $f(x;\theta) = \frac{1}{\theta}\mathbf{1}\{0 \le x \le \theta\}$ memiliki dukungan yang bergantung pada parameter $\theta$ sehingga fungsi likelihood terputus di $x_{(n)} = \max_i x_i$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\theta) = \prod_{i=1}^n \frac{1}{\theta}\mathbf{1}\{0 \le x_i \le \theta\} = \theta^{-n} \mathbf{1}\{\theta \ge x_{(n)}\}$ (dengan asumsi semua $x_i \ge 0$).</li>
    <li>Perhatikan bahwa untuk $\theta \lt x_{(n)}$, nilai $L(\theta) = 0$.</li>
    <li>Untuk $\theta \ge x_{(n)}$, fungsi $L(\theta) = \theta^{-n}$ turun ketat karena $L'(\theta) = -n\theta^{-n-1} \lt 0$.</li>
    <li>Oleh karena itu, nilai maksimum global dicapai pada batas kiri yang sah, yakni $\hat{\theta}_{\text{MLE}} = x_{(n)} = \max(x_1,\dots,x_n)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari sampel $1{,}2;\, 3{,}8;\, 2{,}5;\, 4{,}9;\, 3{,}1$ yang diduga $\text{Seragam}(0,\theta)$, diperoleh $\hat{\theta}_{\text{MLE}} = 4{,}9$.</li>
    <li>Latihan 1: hitung MLE $\theta$ untuk sampel Seragam$(0,\theta)$ berupa $0{,}4;\, 1{,}9;\, 2{,}7;\, 1{,}1$ (jawaban: $\hat{\theta} = 2{,}7$).</li>
    <li>Latihan 2: bandingkan dengan penduga metode momen $2\bar{x}$ pada data contoh $1{,}2;\, 3{,}8;\, 2{,}5;\, 4{,}9;\, 3{,}1$ (jawaban: $2\bar{x} = 2(3{,}1) = 6{,}2$, lebih besar dari $\hat{\theta}_{\text{MLE}}=4{,}9$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan $\hat{\theta}_{\text{MLE}}$; analisis bias negatif $\hat{\theta}_{\text{MLE}}$ dan koreksi $\frac{n+1}{n}X_{(n)}$ dibahas pada Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara konkret mengapa kalkulus titik stasioner gagal saat dukungan memuat parameter (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan fungsi indikator sehingga menyimpulkan tidak ada maksimum karena $-n/\theta \ne 0$.</li>
    <li>Lupa bahwa pada dukungan terbuka $(0,\theta)$, $\hat{\theta}=x_{(n)}$ menjadi supremum yang dicapai bila dukungan tertutup $[0,\theta]$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. MLE dua batas $(a, b)$ pada sebaran Seragam $[a, b]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan penduga maksimum likelihood serempak untuk batas bawah $a$ dan batas atas $b$ dari sebaran Seragam $[a, b]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan syarat indikator bersama $a \le x_{(1)}$ dan $b \ge x_{(n)}$</li>
    <li>Memaksimalkan $(b-a)^{-n}$ dengan meminimumkan lebar selang $b-a$</li>
    <li>Memperoleh pasangan penduga $(\hat{a}, \hat{b}) = (x_{(1)}, x_{(n)})$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \text{Seragam}[a, b]$ dengan $a \lt b$, fungsi kerapatan bersama memuat dua batas aktif yang keduanya bergantung pada parameter (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(a, b) = (b-a)^{-n} \mathbf{1}\{a \le x_{(1)}\} \mathbf{1}\{b \ge x_{(n)}\}$.</li>
    <li>Untuk memaksimumkan $(b-a)^{-n}$ (dengan $n \ge 1$), kita harus meminimumkan panjang selang $b - a$.</li>
    <li>Dengan kendala $a \le x_{(1)}$ dan $b \ge x_{(n)}$, panjang selang terkecil diperoleh dengan menarik $a$ sebesar mungkin hingga $x_{(1)}$ dan $b$ sekecil mungkin hingga $x_{(n)}$.</li>
    <li>Diperoleh $\hat{a}_{\text{MLE}} = x_{(1)}$ dan $\hat{b}_{\text{MLE}} = x_{(n)}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sampel Seragam$[a,b]$ adalah $12, 18, 15, 11, 20$. Diperoleh $\hat{a}_{\text{MLE}} = 11$ dan $\hat{b}_{\text{MLE}} = 20$.</li>
    <li>Latihan 1: tentukan MLE $(a, b)$ untuk data $-2;\, 3;\, 0;\, 5;\, 1$ (jawaban: $\hat{a}=-2$, $\hat{b}=5$).</li>
    <li>Latihan 2: bandingkan panjang selang hasil MLE dengan nilai fungsi likelihood jika $n=4$ dan data $2, 3, 5, 6$ (jawaban: lebar $4$, $L(2,6) = 4^{-4} = 1/256$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ketakbiasan dan jarak rentang $X_{(n)} - X_{(1)}$ terhadap $b-a$ adalah cakupan Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas teknik fungsi indikator satu sisi pada Bab 11A ke dua sisi secara serempak (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencampuradukkan rumus metode momen $\bar{x} \pm \sqrt{3}\hat{\sigma}$ dengan hasil MLE $(x_{(1)}, x_{(n)})$.</li>
    <li>Menganggap $a \lt b$ tetap terpenuhi bila seluruh amatan bernilai identik $x_{(1)} = x_{(n)}$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. MLE batas bawah pada sebaran Eksponensial tergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan MLE parameter ambang $\theta$ dan laju $\lambda$ pada sebaran Eksponensial tergeser $f(x;\theta,\lambda) = \lambda e^{-\lambda(x-\theta)}$ untuk $x \ge \theta$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun likelihood dua parameter dengan kendala $\theta \le x_{(1)}$</li>
    <li>Memaksimalkan eksponensial terhadap $\theta$ untuk setiap $\lambda \gt 0$</li>
    <li>Menurunkan $\hat{\lambda}_{\text{MLE}}$ setelah mengganti $\theta = x_{(1)}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada analisis waktu hidup dengan masa tunda minimum $\theta$, digunakan sebaran Eksponensial tergeser $f(x;\theta,\lambda) = \lambda \exp(-\lambda(x-\theta))\mathbf{1}\{x \ge \theta\}$ dengan $\lambda \gt 0$ dan $\theta \in \mathbb{R}$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\theta, \lambda) = \lambda^n \exp\left(-\lambda \sum_{i=1}^n (x_i - \theta)\right) \mathbf{1}\{\theta \le x_{(1)}\}$.</li>
    <li>Untuk setiap $\lambda \gt 0$, nilai $\exp\left(\lambda n \theta\right)$ naik ketat terhadap $\theta$, sehingga maksimum terhadap $\theta$ dicapai di batas atas $\hat{\theta}_{\text{MLE}} = x_{(1)}$.</li>
    <li>Substitusikan $\hat{\theta} = x_{(1)}$ ke log-likelihood: $\ell(x_{(1)}, \lambda) = n\ln\lambda - \lambda \sum_{i=1}^n (x_i - x_{(1)})$.</li>
    <li>Turunkan terhadap $\lambda$: $\frac{d}{d\lambda}\ell(x_{(1)}, \lambda) = \frac{n}{\lambda} - \sum_{i=1}^n (x_i - x_{(1)}) = 0$, sehingga $\hat{\lambda}_{\text{MLE}} = \frac{n}{\sum_{i=1}^n (x_i - x_{(1)})} = \frac{1}{\bar{x} - x_{(1)}}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: masa tunda (jam) adalah $5, 8, 7, 12$. Diperoleh $\hat{\theta}_{\text{MLE}} = 5$, $\bar{x} = 8$, sehingga $\hat{\lambda}_{\text{MLE}} = 1/(8-5) = 1/3$ per jam.</li>
    <li>Latihan 1: sampel Eksponensial tergeser adalah $10, 12, 14, 16$; hitung $(\hat{\theta}, \hat{\lambda})$ (jawaban: $\hat{\theta} = 10$, $\bar{x} = 13$, $\hat{\lambda} = 1/3$).</li>
    <li>Latihan 2: apa yang terjadi bila semua data bernilai $10$ (jawaban: $\bar{x} - x_{(1)} = 0$, sehingga MLE $\lambda$ tidak berhingga).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas selang kepercayaan parameter ambang atau sifat distribusi $X_{(1)}$ (Buku 11 sampai 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan optimasi batas (Bab 11A) dan optimasi diferensial (Bab 10A) dalam satu model dua parameter (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $\hat{\lambda} = 1/\bar{x}$ tanpa mengurangi ambang $\hat{\theta} = x_{(1)}$ terlebih dahulu.</li>
    <li>Menganggap turunan terhadap $\theta$ bernilai nol padahal $\theta$ terbatas di $\theta \le x_{(1)}$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. MLE parameter bentuk dan ambang pada sebaran Pareto</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan MLE parameter ambang $x_m$ dan indeks ekor $\alpha$ untuk sebaran Pareto baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi likelihood sebaran Pareto $f(x; x_m, \alpha) = \alpha x_m^{\alpha} x^{-(\alpha+1)} \mathbf{1}\{x \ge x_m\}$</li>
    <li>Menentukan $\hat{x}_{m,\text{MLE}} = x_{(1)}$ lewat kemonotonan $x_m^{n\alpha}$</li>
    <li>Menurunkan $\hat{\alpha}_{\text{MLE}}$ dalam bentuk tertutup memakai logaritma rasio $x_i/\hat{x}_m$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran Pareto dengan batas bawah $x_m \gt 0$ dan parameter bentuk $\alpha \gt 0$ memiliki kerapatan $f(x; x_m, \alpha) = \frac{\alpha x_m^{\alpha}}{x^{\alpha+1}}$ untuk $x \ge x_m$. Struktur dukungannya menyerupai Eksponensial tergeser namun pada skala logaritma (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(x_m, \alpha) = \alpha^n x_m^{n\alpha} \left(\prod_{i=1}^n x_i\right)^{-(\alpha+1)} \mathbf{1}\{x_m \le x_{(1)}\}$.</li>
    <li>Karena $x_m^{n\alpha}$ naik ketat untuk $\alpha \gt 0$, diperoleh $\hat{x}_{m,\text{MLE}} = x_{(1)}$.</li>
    <li>Substitusikan $\hat{x}_m = x_{(1)}$ ke log-likelihood: $\ell(x_{(1)}, \alpha) = n\ln\alpha + n\alpha \ln x_{(1)} - (\alpha+1)\sum_{i=1}^n \ln x_i$.</li>
    <li>Turunkan terhadap $\alpha$: $\frac{\partial \ell}{\partial \alpha} = \frac{n}{\alpha} - \sum_{i=1}^n \ln\left(\frac{x_i}{x_{(1)}}\right) = 0$.</li>
    <li>Selesaikan hingga diperoleh $\hat{\alpha}_{\text{MLE}} = \frac{n}{\sum_{i=1}^n \ln(x_i / x_{(1)})}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: tiga amatan Pareto adalah $x = (2, 2e, 2e^2)$, dengan $x_{(1)}=2$. Nilai $\ln(x_i/2)$ adalah $0, 1, 2$ dengan jumlah $3$, sehingga $\hat{x}_m = 2$ dan $\hat{\alpha}_{\text{MLE}} = 3/3 = 1$.</li>
    <li>Latihan 1: bila $n=4$ dan data Pareto menghasilkan $x_{(1)}=10$ serta $\sum_{i=1}^4 \ln(x_i/10) = 2$, hitung MLE $\alpha$ (jawaban: $\hat{\alpha} = 4/2 = 2$).</li>
    <li>Latihan 2: bila ambang $x_m = 5$ diketahui dan $\sum_{i=1}^5 \ln(x_i/5) = 2{,}5$, hitung MLE $\alpha$ (jawaban: $\hat{\alpha} = 5/2{,}5 = 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung penduga titik $(\hat{x}_m, \hat{\alpha})$; estimasi ekor ekstrim lanjutan tidak masuk Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa transformasi $Y = \ln(X/x_m)$ memetakan model Pareto tepat menjadi model Eksponensial($\alpha$) (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memasukkan suku $x_m^{n\alpha}$ saat memaksimalkan terhadap $\alpha$, sehingga melupakan pembagi $\ln x_{(1)}$.</li>
    <li>Memakai logaritma basis 10 alih-alih logaritma alami $\ln$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. MLE sebaran Beta ujung tertutup dan model dukungan satu sisi lainnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola umum batas dukungan pada model lain seperti $\text{Seragam}[\theta-1, \theta+1]$ di mana himpunan MLE bisa berupa satu selang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun kendala indikator untuk $\text{Seragam}[\theta-1, \theta+1]$</li>
    <li>Membuktikan bahwa setiap $\theta$ dalam selang $[x_{(n)}-1, x_{(1)}+1]$ memberi likelihood sama</li>
    <li>Membedakan solusi titik tunggal terhadap himpunan solusi berupa selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebaran $\text{Seragam}[\theta-1, \theta+1]$ dengan lebar selang konstan $2$, parameter $\theta$ hanya muncul di dalam fungsi indikator. Kasus ini mengilustrasikan dengan jelas bahwa MLE tidak selalu tunggal (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\theta) = \left(\frac{1}{2}\right)^n \prod_{i=1}^n \mathbf{1}\{\theta-1 \le x_i \le \theta+1\} = 2^{-n} \mathbf{1}\{x_{(n)}-1 \le \theta \le x_{(1)}+1\}$.</li>
    <li>Amati bahwa di dalam selang sah tersebut, nilai $L(\theta) = 2^{-n}$ bernilai konstan.</li>
    <li>Dengan demikian, setiap nilai $\theta \in [x_{(n)}-1, x_{(1)}+1]$ adalah MLE.</li>
    <li>Titik tengah selang $\frac{x_{(1)}+x_{(n)}}{2}$ sering dipilih secara konvensional sebagai wakil tunggal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari sampel $1{,}2;\, 1{,}8;\, 2{,}4$ untuk $\text{Seragam}[\theta-1,\theta+1]$, diperoleh $x_{(n)}-1 = 1{,}4$ dan $x_{(1)}+1 = 2{,}2$, sehingga himpunan MLE adalah $[1{,}4,\, 2{,}2]$.</li>
    <li>Latihan 1: tentukan himpunan MLE $\theta$ untuk $\text{Seragam}[\theta-0{,}5, \theta+0{,}5]$ dari data $3{,}1;\, 3{,}4;\, 3{,}7$ (jawaban: $[3{,}2,\, 3{,}6]$).</li>
    <li>Latihan 2: kapan selang MLE pada $\text{Seragam}[\theta-1, \theta+1]$ menyusut menjadi satu titik tunggal (jawaban: ketika rentang sampel $x_{(n)}-x_{(1)} = 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan estimator minimax atau sifat efisiensi antar anggota selang MLE (materi lanjutan di luar Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan MLE tak tunggal bersama kasus Laplace $n$ genap di Bab 10B (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira MLE harus selalu berupa satu angka tunggal dari penyelesaian persamaan.</li>
    <li>Membalik arah pertidaksamaan sehingga menulis $[x_{(1)}+1, x_{(n)}-1]$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Daftar periksa diagnostik untuk dukungan bergantung parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur diagnostik sistematis agar setiap soal dengan batas bergantung parameter terdeteksi sebelum melakukan diferensiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa apakah batas bawah atau batas atas dukungan mengandung parameter</li>
    <li>Menyederhanakan perkalian fungsi indikator ke statistik urutan $x_{(1)}$ dan $x_{(n)}$</li>
    <li>Memverifikasi domain tertutup lawan terbuka pada batas dukungan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering dalam pendugaan maksimum likelihood terjadi ketika seseorang langsung mengambil logaritma dan menurunkan tanpa memeriksa apakah parameter menentukan dukungan sampel (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan kerapatan $f(x;\theta)$ lengkap beserta fungsi indikator dukungannya.</li>
    <li>Terjemahkan semua pertidaksamaan $\mathbf{1}\{\dots\}$ menjadi kendala bagi $\theta$ memakai $x_{(1)}$ dan $x_{(n)}$.</li>
    <li>Periksa kemonotonan $L(\theta)$ di daerah yang memenuhi kendala.</li>
    <li>Jika masih ada parameter bebas lain (seperti $\lambda$ atau $\alpha$), substitusikan batas optimum parameter pertama lalu turunkan terhadap parameter kedua.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $f(x;\theta) = \frac{1}{\theta}e^{-x/\theta}$ tidak ada parameter di dukungan ($x \gt 0$), sehingga turunan berlaku; sebaliknya pada $f(x;\theta)=\frac{1}{\theta}\mathbf{1}\{0\le x\le\theta\}$, $\theta$ berada di dukungan sehingga harus pakai $x_{(n)}$.</li>
    <li>Latihan 1: nyatakan kendala parameter untuk $f(x;\theta) = e^{-(x-\theta)}$ dengan $x \ge \theta$ dari data $4, 7, 9$ (jawaban: $\theta \le 4$, sehingga $\hat{\theta}=4$).</li>
    <li>Latihan 2: nyatakan kendala parameter untuk $f(x;\theta) = \frac{1}{2\theta}\mathbf{1}\{-\theta \le x \le \theta\}$ dari data $-3, 1, 2$ (jawaban: $\theta \ge \max_i |x_i| = 3$, sehingga $\hat{\theta}=3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Merangkum teknik penurunan MLE batas dukungan tanpa masuk ke inferensi asimtotik non-reguler.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok penurunan MLE langsung sebelum memasuki sifat invariansi yang kuat di Bab 12 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan syarat reguleritas Cramér-Rao pada model dukungan bergantung parameter.</li>
    <li>Lupa mengecek $|x_i|$ pada dukungan simetris $[-\theta, \theta]$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 12: Sifat Invariansi MLE</h2></summary>

<p><strong>Catatan:</strong> Konsep likelihood terinduksi, teorema invariansi MLE, dan penerapannya pada simpangan baku, rasio odds, peluang ekor, serta kuantil.</p>

  <details>
  <summary><h3>A. Teorema invariansi MLE untuk fungsi satu-ke-satu dan umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan menjelaskan teorema invariansi MLE bahwa bila $\hat{\theta}$ adalah MLE bagi $\theta$, maka $g(\hat{\theta})$ adalah MLE bagi $\tau = g(\theta)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami definisi fungsi likelihood terinduksi $L^*(\tau) = \sup_{\theta : g(\theta)=\tau} L(\theta)$</li>
    <li>Menyatakan bukti singkat teorema invariansi untuk fungsi bijektif maupun banyak-ke-satu</li>
    <li>Menegaskan bahwa sifat ini menjadi keunggulan praktis utama MLE atas metode momen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema invariansi menyatakan bahwa jika $\hat{\theta}$ merupakan MLE dari $\theta$, maka untuk sebarang fungsi $g(\cdot)$ yang terdefinisi pada ruang parameter, $g(\hat{\theta})$ adalah MLE dari $\tau = g(\theta)$. Pembuktian formal melalui likelihood profil terinduksi ini dirumuskan secara ringkas oleh Casella &amp; Berger (2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk fungsi satu-ke-satu $g$, tulis $L^*(\tau) = L(g^{-1}(\tau))$ sehingga maksimum tercapai tepat di $\hat{\tau} = g(\hat{\theta})$.</li>
    <li>Untuk fungsi umum (tidak harus satu-ke-satu), definisikan $L^*(\tau) = \sup_{\{\theta: g(\theta)=\tau\}} L(\theta)$.</li>
    <li>Amati bahwa $\sup_\tau L^*(\tau) = \sup_\tau \sup_{\{\theta: g(\theta)=\tau\}} L(\theta) = \sup_\theta L(\theta) = L(\hat{\theta})$.</li>
    <li>Karena $\hat{\theta} \in \{\theta : g(\theta) = g(\hat{\theta})\}$, maka $L^*(g(\hat{\theta})) = L(\hat{\theta})$, sehingga $g(\hat{\theta})$ memaksimumkan $L^*(\tau)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari sampel Normal dengan $\hat{\sigma}^2_{\text{MLE}} = 16$, MLE simpangan baku $\sigma = \sqrt{\sigma^2}$ langsung diperoleh yaitu $\hat{\sigma}_{\text{MLE}} = \sqrt{16} = 4$.</li>
    <li>Latihan 1: jika MLE parameter laju Eksponensial adalah $\hat{\lambda} = 0{,}2$, tentukan MLE rerata $\mu = 1/\lambda$ (jawaban: $\hat{\mu} = 1/0{,}2 = 5$).</li>
    <li>Latihan 2: jika MLE peluang sukses Bernoulli adalah $\hat{p} = 0{,}25$, tentukan MLE rasio <em>odds</em> $\frac{p}{1-p}$ (jawaban: $0{,}25/0{,}75 = 1/3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan titik $g(\hat{\theta})$; distribusi sampel atau metode delta untuk ragam $g(\hat{\theta})$ dibahas pada Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menghubungkan seluruh hasil MLE dari Bab 7 sampai 11 ke besaran turunan yang sering dibutuhkan dalam praktik (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung ulang turunan likelihood dari awal untuk transformasi sederhana padahal invariansi sudah menjamin hasilnya.</li>
    <li>Menganggap sifat invariansi selalu menjamin ketakbiasan $g(\hat{\theta})$ (sifat bias tidak dibahas sebagai fokus, namun tidak diwariskan otomatis).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Penerapan invariansi untuk simpangan baku, rasio odds, dan peluang nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema invariansi pada transformasi praktis paling umum di statistika deskriptif dan model diskret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung MLE simpangan baku $\sigma$ dan koefisien variasi $\sigma/\mu$ pada model Normal</li>
    <li>Menghitung MLE peluang tidak ada kejadian $P(X=0) = e^{-\lambda}$ pada model Poisson</li>
    <li>Menghitung MLE varians Bernoulli $p(1-p)$ melalui transformasi banyak-ke-satu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam banyak penerapan nyata, yang ingin diduga bukanlah parameter kanonik seperti $p$ atau $\lambda$, melainkan fungsi non-linear seperti $e^{-\lambda}$, $p(1-p)$, atau $\sigma/\mu$. Teorema invariansi memungkinkan penghitungan langsung dari MLE dasar (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan MLE parameter dasar $\hat{\theta}$ dari sampel acak yang tersedia.</li>
    <li>Tuliskan fungsi tujuan $\tau = g(\theta)$ secara eksplisit.</li>
    <li>Substitusikan $\hat{\theta}$ ke dalam $g(\cdot)$ untuk mendapatkan $\hat{\tau}_{\text{MLE}} = g(\hat{\theta})$.</li>
    <li>Pastikan nilai $\hat{\theta}$ berada di dalam domain fungsi $g$ (misalnya $\hat{\mu} \ne 0$ saat menghitung $\sigma/\mu$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari sampel Poisson dengan $\hat{\lambda} = 1{,}2$, MLE peluang tidak terjadi kejadian $P(X=0)=e^{-\lambda}$ adalah $e^{-1{,}2} \approx 0{,}3012$.</li>
    <li>Latihan 1: jika MLE proporsi Bernoulli adalah $\hat{p} = 0{,}4$, hitung MLE varians Bernoulli $\tau = p(1-p)$ (jawaban: $\hat{\tau} = 0{,}4 \times 0{,}6 = 0{,}24$).</li>
    <li>Latihan 2: jika pada sampel Normal diperoleh $\hat{\mu} = 20$ dan $\hat{\sigma}^2 = 25$, hitung MLE koefisien variasi $\sigma/\mu$ (jawaban: $5/20 = 0{,}25$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung penduga titik fungsi parameter; selang kepercayaan bagi transformasi non-linear dibahas di Buku 12 sampai 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan transformasi banyak-ke-satu $p(1-p)$ sebagai penerapan nyata dari definisi likelihood terinduksi pada subbab A (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai varians sampel $S^2$ (pembagi $n-1$) saat menghitung $\hat{\sigma}_{\text{MLE}}$ atau koefisien variasi MLE.</li>
    <li>Lupa mengecek apakah penyebut $\hat{\mu}$ bernilai nol pada rasio $\sigma/\mu$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Invariansi pada fungsi peluang ekor dan kuantil sebaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan invariansi MLE untuk menduga peluang melampaui ambang tertentu $P(X \gt c)$ dan kuantil ke-$q$ dari sebaran parametrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan peluang ekor $P(X \gt c)$ sebagai fungsi dari parameter model</li>
    <li>Menyatakan kuantil ke-$q$ Eksponensial dan Normal sebagai fungsi dari parameter</li>
    <li>Menghitung penduga titik untuk keandalan (reliability) sistem sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam rekayasa keandalan, besaran penting adalah fungsi ketahanan $R(c) = P(X \gt c)$ atau kuantil ke-$q$ (seperti median atau persentil ke-90). Karena keduanya merupakan fungsi deterministik dari parameter model, MLE-nya diperoleh lewat teorema invariansi (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk Eksponensial($\lambda$), $R(c) = e^{-\lambda c}$ sehingga $\hat{R}_{\text{MLE}}(c) = e^{-\hat{\lambda} c}$.</li>
    <li>Untuk kuantil ke-$q$ Eksponensial($\lambda$), $q_p = -\frac{\ln(1-p)}{\lambda}$ sehingga $\hat{q}_{p,\text{MLE}} = -\frac{\ln(1-p)}{\hat{\lambda}} = -\bar{x}\ln(1-p)$.</li>
    <li>Untuk Normal($\mu,\sigma^2$), kuantil ke-$p$ adalah $q_p = \mu + z_p \sigma$, sehingga $\hat{q}_{p,\text{MLE}} = \bar{x} + z_p \hat{\sigma}_{\text{MLE}}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: komponen bermodel Eksponensial memiliki rerata sampel $\bar{x} = 100$ jam ($\hat{\lambda} = 0{,}01$). MLE peluang bertahan melebihi $50$ jam adalah $e^{-0{,}01(50)} = e^{-0{,}5} \approx 0{,}6065$.</li>
    <li>Latihan 1: dari data Eksponensial dengan $\bar{x} = 20$ jam, hitung MLE median sebaran ($p=0{,}5$) (jawaban: $\hat{q}_{0{,}5} = -20\ln(0{,}5) = 20\ln 2 \approx 13{,}86$ jam).</li>
    <li>Latihan 2: pada sampel Normal dengan $\hat{\mu}=50$, $\hat{\sigma}=4$, dan $z_{0{,}95} \approx 1{,}645$, hitung MLE persentil ke-95 (jawaban: $50 + 1{,}645(4) = 56{,}58$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung penduga titik keandalan dan kuantil; pita kepercayaan kurva ketahanan berada di luar Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan konsep kuantil dan peluang ekor dari cabang Probabilitas dengan sifat invariansi MLE (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan $\hat{\sigma} = S$ (pembagi $n-1$) dalam rumus kuantil MLE Normal.</li>
    <li>Lupa tanda negatif di depan $\ln(1-p)$ pada kuantil Eksponensial sehingga menghasilkan waktu negatif.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Perbandingan kepraktisan invariansi MLE terhadap metode momen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kapan penduga metode momen dan MLE menghasilkan fungsi transformasi yang sama maupun berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan substitusi $g(\hat{\theta}_{\text{MoM}})$ terhadap penurunan ulang momen</li>
    <li>Menguji contoh konkret pada Eksponensial dan Bernoulli</li>
    <li>Menjelaskan batas penerapan bila $g$ melibatkan domain tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode momen bekerja dengan menyamakan momen sampel ke momen populasi $\mu_k(\theta)$, sedangkan MLE memaksimumkan likelihood. Meskipun untuk banyak transformasi sederhana seperti $\tau = 1/\lambda$ pada Eksponensial keduanya sepakat, tidak demikian halnya pada model yang memiliki dua penduga berbeda seperti Seragam$[0,\theta]$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $\hat{\theta}_{\text{MoM}}$ dan $\hat{\theta}_{\text{MLE}}$ pada model yang dibandingkan.</li>
    <li>Evaluasi fungsi tujuan $\tau = g(\theta)$ pada masing-masing penduga.</li>
    <li>Periksa apakah selisih $g(\hat{\theta}_{\text{MLE}}) - g(\hat{\theta}_{\text{MoM}})$ muncul akibat perbedaan dasar $\hat{\theta}_{\text{MLE}}$ dan $\hat{\theta}_{\text{MoM}}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\text{Seragam}[0,\theta]$ dengan data $1, 2, 3, 6$, $\hat{\theta}_{\text{MLE}} = 6$ dan $\hat{\theta}_{\text{MoM}} = 2(3) = 6$, kebetulan sama; tetapi untuk data $1, 2, 3, 10$, $\hat{\theta}_{\text{MLE}}=10$ dan $\hat{\theta}_{\text{MoM}}=8$. Bila dicari $\tau = \theta^2$, hasilnya $100$ lawan $64$.</li>
    <li>Latihan 1: jika data Bernoulli memiliki $n=10, s=3$, bandingkan MLE dan MoM untuk rasio odds $p/(1-p)$ (jawaban: keduanya sama yaitu $3/7 \approx 0{,}4286$).</li>
    <li>Latihan 2: pada data Seragam$[0,\theta]$ berupa $1, 2, 4, 9$, tentukan penduga MLE dan MoM untuk peluang $P(X \gt 5)$ (jawaban: MLE memberi $(9-5)/9 = 4/9$, sedangkan MoM $\hat{\theta}=8$ memberi $(8-5)/8 = 3/8$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan bersifat prosedural dan numerik; kriteria keunggulan statistik (MSE, konsistensi) dirangkum di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan komprehensif antara MoM dan MLE yang akan disajikan pada Bab 16 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap metode momen selalu tidak sesuai dengan MLE untuk semua transformasi.</li>
    <li>Lupa bahwa $\hat{\theta}_{\text{MoM}}$ pada Seragam$[0,\theta]$ bahkan bisa lebih kecil daripada amatan maksimum $x_{(n)}$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Batas domain dan keabsahan hasil transformasi invariansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan nilai hasil $g(\hat{\theta}_{\text{MLE}})$ tetap bermakna secara matematis ketika $\hat{\theta}$ terletak pada batas ruang parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa kasus batas $\hat{p} = 0$ atau $\hat{p} = 1$ pada transformasi rasio odds dan logit</li>
    <li>Memeriksa kasus $\hat{\lambda} = 0$ pada transformasi rerata Poisson $1/\lambda$</li>
    <li>Menangani penyusunan laporan bila transformasi tidak terdefinisi pada batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema invariansi berlaku penuh di dalam domain tempat fungsi $g(\theta)$ terdefinisi. Bila $\hat{\theta}_{\text{MLE}}$ jatuh di batas ruang parameter (seperti $\hat{p}=0$ atau $\hat{p}=1$), transformasi seperti $\ln\frac{p}{1-p}$ tidak bernilai berhingga (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa terlebih dahulu apakah $\hat{\theta}_{\text{MLE}}$ berada di interior atau di batas ruang parameter.</li>
    <li>Jika $g(\hat{\theta})$ terdefinisi dan berhingga (misalnya $p(1-p) = 0$ saat $\hat{p}=0$), laporkan nilainya langsung.</li>
    <li>Jika $g(\hat{\theta})$ menuju tak hingga (misalnya odds $\frac{p}{1-p}$ saat $\hat{p}=1$), nyatakan bahwa MLE berhingga tidak ada di ruang bilangan real.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dalam $n=8$ percobaan Bernoulli seluruhnya gagal ($\hat{p}=0$). MLE varians $p(1-p)$ terdefinisi dan bernilai $0$, tetapi MLE $\ln\frac{p}{1-p}$ tidak berhingga.</li>
    <li>Latihan 1: jika $\hat{p}=1$, tentukan status MLE untuk $g(p)=p(1-p)$ dan $g(p)=p/(1-p)$ (jawaban: $p(1-p)$ bernilai $0$, sedangkan $p/(1-p)$ tidak berhingga).</li>
    <li>Latihan 2: jika seluruh amatan Poisson bernilai $0$ ($\hat{\lambda}=0$), tentukan MLE peluang $P(X=0)=e^{-\lambda}$ (jawaban: $e^0 = 1$, terdefinisi dan sah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendekatan penalti atau pemulusan batas (seperti koreksi Firth) yang melampaui ruang lingkup Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi transisi ke model dua parameter non-tertutup seperti Gamma dan Weibull pada Bab 13 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melakukan pembagian dengan nol secara diam-diam saat menerapkan invariansi di kasus batas.</li>
    <li>Menganggap tidak ada transformasi yang sah ketika $\hat{p} = 0$, padahal $e^{-\lambda}$ dan $p(1-p)$ tetap terdefinisi.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 13: MLE Gamma dan Weibull</h2></summary>

<p><strong>Catatan:</strong> Penurunan penduga tertutup satu parameter, persamaan skor profil dua parameter, serta pemilihan tebakan awal metode momen untuk sebaran Gamma dan Weibull.</p>

  <details>
  <summary><h3>A. MLE parameter skala Gamma saat bentuk diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood tertutup untuk parameter skala $\beta$ (maupun laju $\lambda = 1/\beta$) sebaran Gamma ketika parameter bentuk $\alpha$ diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi log-likelihood sebaran $\text{Gamma}(\alpha, \beta)$ untuk $x_i \gt 0$</li>
    <li>Menurunkan $\hat{\beta}_{\text{MLE}} = \bar{x}/\alpha$ dan memeriksa kecekungan</li>
    <li>Menunjukkan kesamaan bentuk dengan hasil metode momen bila $\alpha$ diketahui</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada parametrisasi bentuk-skala, $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \text{Gamma}(\alpha, \beta)$ memiliki kerapatan $f(x;\alpha,\beta) = \frac{1}{\Gamma(\alpha)\beta^\alpha} x^{\alpha-1} e^{-x/\beta}$ untuk $x \gt 0$, $\alpha \gt 0$, dan $\beta \gt 0$. Konvensi bentuk-laju memakai $\lambda = 1/\beta$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(\beta) = -n\ln\Gamma(\alpha) - n\alpha\ln\beta + (\alpha-1)\sum_{i=1}^n \ln x_i - \frac{1}{\beta}\sum_{i=1}^n x_i$.</li>
    <li>Turunkan terhadap $\beta$: $\ell'(\beta) = -\frac{n\alpha}{\beta} + \frac{1}{\beta^2}\sum_{i=1}^n x_i = 0$.</li>
    <li>Selesaikan hingga diperoleh $\hat{\beta}_{\text{MLE}} = \frac{\sum_{i=1}^n x_i}{n\alpha} = \frac{\bar{x}}{\alpha}$.</li>
    <li>Untuk parametrisasi laju $\lambda = 1/\beta$, invariansi memberi $\hat{\lambda}_{\text{MLE}} = \frac{\alpha}{\bar{x}}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $\alpha = 3$ diketahui dan 4 amatan Gamma memiliki jumlah $\sum x_i = 36$ ($\bar{x} = 9$), maka $\hat{\beta}_{\text{MLE}} = 9/3 = 3$ dan $\hat{\lambda}_{\text{MLE}} = 1/3$.</li>
    <li>Latihan 1: bila $\alpha = 2$ diketahui dan data adalah $4, 6, 8, 10$, hitung MLE parameter skala $\beta$ (jawaban: $\bar{x}=7$, $\hat{\beta} = 7/2 = 3{,}5$).</li>
    <li>Latihan 2: pada kasus $\alpha = 1$, periksa apakah rumus berubah menjadi MLE Eksponensial (jawaban: ya, $\hat{\beta} = \bar{x}$ dan $\hat{\lambda} = 1/\bar{x}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kasus $\alpha$ diketahui; evaluasi numerik bersama $(\alpha, \beta)$ dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sebelum menurunkan persamaan skor profil bagi $(\alpha, \beta)$ di subbab B (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar antara konvensi skala $\beta$ dan laju $\lambda = 1/\beta$ sehingga rumus $\bar{x}/\alpha$ tertukar dengan $\alpha/\bar{x}$.</li>
    <li>Mencoba menurunkan $\ln\Gamma(\alpha)$ padahal $\alpha$ sudah diketahui.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Persamaan skor profil Gamma saat kedua parameter tak diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan implisit bagi parameter bentuk $\alpha$ pada sebaran $\text{Gamma}(\alpha, \beta)$ melalui fungsi digamma $\psi(\alpha)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyubstitusikan $\hat{\beta}(\alpha) = \bar{x}/\alpha$ ke dalam log-likelihood dua parameter</li>
    <li>Menurunkan log-likelihood profil terhadap $\alpha$ memakai fungsi digamma $\psi(\alpha) = \frac{d}{d\alpha}\ln\Gamma(\alpha)$</li>
    <li>Mengenali mengapa solusi tertutup aljabar tidak tersedia sehingga butuh metode numerik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika baik $\alpha \gt 0$ maupun $\beta \gt 0$ tidak diketahui pada sampel Gamma positif, substitusi $\hat{\beta}(\alpha) = \bar{x}/\alpha$ mereduksi masalah optimasi dua dimensi menjadi satu persamaan non-linear dalam $\alpha$ yang melibatkan fungsi digamma $\psi(\alpha) = \Gamma'(\alpha)/\Gamma(\alpha)$ (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(\alpha, \beta) = -n\ln\Gamma(\alpha) - n\alpha\ln\beta + (\alpha-1)\sum_{i=1}^n \ln x_i - \frac{n\bar{x}}{\beta}$.</li>
    <li>Substitusikan $\hat{\beta}(\alpha) = \bar{x}/\alpha$ untuk memperoleh profil $\ell_p(\alpha) = -n\ln\Gamma(\alpha) - n\alpha\ln(\bar{x}/\alpha) + (\alpha-1)\sum_{i=1}^n \ln x_i - n\alpha$.</li>
    <li>Turunkan terhadap $\alpha$: $\ell_p'(\alpha) = -n\psi(\alpha) + n\ln\alpha - n\ln\bar{x} + \sum_{i=1}^n \ln x_i = 0$.</li>
    <li>Rapikan menjadi persamaan kunci $\ln\alpha - \psi(\alpha) = \ln\bar{x} - \overline{\ln x}$, dengan $\overline{\ln x} = \frac{1}{n}\sum_{i=1}^n \ln x_i$.</li>
    <li>Selesaikan secara numerik untuk $\hat{\alpha}$, lalu hitung $\hat{\beta} = \bar{x}/\hat{\alpha}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila data memiliki $\bar{x} = 10$ dan $\overline{\ln x} = 2{,}1$, maka ruas kanan adalah $s = \ln(10) - 2{,}1 \approx 2{,}3026 - 2{,}1 = 0{,}2026$. Persamaan $\ln\alpha - \psi(\alpha) = 0{,}2026$ kemudian diselesaikan secara numerik (Bab 15).</li>
    <li>Latihan 1: tulis nilai ruas kanan $s = \ln\bar{x} - \overline{\ln x}$ untuk dua amatan $x = (2, 8)$ (jawaban: $\bar{x}=5$, $\overline{\ln x} = \ln\sqrt{16} = \ln 4$, maka $s = \ln(5/4) \approx 0{,}2231$).</li>
    <li>Latihan 2: mengapa $s = \ln\bar{x} - \overline{\ln x}$ selalu bernilai $\ge 0$ (jawaban: berdasarkan ketidaksamaan Jensen untuk fungsi cekung $\ln$, yakni $\overline{\ln x} \le \ln\bar{x}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi sampel $\hat{\alpha}$; algoritma numerik Newton-Raphson disajikan secara terperinci di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan penduga metode momen Bab 4 sebagai tebakan awal $\alpha_0 = \bar{x}^2/S^2$ untuk menyelesaikan persamaan profil (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghilangkan suku $-n\alpha$ saat menurunkan $-n\alpha\ln(\bar{x}/\alpha)$ terhadap $\alpha$.</li>
    <li>Mencampuradukkan rerata logaritma $\overline{\ln x}$ dengan logaritma rerata $\ln\bar{x}$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. MLE parameter skala Weibull saat parameter bentuk diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan penduga maksimum likelihood tertutup bagi parameter skala $\eta$ pada sebaran Weibull($k, \eta$) ketika parameter bentuk $k$ diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis fungsi kerapatan $\text{Weibull}(k, \eta)$ untuk $x_i \gt 0$</li>
    <li>Menurunkan persamaan skor terhadap $\eta$ dan menyelesaikannya secara aljabar</li>
    <li>Mengenali hubungan antara Weibull dengan sebaran Eksponensial dan Rayleigh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran Weibull dengan parameter bentuk $k \gt 0$ dan skala $\eta \gt 0$ memiliki kerapatan $f(x;k,\eta) = \frac{k}{\eta}\left(\frac{x}{\eta}\right)^{k-1}\exp\left(-\left(\frac{x}{\eta}\right)^k\right)$ untuk $x \gt 0$. Ketika $k$ diketahui, transformasi $Y = X^k$ menghasilkan sebaran Eksponensial (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(\eta) = n\ln k - nk\ln\eta + (k-1)\sum_{i=1}^n \ln x_i - \eta^{-k}\sum_{i=1}^n x_i^k$.</li>
    <li>Turunkan terhadap $\eta$: $\ell'(\eta) = -\frac{nk}{\eta} + k\eta^{-k-1}\sum_{i=1}^n x_i^k = 0$.</li>
    <li>Kalikan kedua ruas dengan $\eta^{k+1}/k$: $\eta^k = \frac{1}{n}\sum_{i=1}^n x_i^k$.</li>
    <li>Ambil akar pangkat $k$: $\hat{\eta}_{\text{MLE}} = \left(\frac{1}{n}\sum_{i=1}^n x_i^k\right)^{1/k}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $k = 2$ diketahui dan data adalah $x = (2, 4, 4, 6)$, maka $\sum x_i^2 = 4+16+16+36 = 72$, sehingga $\hat{\eta}_{\text{MLE}} = \sqrt{72/4} = \sqrt{18} \approx 4{,}243$.</li>
    <li>Latihan 1: bila $k = 3$ diketahui dan data adalah $x = (2, 2, 2)$, hitung MLE $\eta$ (jawaban: $\hat{\eta} = (24/3)^{1/3} = 2$).</li>
    <li>Latihan 2: periksa bentuk $\hat{\eta}_{\text{MLE}}$ ketika $k = 1$ (jawaban: $\hat{\eta} = \bar{x}$, sama dengan skala Eksponensial).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan penduga titik $\hat{\eta}$; analisis keandalan lanjutan dan selang kepercayaan Weibull di luar cakupan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keselarasan langsung dengan hasil Eksponensial ($k=1$) dan Rayleigh ($k=2$) pada Bab 10 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Keliru mengambil rerata $\bar{x}$ terlebih dahulu sebelum dipangkatkan $k$, padahal yang dirata-ratakan adalah $x_i^k$.</li>
    <li>Lupa mengambil akar pangkat $1/k$ pada langkah akhir.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Persamaan profil Weibull saat bentuk dan skala tak diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan persamaan skor implisit satu dimensi untuk parameter bentuk $k$ pada sebaran Weibull dua parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyubstitusikan $\hat{\eta}(k) = \left(\frac{1}{n}\sum_{i=1}^n x_i^k\right)^{1/k}$ ke dalam log-likelihood</li>
    <li>Menurunkan persamaan implisit bagi $k$ tanpa bergantung langsung pada $\eta$</li>
    <li>Menentukan alur kerja dua tahap: cari $\hat{k}$ secara numerik, lalu hitung $\hat{\eta}(\hat{k})$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila baik $k \gt 0$ maupun $\eta \gt 0$ tidak diketahui, substitusi $\hat{\eta}(k)$ menghasilkan persamaan skor profil dalam $k$ yang tetap tidak memuat fungsi khusus seperti digamma, tetapi bersifat implisit sehingga membutuhkan pencarian akar numerik (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\ell(k, \eta) = n\ln k - nk\ln\eta + (k-1)\sum_{i=1}^n \ln x_i - \sum_{i=1}^n (x_i/\eta)^k$.</li>
    <li>Selesaikan $\frac{\partial \ell}{\partial \eta} = 0$ untuk memperoleh $\hat{\eta}^k = \frac{1}{n}\sum_{i=1}^n x_i^k$.</li>
    <li>Substitusikan ke $\frac{\partial \ell}{\partial k} = \frac{n}{k} - n\ln\eta + \sum_{i=1}^n \ln x_i - \sum_{i=1}^n (x_i/\eta)^k \ln(x_i/\eta) = 0$.</li>
    <li>Sederhanakan hingga menghasilkan persamaan profil: $\frac{\sum_{i=1}^n x_i^k \ln x_i}{\sum_{i=1}^n x_i^k} - \frac{1}{k} - \frac{1}{n}\sum_{i=1}^n \ln x_i = 0$.</li>
    <li>Setelah memperoleh $\hat{k}$ secara numerik, hitung $\hat{\eta}_{\text{MLE}} = \left(\frac{1}{n}\sum_{i=1}^n x_i^{\hat{k}}\right)^{1/\hat{k}}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: periksa apakah $k=1$ memenuhi persamaan profil untuk data $x=(1, 1, 1)$? Pada data konstan semua $\ln x_i = 0$, sehingga ruas kiri menjadi $-1/k \ne 0$, menandakan MLE tak terdefinisi karena varians sampel nol.</li>
    <li>Latihan 1: tulis nilai $\overline{\ln x}$ yang muncul di suku terakhir persamaan profil untuk data $x = (1, e, e^2)$ (jawaban: $\overline{\ln x} = (0+1+2)/3 = 1$).</li>
    <li>Latihan 2: evaluasi fungsi profil $g(k)$ pada $k=1$ untuk data $x = (1, e, e^2)$ (jawaban: $\frac{0 + e + 2e^2}{1 + e + e^2} - 1 - 1 \approx -0{,}4248$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan persamaan profil; teknik iterasi numerik dijelaskan pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan paralelisme langsung dengan profil Gamma pada subbab B sebagai dua model klasik pendugaan implisit (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $\frac{d}{dk}\left((x_i/\eta)^k\right) = (x_i/\eta)^k \ln(x_i/\eta)$ ketika menurunkan terhadap $k$.</li>
    <li>Mencoba menyelesaikan persamaan profil Weibull pada data yang mengandung nilai $x_i \le 0$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Menentukan tebakan awal parameter dari metode momen untuk Gamma dan Weibull</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan penduga metode momen atau transformasi logaritmik sebagai titik awal iterasi yang stabil sebelum menjalankan solver MLE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung tebakan awal $(\alpha_0, \beta_0)$ untuk Gamma dari $\bar{x}$ dan $s^2$</li>
    <li>Menggunakan aproksimasi sederhana dari koefisien variasi untuk memulai iterasi $k_0$ Weibull</li>
    <li>Memeriksa kelayakan tebakan awal agar berada di domain positif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan skor profil Gamma dan Weibull membutuhkan tebakan awal yang baik agar metode numerik cepat konvergen. Penduga metode momen merupakan titik awal standar yang hampir selalu tersedia dalam bentuk aljabar sederhana (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk Gamma, hitung $\bar{x} = \frac{1}{n}\sum_{i=1}^n x_i$ dan $v = \frac{1}{n}\sum_{i=1}^n (x_i-\bar{x})^2$.</li>
    <li>Tetapkan tebakan awal metode momen: $\alpha_0 = \frac{\bar{x}^2}{v}$ dan $\beta_0 = \frac{v}{\bar{x}}$.</li>
    <li>Untuk Gamma pula, aproksimasi awal yang lebih tajam dari $s = \ln\bar{x} - \overline{\ln x}$ adalah $\alpha_0 \approx \frac{1}{2s}$ (untuk $\alpha$ besar).</li>
    <li>Untuk Weibull, tebakan awal $k_0$ dapat diambil dari aproksimasi empiris berbasis simpangan baku $\ln x_i$, yakni $k_0 \approx \frac{\pi}{\sqrt{6}\, s_{\ln x}}$, yang selalu positif selama data tidak konstan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sampel Gamma memiliki $\bar{x}=12$ dan $v=36$. Tebakan awal metode momen adalah $\alpha_0 = 144/36 = 4$ dan $\beta_0 = 36/12 = 3$.</li>
    <li>Latihan 1: hitung tebakan awal metode momen $(\alpha_0, \beta_0)$ untuk sampel Gamma dengan $\bar{x}=8$ dan $v=16$ (jawaban: $\alpha_0 = 64/16 = 4$, $\beta_0 = 16/8 = 2$).</li>
    <li>Latihan 2: jika seluruh data positif bernilai konstan ($v = 0$), apakah tebakan awal $\alpha_0 = \bar{x}^2/v$ bisa dipakai (jawaban: tidak, terjadi pembagian dengan nol dan MLE berhingga tidak ada).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan tebakan awal titik; evaluasi galat kuadrat tengah dan sifat asimtotik dibahas di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung praktis antara metode momen (Bab 4) dan metode numerik persamaan skor (Bab 15) (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan tebakan awal negatif atau nol yang membuat $\ln\alpha$ dan $\psi(\alpha)$ tak terdefinisi.</li>
    <li>Mengira hasil tebakan awal metode momen sudah merupakan MLE akhir tanpa melakukan iterasi skor.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 14: Data Tersensor dan Terpotong</h2></summary>

<p><strong>Catatan:</strong> Konstruksi fungsi likelihood untuk penyensoran kanan, kiri, selang, serta pemotongan bersyarat seperti Poisson terpotong nol.</p>

  <details>
  <summary><h3>A. Menyusun fungsi likelihood untuk data tersensor kanan tipe I</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan fungsi likelihood gabungan dari waktu kejadian tepat dan waktu sensor kanan tetap pada model waktu hidup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan indikator kejadian $\delta_i = 1$ (diamati penuh) dan $\delta_i = 0$ (tersensor kanan di $c_i$)</li>
    <li>Mengganti kerapatan $f(t_i;\theta)$ dengan fungsi ketahanan $S(c_i;\theta) = P(T_i \gt c_i)$ untuk amatan tersensor</li>
    <li>Menyusun log-likelihood umum $ \ell(\theta) = \sum_{i=1}^n [\delta_i \ln f(t_i;\theta) + (1-\delta_i)\ln S(c_i;\theta)]$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pengamatan waktu hidup, tidak semua subjek mengalami kejadian sebelum studi berakhir pada batas waktu $c_i$. Data dicatat sebagai pasangan $(t_i, \delta_i)$ dengan $t_i = \min(T_i, c_i)$ dan indikator kejadian $\delta_i = \mathbf{1}\{T_i \le c_i\}$. Amatan tersensor tetap menyumbang informasi melalui peluang bertahan $S(t_i;\theta)$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk setiap amatan dengan $\delta_i = 1$, kontribusi ke likelihood adalah $f(t_i;\theta)$.</li>
    <li>Untuk setiap amatan dengan $\delta_i = 0$, kontribusi ke likelihood adalah $S(t_i;\theta) = 1 - F(t_i;\theta)$.</li>
    <li>Dengan asumsi independensi dan penyensoran non-informatif, gabungkan: $L(\theta) = \prod_{i=1}^n [f(t_i;\theta)]^{\delta_i} [S(t_i;\theta)]^{1-\delta_i}$.</li>
    <li>Ambil logaritma alami: $\ell(\theta) = \sum_{i=1}^n \left[\delta_i \ln f(t_i;\theta) + (1-\delta_i)\ln S(t_i;\theta)\right]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: 3 unit diamati hingga batas $c = 10$ jam. Unit 1 dan 2 rusak pada jam $4$ dan $7$ ($\delta_1=\delta_2=1$), sedangkan unit 3 masih berfungsi pada jam $10$ ($\delta_3=0$). Likelihoodnya adalah $L(\theta) = f(4;\theta)f(7;\theta)S(10;\theta)$.</li>
    <li>Latihan 1: tulis bentuk likelihood untuk 2 data gagal di $t=3, 5$ dan 1 data tersensor di $t=8$ (jawaban: $L(\theta) = f(3;\theta)f(5;\theta)S(8;\theta)$).</li>
    <li>Latihan 2: mengapa membuang unit yang tersensor akan menyebabkan bias pada pendugaan waktu hidup (jawaban: karena subjek yang bertahan paling lama dihilangkan sehingga masa hidup tampak lebih pendek).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konstruksi likelihood penyensoran kanan non-informatif untuk pendugaan titik; estimator Kaplan-Meier non-parametrik berada di luar Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas definisi likelihood sampel lengkap dari Bab 5 ke skema pengamatan tak lengkap (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memperlakukan amatan tersensor $\delta_i = 0$ seolah-olah gagal tepat pada waktu $c_i$ dengan memakai $f(c_i;\theta)$.</li>
    <li>Membuang seluruh baris tersensor dari fungsi likelihood.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. MLE laju Eksponensial dengan data tersensor kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup sederhana $\hat{\lambda}_{\text{MLE}} = \frac{d}{\sum_{i=1}^n t_i}$ untuk sebaran Eksponensial yang tersensor kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyubstitusikan $f(t_i;\lambda) = \lambda e^{-\lambda t_i}$ dan $S(t_i;\lambda) = e^{-\lambda t_i}$ ke likelihood tersensor</li>
    <li>Menyederhanakan jumlah kejadian $d = \sum_{i=1}^n \delta_i$ dan total waktu amatan $T = \sum_{i=1}^n t_i$</li>
    <li>Menyelesaikan persamaan skor dan memeriksa kasus batas $d = 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan luar biasa dari sebaran Eksponensial pada data tersensor kanan adalah bahwa $f(t;\lambda)$ dan $S(t;\lambda)$ sama-sama memuat faktor $e^{-\lambda t}$. Akibatnya, seluruh waktu pengamatan (gagal maupun tersensor) dijumlahkan menjadi total waktu eksposur $T$ (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $L(\lambda) = \prod_{i=1}^n (\lambda e^{-\lambda t_i})^{\delta_i} (e^{-\lambda t_i})^{1-\delta_i} = \lambda^d \exp\left(-\lambda \sum_{i=1}^n t_i\right)$, dengan $d = \sum_{i=1}^n \delta_i$.</li>
    <li>Ambil log-likelihood: $\ell(\lambda) = d\ln\lambda - \lambda T$, dengan $T = \sum_{i=1}^n t_i$.</li>
    <li>Turunkan terhadap $\lambda$: $\ell'(\lambda) = \frac{d}{\lambda} - T = 0$.</li>
    <li>Diperoleh $\hat{\lambda}_{\text{MLE}} = \frac{d}{T} = \frac{\sum_{i=1}^n \delta_i}{\sum_{i=1}^n t_i}$ dan $\hat{\beta}_{\text{MLE}} = \frac{T}{d}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: 5 komponen diuji hingga 20 jam. Tiga gagal di jam $6, 10, 14$ ($\delta=1$) dan dua masih hidup di jam $20$ ($\delta=0$). Maka $d = 3$, $T = 6+10+14+20+20 = 70$ jam, sehingga $\hat{\lambda}_{\text{MLE}} = 3/70 \approx 0{,}0429$ per jam dan rerata $\hat{\beta}_{\text{MLE}} = 70/3 \approx 23{,}33$ jam.</li>
    <li>Latihan 1: bila $d = 4$ kegagalan terjadi dengan total waktu uji gabungan $T = 100$ jam, hitung MLE laju dan skala Eksponensial (jawaban: $\hat{\lambda} = 0{,}04$ per jam, $\hat{\beta} = 25$ jam).</li>
    <li>Latihan 2: bila seluruh komponen belum ada yang gagal ($d = 0$) dengan total waktu $T = 80$ jam, tentukan nilai $\hat{\lambda}_{\text{MLE}}$ pada $[0,\infty)$ (jawaban: $L(\lambda)=e^{-80\lambda}$ turun ketat sehingga $\hat{\lambda} = 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung penduga titik laju konstan; uji beda dua laju tersensor dan selang kepercayaan di luar cakupan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kemiripan struktur dengan MLE Poisson dengan eksposur tak seragam pada Bab 8B (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membagi total waktu $T$ dengan jumlah seluruh unit $n$ alih-alih jumlah kegagalan $d$.</li>
    <li>Tidak memasukkan waktu pengamatan unit yang tersensor ke dalam total waktu $T$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Perumusan likelihood untuk data tersensor kiri dan tersensor selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kontribusi likelihood yang tepat ketika suatu amatan hanya diketahui kurang dari batas tertentu atau berada di antara dua waktu pengamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis kontribusi sensor kiri di batas $l_i$ sebagai $F(l_i;\theta) = P(X_i \le l_i)$</li>
    <li>Menulis kontribusi sensor selang $(l_i, u_i]$ sebagai $F(u_i;\theta) - F(l_i;\theta)$</li>
    <li>Menggabungkan amatan tepat, kanan, kiri, dan selang dalam satu likelihood</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemeriksaan berkala atau batas deteksi alat ukur, nilai kurang dari batas bawah $l_i$ mengalami penyensoran kiri, sedangkan kejadian di antara inspeksi $l_i$ dan $u_i$ mengalami penyensoran selang. Setiap jenis sensor diwakili tepat oleh peluang kejadian yang benar-benar teramati (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk amatan tepat $x_i$, masukkan kerapatan $f(x_i;\theta)$.</li>
    <li>Untuk sensor kiri pada batas $l_i$, masukkan peluang kumulatif $F(l_i;\theta)$.</li>
    <li>Untuk sensor kanan pada batas $c_i$, masukkan fungsi ketahanan $1 - F(c_i;\theta)$.</li>
    <li>Untuk sensor selang pada $(l_i, u_i]$, masukkan selisih $F(u_i;\theta) - F(l_i;\theta)$.</li>
    <li>Kalikan seluruh kontribusi (atau jumlahkan logaritmanya) untuk membentuk fungsi likelihood gabungan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dalam inspeksi mesin setiap 5 jam, satu unit rusak sebelum jam ke-5 (sensor kiri: $F(5;\theta)$), satu unit rusak antara jam ke-5 dan ke-10 (sensor selang: $F(10;\theta)-F(5;\theta)$), dan satu unit masih baik di jam ke-10 (sensor kanan: $1-F(10;\theta)$).</li>
    <li>Latihan 1: pada model Eksponensial($\lambda$), tulis ekspresi kontribusi untuk unit yang diamati rusak di antara jam ke-2 dan ke-6 (jawaban: $e^{-2\lambda} - e^{-6\lambda}$).</li>
    <li>Latihan 2: tulis ekspresi kontribusi sensor kiri untuk data Eksponensial($\lambda$) di bawah batas deteksi $t = 1$ (jawaban: $1 - e^{-\lambda}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan likelihood; optimasi numerik untuk sensor selang umumnya memakai prosedur Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan sensor kanan pada subbab A dan B (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membalik tanda pengurangan menjadi $F(l_i;\theta) - F(u_i;\theta)$ sehingga bernilai negatif.</li>
    <li>Menggunakan $1 - F(l_i;\theta)$ untuk data tersensor kiri padahal seharusnya $F(l_i;\theta)$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Perbedaan konseptual antara penyensoran dan pemotongan (truncation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan data terpotong dari data tersensor serta menyusun likelihood bersyarat dengan faktor pembagi peluang teramati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami bahwa pada pemotongan, amatan di luar rentang $[a, b]$ sama sekali tidak tercatat</li>
    <li>Menormalkan kerapatan dengan membagi $P(a \le X \le b;\theta) = F(b;\theta) - F(a;\theta)$</li>
    <li>Membandingkan efek pengabaian faktor normalisasi pada Poisson terpotong nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari penyensoran (di mana subjek di luar batas masih dihitung dalam ukuran sampel $n$), pada pemotongan subjek di luar selang pengamatan tidak masuk ke dalam sampel sama sekali. Karena itu, kerapatan tiap amatan harus dinormalkan ulang secara bersyarat (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk pemotongan ke selang $A$, tulis kerapatan bersyarat $f_{X|X\in A}(x;\theta) = \frac{f(x;\theta)}{P(X \in A;\theta)}$.</li>
    <li>Tulis log-likelihood sampel terpotong: $\ell(\theta) = \sum_{i=1}^n \ln f(x_i;\theta) - n\ln P(X \in A;\theta)$.</li>
    <li>Untuk contoh Poisson terpotong nol ($X \ge 1$), gunakan $P(X \ge 1;\lambda) = 1 - e^{-\lambda}$ sehingga $\ell(\lambda) = -n\lambda + \left(\sum_{i=1}^n x_i\right)\ln\lambda - n\ln(1-e^{-\lambda}) - C$.</li>
    <li>Turunkan terhadap $\lambda$ untuk memperoleh persamaan implisit $\frac{\lambda}{1 - e^{-\lambda}} = \bar{x}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila cacah penumpang per mobil (minimal 1) memiliki $\bar{x} = 2{,}0$, maka MLE Poisson terpotong nol memenuhi $\frac{\lambda}{1-e^{-\lambda}} = 2{,}0$, bukan $\hat{\lambda} = 2{,}0$. (Nilai sebenarnya sekitar $\hat{\lambda} \approx 1{,}594$, karena $\frac{1{,}594}{1-e^{-1{,}594}} \approx 2{,}000$.)</li>
    <li>Latihan 1: tulis persamaan likelihood bersyarat untuk data Eksponensial($\lambda$) yang terpotong kanan di $X \le c$ (jawaban: $f(x;\lambda) = \frac{\lambda e^{-\lambda x}}{1 - e^{-\lambda c}}$ untuk $0 \lt x \le c$).</li>
    <li>Latihan 2: pada Poisson terpotong nol, apakah $\hat{\lambda}_{\text{MLE}}$ lebih kecil atau lebih besar dari $\bar{x}$ (jawaban: lebih kecil, karena $1 - e^{-\lambda} \lt 1$ sehingga $\lambda = \bar{x}(1 - e^{-\lambda}) \lt \bar{x}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas perumusan titik untuk pemotongan sederhana; model pemotongan acak lanjutan di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan kritis antara likelihood tersensor (Bab 14A sampai C) dan likelihood terpotong bersyarat (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa membagi dengan $P(X \in A;\theta)$ pada data terpotong sehingga menaksir parameter seolah sampel lengkap.</li>
    <li>Mengira bahwa jumlah nol yang tak teramati dapat diganti dengan $n$ tersensor kiri.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pemodelan data tak lengkap untuk pendugaan titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan skema pencatatan data telah dipetakan secara akurat ke jenis likelihood yang sesuai sebelum menghitung MLE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi apakah setiap subjek memiliki status kejadian tepat, tersensor, atau terpotong</li>
    <li>Memeriksa kelayakan total pengamatan efektif dan asumsi independensi</li>
    <li>Menyusun verifikasi bentuk limit ketika batas sensor atau potong mendekati tak hingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji batas sederhana merupakan alat verifikasi ampuh untuk likelihood data tak lengkap: ketika batas sensor atau batas potong ditarik menuju tak hingga, fungsi likelihood harus kembali persis menjadi likelihood sampel lengkap (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tanyakan: apakah keberadaan subjek di luar batas pengamatan diketahui jumlahnya? Jika ya, gunakan penyensoran; jika tidak, gunakan pemotongan.</li>
    <li>Tulis fungsi log-likelihood lengkap beserta semua suku indikator dan pembagi bersyarat.</li>
    <li>Uji limit batas $c \to \infty$: pastikan suku sensor $S(c)$ menghilang dan $P(X \le c) \to 1$.</li>
    <li>Tentukan apakah persamaan skor memiliki solusi tertutup (Eksponensial tersensor kanan) atau memerlukan metode numerik (Poisson terpotong nol).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Eksponensial terpotong kanan di $c$, saat $c \to \infty$ maka $1 - e^{-\lambda c} \to 1$, sehingga kerapatan kembali ke $\lambda e^{-\lambda x}$ biasa.</li>
    <li>Latihan 1: sebuah survei hanya mencatat rumah tangga yang memiliki minimal 1 kendaraan; kategorikan sebagai tersensor atau terpotong (jawaban: terpotong kiri di nol, karena rumah tangga tanpa kendaraan tidak masuk sampel).</li>
    <li>Latihan 2: pada studi 100 baterai yang dihentikan pada jam ke-500, 12 baterai masih menyala; kategorikan 12 baterai tersebut (jawaban: tersensor kanan tipe I pada $c = 500$ jam).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan penyensoran dan pemotongan tanpa memasuki model regresi Cox atau analisis sintasan multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke teknik numerik yang dibutuhkan untuk menyelesaikan persamaan skor non-tertutup di Bab 15 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan satu rumus rata-rata biasa untuk data gabungan kejadian tepat dan sensor.</li>
    <li>Lupa mengecek asumsi penyensoran non-informatif pada perancangan studi.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 15: Metode Numerik Persamaan Skor: Newton-Raphson dan Skoring Fisher</h2></summary>

<p><strong>Catatan:</strong> Penggunaan fungsi skor, informasi teramati, Newton-Raphson, Skoring Fisher, dan teknik step halving untuk menyelesaikan MLE tanpa solusi tertutup.</p>

  <details>
  <summary><h3>A. Gagasan umum pencarian akar persamaan skor $U(\theta) = 0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan masalah penentuan MLE tanpa bentuk tertutup sebagai masalah pencarian akar fungsi skor $U(\theta) = \ell'(\theta) = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan fungsi skor $U(\theta) = \frac{d}{d\theta}\ell(\theta)$ dan informasi teramati $J(\theta) = -\ell''(\theta)$</li>
    <li>Menyatakan syarat berhenti iterasi berbasis toleransi langkah maupun toleransi skor</li>
    <li>Memeriksa kelayakan titik awal agar tetap berada di dalam ruang parameter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika persamaan skor $U(\theta) = \ell'(\theta) = 0$ tidak dapat diselesaikan secara aljabar (seperti pada Gamma, Weibull, atau Poisson terpotong nol), kita menggunakan iterasi numerik bertahap $\theta^{(t+1)}$ untuk mendekati akar $\hat{\theta}$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan fungsi log-likelihood $\ell(\theta)$, skor $U(\theta) = \ell'(\theta)$, dan informasi teramati $J(\theta) = -\ell''(\theta)$.</li>
    <li>Pilih tebakan awal $\theta^{(0)}$ yang sah (misalnya dari metode momen).</li>
    <li>Perbarui $\theta^{(t+1)}$ memakai aturan iterasi numerik yang dipilih (Newton-Raphson atau Skoring Fisher).</li>
    <li>Hentikan iterasi ketika $|\theta^{(t+1)} - \theta^{(t)}| \lt \varepsilon$ dan $|U(\theta^{(t+1)})| \lt \varepsilon$ (misalnya $\varepsilon = 10^{-6}$).</li>
    <li>Pastikan nilai $\ell''(\hat{\theta}) \lt 0$ (atau $J(\hat{\theta}) \gt 0$) agar akar yang ditemukan adalah maksimum lokal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk Poisson terpotong nol dengan $\bar{x} = 2{,}0$, fungsi skor setara dengan $g(\lambda) = \frac{\lambda}{1-e^{-\lambda}} - 2{,}0 = 0$.</li>
    <li>Latihan 1: nyatakan fungsi informasi teramati $J(\lambda) = -\ell''(\lambda)$ untuk Poisson standar $\ell(\lambda) = -n\lambda + S\ln\lambda$ (jawaban: $J(\lambda) = S/\lambda^2$).</li>
    <li>Latihan 2: mengapa memeriksa $|U(\theta)|$ saja tidak selalu cukup untuk memastikan maksimum (jawaban: karena $U(\theta)=0$ juga terpenuhi pada titik minimum atau titik belok, sehingga tanda $J(\theta) \gt 0$ tetap harus dicek).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas komputasi numerik akar persamaan skor; teori konvergensi asimtotik dan efisiensi dibahas di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan persamaan implisit yang dihasilkan oleh Bab 13 dan Bab 14 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Berhenti iterasi hanya karena langkah $|\theta^{(t+1)}-\theta^{(t)}|$ kecil tanpa memeriksa apakah $|U(\theta)|$ sudah mendekati nol.</li>
    <li>Mengabaikan pemeriksaan batas ruang parameter (misalnya $\lambda$ menjadi negatif di tengah iterasi).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Metode Newton-Raphson untuk persamaan skor satu parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus iterasi Newton-Raphson $\theta^{(t+1)} = \theta^{(t)} - \frac{\ell'(\theta^{(t)})}{\ell''(\theta^{(t)})}$ secara manual langkah demi langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan rumus Newton-Raphson dari deret Taylor orde pertama fungsi skor $U(\theta)$</li>
    <li>Menjalankan 2 sampai 3 iterasi manual pada contoh konkret</li>
    <li>Mengenali kecepatan konvergensi kuadratik dekat titik maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton-Raphson menghampiri kurva fungsi skor $U(\theta)$ di sekitar tebakan saat ini $\theta^{(t)}$ memakai garis singgungnya. Di dalam kerangka likelihood, rumus tersebut setara dengan $\theta^{(t+1)} = \theta^{(t)} + \frac{U(\theta^{(t)})}{J(\theta^{(t)})}$ dengan $J(\theta) = -\ell''(\theta)$ (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Dari deret Taylor: $0 \approx U(\theta^{(t+1)}) \approx U(\theta^{(t)}) + U'(\theta^{(t)})(\theta^{(t+1)} - \theta^{(t)})$.</li>
    <li>Selesaikan untuk pembaruan: $\theta^{(t+1)} = \theta^{(t)} - \frac{U(\theta^{(t)})}{U'(\theta^{(t)})} = \theta^{(t)} + \frac{\ell'(\theta^{(t)})}{J(\theta^{(t)})}$.</li>
    <li>Periksa bahwa selama $\ell$ cekung ($J(\theta^{(t)}) \gt 0$), langkah bergerak ke arah kenaikan $\ell(\theta)$.</li>
    <li>Ulangi sampai selisih dua iterasi berurutan lebih kecil dari toleransi yang ditetapkan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: cari MLE Poisson terpotong nol untuk $\bar{x} = 2$ dengan $g(\lambda) = \frac{\lambda}{1-e^{-\lambda}} - 2$. Turunannya $g'(\lambda) = \frac{1 - e^{-\lambda} - \lambda e^{-\lambda}}{(1-e^{-\lambda})^2}$. Mulai dari $\lambda^{(0)} = 1{,}5$: $g(1{,}5) \approx -0{,}0692$, $g'(1{,}5) \approx 0{,}7327$, sehingga $\lambda^{(1)} = 1{,}5 - (-0{,}0692)/0{,}7327 \approx 1{,}5944$ (hampir tepat ke nilai akar $\approx 1{,}5936$).</li>
    <li>Latihan 1: tulis pembaruan Newton-Raphson untuk persamaan skor $\ell(\lambda) = n\ln\lambda - \lambda S$ (jawaban: $\lambda^{(t+1)} = \lambda^{(t)} + \frac{n/\lambda^{(t)} - S}{n/(\lambda^{(t)})^2} = 2\lambda^{(t)} - \frac{S}{n}(\lambda^{(t)})^2$).</li>
    <li>Latihan 2: lakukan 1 iterasi dari $\lambda^{(0)} = 0{,}2$ untuk soal Latihan 1 dengan $n=4, S=16$ (jawaban: $\lambda^{(1)} = 0{,}4 - 4(0{,}04) = 0{,}24$, bergerak menuju nilai tepat $0{,}25$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada mekanika iterasi numerik satu parameter; versi multivariat dibahas singkat pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa bila $J(\theta^{(t)}) \gt 0$, metode Newton-Raphson bekerja cepat menuju maksimum lokal (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Keliru tanda tambah/kurang antara bentuk $-\ell'/\ell''$ dan $+\ell'/J$.</li>
    <li>Tetap melanjutkan iterasi tanpa pengecekan ketika nilai baru melompat ke luar domain (misalnya $\theta \le 0$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Metode Skoring Fisher dan perbedaannya dengan Newton-Raphson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengganti informasi teramati $J(\theta) = -\ell''(\theta)$ dengan nilai harapannya (informasi Fisher) $I(\theta) = E[-\ell''(\theta)]$ untuk meningkatkan kestabilan iterasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan informasi Fisher $I(\theta) = E[J(\theta)] = E[-\ell''(\theta)]$</li>
    <li>Menulis aturan pembaruan $\theta^{(t+1)} = \theta^{(t)} + \frac{U(\theta^{(t)})}{I(\theta^{(t)})}$</li>
    <li>Menunjukkan bahwa untuk keluarga eksponensial kanonik, Newton-Raphson dan Skoring Fisher identik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah yang jauh dari titik maksimum, fungsi log-likelihood kadang tidak cekung sehingga $J(\theta)$ bisa bernilai negatif dan membuat Newton-Raphson menyimpang menjauhi maksimum. Metode Skoring Fisher mengatasi hal ini dengan mengganti $J(\theta)$ memakai $I(\theta) = E[-\ell''(\theta)]$ yang selalu non-negatif (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung nilai harapan informasi Fisher: $I(\theta) = E[-\ell''(\theta)]$ (asalkan syarat reguleritas terpenuhi).</li>
    <li>Terapkan aturan iterasi: $\theta^{(t+1)} = \theta^{(t)} + \frac{\ell'(\theta^{(t)})}{I(\theta^{(t)})}$.</li>
    <li>Bandingkan dengan Newton-Raphson: bila $-\ell''(\theta)$ tidak memuat data $X_i$ (seperti pada Eksponensial dan Normal), maka $I(\theta) = J(\theta)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk sebaran Cauchy lokasi $f(x;\theta) = \frac{1}{\pi(1+(x-\theta)^2)}$, $J(\theta)$ dapat bernilai negatif pada data tertentu, tetapi informasi Fisher bernilai konstan positif $I(\theta) = n/2$, sehingga pembaruan Skoring Fisher $\theta^{(t+1)} = \theta^{(t)} + \frac{2}{n}\sum_{i=1}^n \frac{2(x_i-\theta^{(t)})}{1+(x_i-\theta^{(t)})^2}$ selalu bergerak naik.</li>
    <li>Latihan 1: tentukan apakah Newton-Raphson dan Skoring Fisher identik untuk pendugaan $\mu$ pada $N(\mu, \sigma^2)$ dengan $\sigma^2$ diketahui (jawaban: identik, karena $J(\mu) = -\ell''(\mu) = n/\sigma^2$ tidak memuat $X_i$).</li>
    <li>Latihan 2: pada sebaran Cauchy lokasi dengan $n=4$, berapa nilai tetap $I(\theta)$ yang dipakai Skoring Fisher (jawaban: $I(\theta) = 4/2 = 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat informasi Fisher sebagai batas bawah varians (ketidaksamaan Cramér-Rao) merupakan topik utama Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan komputasi titik maksimum dengan konsep informasi Fisher secara operasional tanpa melangkah ke pembuktian varians (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $I(\theta)$ adalah nilai harapan seluruh sampel $n$ amatan, bukan hanya satu amatan $I_1(\theta)$.</li>
    <li>Mengira Skoring Fisher selalu lebih cepat secara lokal dibanding Newton-Raphson (Newton-Raphson tetap kuadratik dekat akar).</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Perluasan Newton-Raphson ke dua parameter (vektor skor dan matriks Hessian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis bentuk matriks iterasi Newton-Raphson untuk pendugaan bersama dua parameter seperti Gamma atau Weibull.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun vektor skor $U(\theta) = (\partial\ell/\partial\theta_1, \partial\ell/\partial\theta_2)^T$</li>
    <li>Menyusun matriks informasi teramati $J(\theta) = -H(\theta)$ berukuran $2\times 2$</li>
    <li>Menulis pembaruan $\theta^{(t+1)} = \theta^{(t)} + [J(\theta^{(t)})]^{-1} U(\theta^{(t)})$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk model dua parameter $\theta = (\theta_1, \theta_2)^T$ tanpa solusi profil sederhana, pembaruan Newton-Raphson dilakukan serempak menggunakan invers matriks Hessian negatif (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung vektor gradien $U^{(t)} = \nabla \ell(\theta^{(t)})$.</li>
    <li>Hitung matriks Hessian $H^{(t)}$ berukuran $2\times 2$ dan bentuk $J^{(t)} = -H^{(t)}$.</li>
    <li>Pastikan $J^{(t)}$ definit positif agar langkah menuju arah naik lokal.</li>
    <li>Selesaikan sistem linear $J^{(t)} \Delta^{(t)} = U^{(t)}$ dan perbarui $\theta^{(t+1)} = \theta^{(t)} + \Delta^{(t)}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Gamma($\alpha,\beta$), profil $\alpha$ sering lebih mudah dan aman dibandingkan iterasi $2\times 2$ langsung, karena mereduksi dimensi menjadi satu variabel.</li>
    <li>Latihan 1: tulis ukuran matriks Hessian untuk model Normal($\mu,\sigma^2$) dengan kedua parameter tak diketahui (jawaban: $2\times 2$).</li>
    <li>Latihan 2: mengapa menyelesaikan sistem linear $J\Delta = U$ lebih disarankan daripada menghitung $J^{-1}$ secara eksplisit (jawaban: lebih stabil secara numerik dan lebih hemat komputasi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengenalkan bentuk aljabar dan strategi pemecahan; detail analisis galat numerik lanjutan berada di luar Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan bentuk Hessian yang sudah dikenalkan di Bab 9D menjadi algoritma komputasi umum (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah tanda saat mengganti $H$ menjadi $J = -H$ sehingga langkah justru bergerak menuju minimum.</li>
    <li>Mengabaikan kemungkinan bahwa $J^{(t)}$ tidak definit positif pada tebakan awal yang buruk.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Menangani kegagalan konvergensi, step halving, dan multi-puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teknik pengamanan numerik sederhana seperti <em>step halving</em> (pengecilan langkah) dan multi-start untuk mencegah divergensi atau terjebak di puncak lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa apakah $\ell(\theta^{(t+1)}) \gt \ell(\theta^{(t)})$ pada setiap langkah iterasi</li>
    <li>Menerapkan pengurangan langkah $\gamma = 1/2, 1/4, \dots$ bila nilai likelihood malah turun</li>
    <li>Menjalankan iterasi dari beberapa titik awal berbeda untuk model yang berpotensi multimodal (seperti Cauchy)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan skor yang memiliki banyak akar (seperti sebaran Cauchy) menuntut kewaspadaan tinggi: satu kali iterasi Newton-Raphson hanya menjamin menuju titik stasioner terdekat, bukan otomatis maksimum global (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung arah langkah $\Delta = [J(\theta^{(t)})]^{-1} U(\theta^{(t)})$.</li>
    <li>Uji $\theta_{\text{baru}} = \theta^{(t)} + \gamma \Delta$ mulai dari $\gamma = 1$.</li>
    <li>Jika $\theta_{\text{baru}}$ keluar dari domain atau $\ell(\theta_{\text{baru}}) \lt \ell(\theta^{(t)})$, bagi dua nilai $\gamma$ hingga terjadi kenaikan $\ell$.</li>
    <li>Untuk model non-cekung, ulangi dari $3$ sampai $5$ tebakan awal yang tersebar di rentang data lalu pilih hasil dengan nilai $\ell(\hat{\theta})$ tertinggi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sebaran Cauchy dengan data $x = (-10, 0, 10)$ memiliki beberapa puncak lokal di sekitar klaster amatan. Memulai iterasi dari median sampel lalu membandingkan dengan nilai dari $-5$ dan $5$ memastikan puncak global terpilih.</li>
    <li>Latihan 1: jika langkah penuh $\gamma = 1$ membuat parameter skala $\sigma$ menjadi negatif, tindakan pertama apa yang harus diambil (jawaban: kecilkan ukuran langkah $\gamma$, misalnya dibagi dua, sampai $\sigma_{\text{baru}} \gt 0$ dan likelihood meningkat).</li>
    <li>Latihan 2: bila tiga titik awal berbeda memberi tiga kandidat $(\hat{\theta}_1, \hat{\theta}_2, \hat{\theta}_3)$ dengan nilai $\ell = (-18{,}2;\, -15{,}4;\, -17{,}9)$, mana yang merupakan MLE global (jawaban: $\hat{\theta}_2$ karena menghasilkan nilai log-likelihood terbesar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi stokastik, algoritma EM penuh, atau simulasi MCMC di luar cakupan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan hasil numerik sebelum dibandingkan dengan metode momen di Bab 16 (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap akar pertama yang ditemukan solver selalu merupakan maksimum global.</li>
    <li>Menerima hasil iterasi yang tidak menaikkan nilai fungsi log-likelihood asli.</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Contoh iterasi lengkap: menyelesaikan MLE Gamma dengan Newton-Raphson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memandu satu perhitungan lengkap MLE parameter bentuk $\alpha$ Gamma dari tebakan awal metode momen hingga nilai $\hat{\alpha}$ konvergen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung $\bar{x}$, $\overline{\ln x}$, dan konstanta $s = \ln\bar{x} - \overline{\ln x}$</li>
    <li>Menerapkan iterasi $\alpha^{(t+1)} = \alpha^{(t)} - \frac{\ln\alpha^{(t)} - \psi(\alpha^{(t)}) - s}{1/\alpha^{(t)} - \psi'(\alpha^{(t)})}$</li>
    <li>Menghitung $\hat{\beta}_{\text{MLE}} = \bar{x}/\hat{\alpha}$ setelah $\hat{\alpha}$ konvergen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena turunan fungsi digamma $\psi(\alpha)$ adalah fungsi trigamma $\psi'(\alpha) = \psi_1(\alpha)$, persamaan skor profil Gamma di Bab 13B dapat diselesaikan sangat cepat dengan Newton-Raphson satu dimensi (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Dari sampel positif, hitung $s = \ln\bar{x} - \overline{\ln x} \gt 0$.</li>
    <li>Tetapkan titik awal $\alpha^{(0)} = \frac{1}{2s}$ (atau $\bar{x}^2/v$ dari metode momen).</li>
    <li>Definisikan $g(\alpha) = \ln\alpha - \psi(\alpha) - s$ dan $g'(\alpha) = \frac{1}{\alpha} - \psi_1(\alpha)$.</li>
    <li>Lakukan pembaruan $\alpha^{(t+1)} = \alpha^{(t)} - \frac{g(\alpha^{(t)})}{g'(\alpha^{(t)})}$ hingga $|\alpha^{(t+1)}-\alpha^{(t)}| \lt 10^{-6}$.</li>
    <li>Hitung parameter skala $\hat{\beta}_{\text{MLE}} = \bar{x}/\hat{\alpha}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk data dengan $\bar{x} = 8$ dan $s = \ln\bar{x} - \overline{\ln x} \approx 0{,}258$, tebakan awal $\alpha^{(0)} = 1/(2 \times 0{,}258) \approx 1{,}94$. Untuk $\alpha = 2$, diketahui $\psi(2) = 1 - \gamma_E \approx 0{,}4228$ (dengan konstanta Euler-Mascheroni $\gamma_E \approx 0{,}5772$), sehingga $\ln 2 - \psi(2) \approx 0{,}6931 - 0{,}4228 = 0{,}2704$, sangat dekat dengan $0{,}258$ dan nilai akar terletak sedikit di atas $\alpha = 2$.</li>
    <li>Latihan 1: tulis nilai $\ln\alpha - \psi(\alpha)$ di titik $\alpha = 1$ memakai $\psi(1) = -\gamma_E \approx -0{,}5772$ (jawaban: $0 - (-0{,}5772) = 0{,}5772$).</li>
    <li>Latihan 2: bila pada suatu sampel diperoleh $s = 0{,}5772$ dan $\bar{x} = 5$, tentukan MLE $(\hat{\alpha}, \hat{\beta})$ (jawaban: $\hat{\alpha} = 1$, $\hat{\beta} = 5/1 = 5$, tepat pada kasus Eksponensial).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterlacakan langkah numerik menggunakan nilai fungsi digamma dan trigamma baku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok komputasi MLE pada Bab 13 sampai 15 dan menjadi jembatan ke perbandingan menyeluruh MoM lawan MLE di Bab 16 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah tanda antara $-\psi(\alpha)$ dan turunannya $-\psi_1(\alpha)$ di dalam rumus Newton-Raphson.</li>
    <li>Lupa menghitung ulang $\hat{\beta} = \bar{x}/\hat{\alpha}$ setelah memperoleh $\hat{\alpha}$ yang baru.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan Praktis Metode Momen dan MLE</h2></summary>

<p><strong>Catatan:</strong> Peta kesamaan dan perbedaan aljabar antara MoM dan MLE, kasus momen tak berhingga, serta panduan pemilihan metode untuk masalah baru.</p>

  <details>
  <summary><h3>A. Daftar model saat Metode Momen dan MLE menghasilkan rumus identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi keluarga sebaran klasik di mana penduga metode momen dan maksimum likelihood menghasilkan ekspresi aljabar yang tepat sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa kesamaan rumus pada Bernoulli, Binomial, Geometrik, Poisson, Normal, dan Eksponensial</li>
    <li>Mengenali peran keluarga eksponensial kanonik di balik kesamaan ini</li>
    <li>Memastikan kesamaan pembagi $n$ pada varians Normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada banyak model dasar statistika, metode momen dan maksimum likelihood menghasilkan penduga titik yang persis sama. Contoh utamanya mencakup Bernoulli ($p$), Poisson ($\lambda$), Eksponensial ($\lambda$ atau $\beta$), Geometrik ($p$), serta Normal ($\mu$ dan $\sigma^2$ dengan pembagi $n$) (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun tabel perbandingan samping-ke-samping untuk $\hat{\theta}_{\text{MoM}}$ dan $\hat{\theta}_{\text{MLE}}$.</li>
    <li>Periksa kesamaan rumus: Bernoulli ($\bar{x}$), Poisson ($\bar{x}$), Eksponensial ($\hat{\lambda}=1/\bar{x}$, $\hat{\beta}=\bar{x}$), Normal ($\hat{\mu}=\bar{x}$, $\hat{\sigma}^2=\frac{1}{n}\sum_{i=1}^n (x_i-\bar{x})^2$).</li>
    <li>Konfirmasi bahwa kesamaan pada Normal hanya berlaku bila MoM memakai momen pusat kedua sampel $m_2' - \bar{x}^2$ (pembagi $n$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 10 lemparan koin muncul 7 angka. Kedua metode memberi $\hat{p}_{\text{MoM}} = \hat{p}_{\text{MLE}} = 0{,}7$.</li>
    <li>Latihan 1: sebutkan tiga model satu parameter yang menghasilkan rumus MoM dan MLE identik (jawaban: Bernoulli, Poisson, Eksponensial; juga Geometrik).</li>
    <li>Latihan 2: pada sampel Normal $2, 4, 6$, bandingkan hasil MoM dan MLE untuk $\sigma^2$ (jawaban: keduanya sama yaitu $\frac{4+0+4}{3} = 8/3 \approx 2{,}667$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan kesamaan bentuk aljabar penduga; evaluasi kualitas seperti efisiensi dibahas di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menghimpun kembali seluruh hasil Bab 3 sampai 4 dan Bab 7 sampai 10 dalam satu peta perbandingan yang utuh (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap varians sampel tak bias $S^2$ sebagai hasil metode momen atau MLE.</li>
    <li>Menggeneralisasi bahwa karena sama di model dasar, MoM dan MLE pasti selalu sama di semua model.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Daftar model saat Metode Momen dan MLE berbeda tajam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perbedaan bentuk dan perilaku numerik antara MoM dan MLE pada Seragam, Laplace, Gamma, Weibull, dan Pareto.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan $\hat{\theta}_{\text{MoM}} = 2\bar{x}$ lawan $\hat{\theta}_{\text{MLE}} = x_{(n)}$ pada Seragam$[0,\theta]$</li>
    <li>Membandingkan rerata sampel (MoM) lawan median sampel (MLE) pada Laplace</li>
    <li>Membandingkan kesederhanaan aljabar MoM lawan kebutuhan iterasi numerik MLE pada Gamma</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dukungan bergantung pada parameter (Seragam, Pareto) atau kerapatan memiliki sudut tajam/ekor berat (Laplace), penduga MoM dan MLE sering menghasilkan angka yang sangat berbeda (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pada Seragam$[0,\theta]$: MoM memberi $2\bar{x}$ sedangkan MLE memberi $x_{(n)}$.</li>
    <li>Pada Seragam$[a,b]$: MoM memberi $\bar{x} \pm \sqrt{3 m_2}$ sedangkan MLE memberi $(x_{(1)}, x_{(n)})$.</li>
    <li>Pada Laplace lokasi $\theta$: MoM memberi $\bar{x}$ sedangkan MLE memberi median sampel.</li>
    <li>Pada Gamma($\alpha,\beta$): MoM tertutup ($\bar{x}^2/m_2, m_2/\bar{x}$) sedangkan MLE implisit via fungsi digamma.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada data Seragam$[0,\theta]$ berupa $1, 2, 2, 11$, rata-ratanya $\bar{x}=4$. Maka $\hat{\theta}_{\text{MoM}} = 8$ (secara fisik mustahil karena ada amatan $11$!), sedangkan $\hat{\theta}_{\text{MLE}} = 11$ selalu konsisten dengan data.</li>
    <li>Latihan 1: untuk data Laplace $1, 2, 3, 4, 20$, hitung penduga lokasi MoM dan MLE (jawaban: $\hat{\theta}_{\text{MoM}} = 6$, $\hat{\theta}_{\text{MLE}} = 3$).</li>
    <li>Latihan 2: mengapa pada Seragam$[0,\theta]$ penduga MoM kadang melanggar dukungan data (jawaban: karena $2\bar{x}$ dapat lebih kecil dari nilai maksimum sampel $x_{(n)}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsistensi dukungan dan kemudahan komputasi; perbandingan MSE atau varians asimtotik disiapkan untuk Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa sifat konsistensi dengan dukungan data adalah keunggulan struktural MLE (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan $\hat{\theta}_{\text{MoM}} = 2\bar{x}$ tanpa memeriksa apakah hasilnya $\ge x_{(n)}$.</li>
    <li>Memilih rumus yang paling mudah dihitung tanpa mempertimbangkan ketidaksesuaian terhadap data.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Perbandingan kemudahan komputasi, invariansi, dan kebutuhan informasi awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelebihan dan kekurangan operasional antara Metode Momen dan MLE dalam alur kerja analisis data nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan kemudahan penurunan aljabar MoM terhadap MLE</li>
    <li>Menilai ketersediaan sifat invariansi langsung pada MLE</li>
    <li>Membandingkan ketahanan terhadap model yang hanya diketahui momennya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu metode pun yang mendominasi secara mutlak dalam setiap tahap analisis. MoM unggul dalam kesederhanaan hitung dan cocok sebagai tebakan awal, sedangkan MLE unggul karena invariansi, kepatuhan pada dukungan parameter, dan kemampuannya memanfaatkan data tersensor/terpotong (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan MoM bila: ingin rumus cepat untuk eksplorasi awal, membutuhkan titik awal iterasi numerik MLE, atau hanya momen distribusi yang diketahui.</li>
    <li>Gunakan MLE bila: data tersensor atau terpotong, membutuhkan kepatuhan ketat terhadap batas dukungan, atau memerlukan transformasi parameter via invariansi.</li>
    <li>Bandingkan nilai kedua penduga pada sampel yang sama sebagai pemeriksaan kewajaran model (selisih sangat besar bisa menandakan ketidaksesuaian distribusi).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dalam pemodelan klaim asuransi dengan sebaran Gamma, praktisi sering menghitung $(\hat{\alpha}_{\text{MoM}}, \hat{\beta}_{\text{MoM}})$ terlebih dahulu dalam hitungan detik, lalu memasukkannya sebagai tebakan awal ke Newton-Raphson MLE.</li>
    <li>Latihan 1: metode mana yang secara alami mengakomodasi data tersensor kanan pada studi waktu hidup (jawaban: MLE, karena fungsi likelihood dapat menggabungkan $f(t_i)$ dan $S(c_i)$).</li>
    <li>Latihan 2: kapan perbedaan mencolok antara hasil MoM dan MLE berfungsi sebagai alarm diagnostik (jawaban: saat sebaran model yang diasumsikan tidak cocok dengan bentuk data atau terdapat pencilan kuat).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pemeringkatan efisiensi asimtotik formal yang menjadi inti materi Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis alur hibrida MoM sebagai inisialisasi MLE dari Bab 13E dan 15F (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memandang MoM sebagai metode usang yang tidak perlu dihitung lagi.</li>
    <li>Melupakan bahwa MoM tidak dapat langsung dipakai jika momen populasi tak berhingga (seperti pada sebaran Cauchy).</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Kasus ketika momen populasi tidak ada tetapi MLE tetap berjalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan mendasar Metode Momen pada sebaran berekor sangat berat seperti Cauchy dan bagaimana MLE tetap memberikan penduga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengingat bahwa sebaran Cauchy tidak memiliki rerata maupun varians berhingga</li>
    <li>Menunjukkan bahwa persamaan momen $E[X]=\bar{x}$ gagal didefinisikan</li>
    <li>Memastikan fungsi likelihood Cauchy tetap terdefinisi untuk semua sampel real</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode momen mutlak bergantung pada keberadaan momen populasi berhingga $E[X^k]$. Pada sebaran Cauchy($\theta$) dengan kerapatan $f(x;\theta) = \frac{1}{\pi(1+(x-\theta)^2)}$, baik rerata maupun varians tidak berhingga, sehingga metode momen sama sekali tidak dapat diterapkan (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah $E[|X|^k] \lt \infty$ sebelum menerapkan metode momen orde ke-$k$.</li>
    <li>Untuk Cauchy, karena integral $\int_{-\infty}^\infty |x| f(x;\theta)\,dx$ divergen, batalkan penerapan MoM.</li>
    <li>Susun log-likelihood Cauchy: $\ell(\theta) = -n\ln\pi - \sum_{i=1}^n \ln(1+(x_i-\theta)^2)$.</li>
    <li>Cari nilai maksimum secara numerik (misalnya memakai Skoring Fisher Bab 15C dengan tebakan awal median sampel).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada data Cauchy berukuran 5 yaitu $-4, 0, 1, 2, 100$, rata-ratanya ditarik menjadi $19{,}8$ oleh pencilan $100$ dan tidak menduga pusat $\theta$. Sebaliknya, memaksimumkan likelihood Cauchy (diinisialisasi di median $1$) memberi puncak dekat $1$.</li>
    <li>Latihan 1: apakah metode momen orde pertama dapat diterapkan pada sebaran Pareto dengan parameter bentuk $\alpha = 0{,}8$ (jawaban: tidak, karena rerata Pareto hanya berhingga jika $\alpha \gt 1$).</li>
    <li>Latihan 2: pada sebaran Cauchy, tebakan awal apa yang aman menggantikan $\bar{x}$ untuk iterasi MLE (jawaban: median sampel).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan keberadaan penduga titik; distribusi sampel dari $\hat{\theta}_{\text{MLE}}$ Cauchy di luar cakupan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas penerapan momen di Bab 2 sampai 4 dengan ketangguhan formulasi likelihood di Bab 5 sampai 15 (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tetap menghitung $\bar{x}$ untuk sebaran Cauchy lalu menganggapnya sebagai penduga momen sah.</li>
    <li>Menganggap karena metode momen gagal, tidak ada penduga titik sama sekali untuk sebaran berekor berat.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Panduan pemilihan metode pendugaan titik untuk masalah baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pohon keputusan ringkas bagi pembaca untuk memilih antara MoM, MLE tertutup, MLE batas dukungan, atau MLE numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: memeriksa keberadaan momen dan ketergantungan dukungan pada parameter</li>
    <li>Langkah 2: memeriksa apakah terdapat penyensoran atau pemotongan</li>
    <li>Langkah 3: menentukan jalur analitik tertutup atau iterasi numerik berbasis tebakan awal MoM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam situasi soal baru yang belum dikenal, urutan pemeriksaan terstruktur mempercepat penentuan metode pendugaan titik paling tepat sekaligus mencegah penggunaan rumus yang melanggar syarat model (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah data bersifat tak lengkap (tersensor/terpotong): jika ya, gunakan MLE dengan likelihood Bab 14.</li>
    <li>Periksa apakah dukungan bergantung pada parameter: jika ya, gunakan indikator statistik urutan Bab 11.</li>
    <li>Periksa apakah model mulus dan mempunyai bentuk tertutup: jika ya, selesaikan $\ell'(\theta)=0$ dan verifikasi $\ell''(\theta)\lt 0$.</li>
    <li>Jika persamaan skor implisit, hitung tebakan awal MoM lalu jalankan Newton-Raphson atau Skoring Fisher (Bab 15).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk waktu hidup komponen yang 20% datanya masih berjalan saat uji berakhir dan diduga Weibull, jalur yang dipilih adalah likelihood tersensor kanan (Bab 14A) diikuti optimasi numerik (Bab 15).</li>
    <li>Latihan 1: jalur mana yang tepat untuk sampel lengkap $X_1,\dots,X_n \sim \text{Seragam}[0,\theta]$ (jawaban: MLE dukungan bergantung parameter memakai $x_{(n)}$, Bab 11A).</li>
    <li>Latihan 2: jalur mana yang tepat untuk sampel lengkap $X_1,\dots,X_n \sim \text{Poisson}(\lambda)$ (jawaban: MLE tertutup atau MoM yang keduanya memberi $\bar{x}$, Bab 8A).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berhenti pada pemilihan dan perhitungan penduga titik; pemilihan penduga berdasarkan kriteria kualitas statistik dipelajari di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan perbandingan teknis sebelum masuk ke kompilasi kesalahan umum dan verifikasi di Bab 17 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menghafal rumus dari daftar tanpa memeriksa asumsi bentuk data dan dukungan.</li>
    <li>Melompati langkah verifikasi titik maksimum setelah memperoleh solusi.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum, Kasus Batas, dan Verifikasi</h2></summary>

<p><strong>Catatan:</strong> Kompilasi kesalahan aljabar dan konseptual tersering dalam pendugaan titik beserta daftar periksa verifikasi numerik akhir.</p>

  <details>
  <summary><h3>A. Kesalahan mengabaikan dukungan dan menurunkan indikator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan memperbaiki kesalahan klasik berupa diferensiasi buta pada model dengan batas dukungan yang memuat parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi gejala kegagalan diferensiasi seperti persamaan $c/\theta = 0$ tanpa solusi</li>
    <li>Memeriksa kembali keberadaan fungsi indikator $\mathbf{1}\{\cdot\}$ sejak baris pertama</li>
    <li>Memverifikasi hasil dengan membandingkan nilai $L(\hat{\theta})$ terhadap titik yang melanggar batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Salah satu sumber kesalahan paling umum dalam ujian maupun analisis praktis adalah melupakan syarat dukungan $a(\theta) \le x_i \le b(\theta)$ saat membentuk likelihood. Begitu faktor indikator dibuang, solusi palsu atau kesimpulan salah bahwa MLE tidak ada langsung muncul (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selalu tulis kerapatan lengkap beserta fungsi indikator dukungannya.</li>
    <li>Konversikan seluruh pertidaksamaan sampel menjadi syarat bagi parameter memakai $x_{(1)}$ dan $x_{(n)}$.</li>
    <li>Jangan pernah menurunkan fungsi indikator; gunakan analisis kemonotonan $L(\theta)$ di daerah yang sah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $f(x;\theta) = \frac{2x}{\theta^2}$ untuk $0 \le x \le \theta$, menulis $\ell'(\theta)=-2n/\theta=0$ adalah keliru. Solusi benarnya adalah $\hat{\theta}_{\text{MLE}} = x_{(n)}$.</li>
    <li>Latihan 1: tentukan MLE $\theta$ untuk $f(x;\theta) = \frac{2x}{\theta^2}\mathbf{1}\{0 \le x \le \theta\}$ dari data $1, 3, 2$ (jawaban: $\hat{\theta} = 3$).</li>
    <li>Latihan 2: mengapa $\theta = 2{,}5$ bukan kandidat sah untuk data pada Latihan 1 (jawaban: karena amatan $x=3$ berada di luar dukungan sehingga $L(2{,}5) = 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pencegahan galat perhitungan penduga titik sesuai cakupan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali prosedur diagnostik Bab 11F pada contoh jebakan umum (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap setiap kerapatan selalu sah untuk seluruh $x \in \mathbb{R}$.</li>
    <li>Membuang tanda fungsi indikator begitu melakukan perkalian $\prod_{i=1}^n$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Kesalahan tertukar antara parameter laju, skala, dan pembagi $n$ lawan $n-1$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan notasi akibat konvensi parametrisasi berbeda antar buku ajar dan perangkat lunak statistika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa apakah Eksponensial dan Gamma memakai laju $\lambda$ atau skala $\beta = 1/\lambda$</li>
    <li>Memeriksa apakah Geometrik menghitung total percobaan $x \ge 1$ atau gagal sebelum sukses $y \ge 0$</li>
    <li>Memeriksa konsistensi pembagi $n$ pada MLE varians Normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak ketidaksesuaian angka antar pembaca terjadi bukan karena salah aljabar, melainkan karena dua konvensi parametrisasi yang sama-sama lazim di literatur statistika. Mencatat rumus $f(x;\theta)$ secara eksplisit di awal pengerjaan menghilangkan ambiguitas ini (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan rumus eksplisit $f(x;\theta)$ dan satuan parameter sebelum mulai menurunkan.</li>
    <li>Periksa satuan hasil akhir: rerata waktu bersatuan jam, sedangkan laju bersatuan kejadian per jam.</li>
    <li>Saat melaporkan varians MLE, tulis secara tegas bahwa pembaginya $n$ (bukan $n-1$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila rerata waktu tunggu antar pelanggan adalah $\bar{x} = 4$ menit, maka skala $\hat{\beta} = 4$ menit sedangkan laju $\hat{\lambda} = 0{,}25$ pelanggan/menit.</li>
    <li>Latihan 1: sebuah buku menuliskan $f(x;\theta) = \frac{1}{\theta}e^{-x/\theta}$. Jika data memiliki $\bar{x} = 10$, apakah $\hat{\theta} = 10$ atau $0{,}1$ (jawaban: $\hat{\theta} = 10$, karena $\theta$ adalah parameter skala).</li>
    <li>Latihan 2: pada sampel $n=10$ dari Normal, keluaran perangkat lunak menampilkan $S^2 = 50$ (pembagi $n-1$). Hitung nilai $\hat{\sigma}^2_{\text{MLE}}$ yang benar (jawaban: $\frac{9}{10}(50) = 45$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kejelasan konvensi penduga titik tanpa meninjau pembuktian sifat bias pembagi $n-1$ (Buku 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi notasi di seluruh Buku 10 terhadap rujukan utama (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyalin rumus $\hat{\lambda} = 1/\bar{x}$ padahal soal memakai kerapatan skala $\frac{1}{\theta}e^{-x/\theta}$.</li>
    <li>Melaporkan varians sampel $S^2$ dengan label MLE.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Kesalahan mengabaikan uji turunan kedua dan membedakan maksimum dari minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap kandidat akar $\ell'(\theta)=0$ diperiksa agar bukan titik minimum, titik belok, atau solusi di luar domain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa tanda $\ell''(\hat{\theta}) \lt 0$ atau determinan matriks Hessian pada kasus multivariat</li>
    <li>Memeriksa perilaku batas $\ell(\theta)$ saat $\theta$ mendekati tepi ruang parameter</li>
    <li>Membandingkan nilai $\ell(\hat{\theta})$ dengan beberapa titik uji di sekitar $\hat{\theta}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu $\ell'(\theta)=0$ hanya menemukan titik stasioner. Tanpa uji turunan kedua atau argumen kecekungan global, tidak ada jaminan bahwa titik tersebut memaksimumkan likelihood (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selesaikan $\ell'(\theta)=0$ untuk mendapatkan semua kandidat titik kritis $\theta^*$.</li>
    <li>Evaluasi $\ell''(\theta^*)$ untuk memastikan nilainya negatif (atau cek perubahan tanda $\ell'$ dari $+$ ke $-$).</li>
    <li>Periksa apakah $\ell(\theta)$ mencapai nilai lebih tinggi di batas ruang parameter daripada di titik kritis.</li>
    <li>Pilih kandidat di dalam domain yang memberi nilai $\ell(\theta)$ paling besar secara global.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada fungsi contoh kuartik dua puncak, satu titik stasioner bisa berupa minimum lokal di antara dua maksimum lokal. Membandingkan nilai $\ell$ di seluruh kandidat langsung menyingkirkan minimum lokal.</li>
    <li>Latihan 1: jika $\ell'(\theta_0)=0$ dan $\ell''(\theta_0) = +5$, apakah $\theta_0$ adalah MLE (jawaban: bukan, karena $\ell'' \gt 0$ menandakan minimum lokal).</li>
    <li>Latihan 2: pada fungsi $\ell(p) = s\ln p + (n-s)\ln(1-p)$ dengan $0 \lt s \lt n$, buktikan $\ell''(p) \lt 0$ untuk seluruh $p \in (0,1)$ (jawaban: $-\frac{s}{p^2} - \frac{n-s}{(1-p)^2}$ adalah jumlah dua suku negatif ketat).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup verifikasi optimasi titik maksimum global.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali langkah wajib verifikasi dari Bab 6 dan Bab 9D (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Berhenti tepat setelah mendapatkan akar persamaan pertama tanpa mengecek $\ell''(\theta)$.</li>
    <li>Lupa mengecek apakah akar berada di dalam domain yang sah (misalnya $p \in [0,1]$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Menangani data ekstrem: seluruh nol, seluruh sukses, atau varians nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani secara tepat kasus batas ketika sampel tidak mengandung variasi atau hanya memuat kejadian satu jenis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa MLE Bernoulli saat $s=0$ atau $s=n$ pada domain tertutup $[0,1]$ vs terbuka $(0,1)$</li>
    <li>Memeriksa MLE Poisson saat seluruh amatan bernilai nol ($S=0$)</li>
    <li>Memeriksa MLE varians Normal saat seluruh amatan identik ($x_1 = \dots = x_n$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ukuran sampel kecil, sangat mungkin seluruh amatan bernilai sama atau nol. Pada kondisi ini, bentuk log-likelihood standar tidak memiliki akar interior, tetapi nilai batas mungkin masih sah tergantung bagaimana ruang parameter $\Theta$ didefinisikan (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah $s=0$ atau $s=n$ (Bernoulli), $\sum x_i = 0$ (Poisson/Eksponensial), atau $\sum(x_i-\bar{x})^2 = 0$ (Normal).</li>
    <li>Tuliskan $L(\theta)$ asli tanpa logaritma dan amati arah kemonotonannya di seluruh ruang parameter $\Theta$.</li>
    <li>Jika batasnya termasuk dalam $\Theta$ (misalnya $p \in [0,1]$), laporkan nilai batas tersebut sebagai MLE.</li>
    <li>Jika batasnya tidak termasuk dalam $\Theta$ (misalnya $\sigma^2 \gt 0$), nyatakan secara jujur bahwa MLE tidak tercapai di $\Theta$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila 5 amatan Normal seluruhnya bernilai $12$, maka $L(\mu=12, v) = (2\pi v)^{-5/2} \to \infty$ saat $v \to 0^+$. Karena $v \gt 0$, MLE $(\mu, v)$ tidak tercapai di ruang parameter.</li>
    <li>Latihan 1: bila $n=6$ amatan Bernoulli semuanya sukses ($s=6$), sebutkan nilai MLE pada ruang $\Theta = [0,1]$ (jawaban: $\hat{p}_{\text{MLE}} = 1$).</li>
    <li>Latihan 2: bila $n=5$ amatan Poisson semuanya bernilai $0$, sebutkan nilai MLE pada $\Theta = [0,\infty)$ (jawaban: $\hat{\lambda}_{\text{MLE}} = 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendekatan penalised likelihood atau Bayesian untuk menghindari estimasi nol.</p>

  <h4>Keterkaitan</h4>
  <p>Mengumpulkan semua kasus batas dari Bab 7 sampai 14 dalam satu panduan verifikasi terpadu (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan rumus pembagian dengan nol lolos dalam perhitungan otomatis.</li>
    <li>Menyatakan $\hat{\sigma}^2 = 0$ padahal kerapatan Normal hanya terdefinisi untuk $\sigma^2 \gt 0$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Kesalahan aljabar saat mengambil logaritma produk likelihood</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan memperbaiki kesalahan manipulasi logaritma yang sering muncul saat mengubah $L(\theta)$ menjadi $\ell(\theta)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan $\ln\left(\prod_{i=1}^n a_i\right) = \sum_{i=1}^n \ln a_i$ (bukan $\prod \ln a_i$)</li>
    <li>Memastikan $\ln(\theta^n) = n\ln\theta$ dan konstanta perkalian berubah menjadi penjumlahan terpisah</li>
    <li>Memeriksa kelengkapan indeks $\sum_{i=1}^n$ pada suku yang tidak bergantung indeks $i$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir seluruh kesalahan aljabar dalam penurunan MLE berasal dari manipulasi logaritma yang terburu-buru, terutama lupa mengalikan suku konstan terhadap $i$ dengan ukuran sampel $n$ (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Lakukan langkah bertahap: tulis $\prod_{i=1}^n$ secara penuh sebelum mengambil $\ln$.</li>
    <li>Untuk setiap faktor yang tidak memuat indeks $i$ (seperti $\lambda$ atau $(2\pi\sigma^2)^{-1/2}$), pangkatkan dengan $n$ terlebih dahulu.</li>
    <li>Periksa kembali hasil $\sum_{i=1}^n \ln f(x_i;\theta)$ dengan menguji nilai $n=1$ dan $n=2$ secara manual.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $f(x;\lambda) = \lambda e^{-\lambda x}$, $\prod_{i=1}^n f(x_i;\lambda) = \lambda^n e^{-\lambda \sum_{i=1}^n x_i}$, sehingga $\ell(\lambda) = n\ln\lambda - \lambda\sum_{i=1}^n x_i$ (bukan $\ln\lambda - \lambda\sum x_i$).</li>
    <li>Latihan 1: perbaiki ekspresi salah $\ell(\sigma^2) = -\frac{1}{2}\ln\sigma^2 - \frac{1}{2\sigma^2}\sum_{i=1}^n (x_i-\mu)^2$ untuk sampel berukuran $n$ (jawaban: suku pertama seharusnya $-\frac{n}{2}\ln\sigma^2$).</li>
    <li>Latihan 2: sederhanakan $\ln\left(\prod_{i=1}^n \theta x_i^{\theta-1}\right)$ (jawaban: $n\ln\theta + (\theta-1)\sum_{i=1}^n \ln x_i$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada akurasi penurunan fungsi log-likelihood.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perlindungan praktis terhadap kesalahan teknis di seluruh penurunan Bab 5 sampai 14 (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\sum_{i=1}^n \ln(x_i + \theta)$ sebagai $\ln(\sum x_i + n\theta)$.</li>
    <li>Lupa mengalikan koefisien $\ln \theta$ dengan ukuran sampel $n$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Daftar periksa verifikasi numerik akhir sebelum melaporkan penduga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan protokol audit mandiri lima langkah untuk memverifikasi setiap nilai $\hat{\theta}_{\text{MoM}}$ atau $\hat{\theta}_{\text{MLE}}$ yang diperoleh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan domain: apakah $\hat{\theta} \in \Theta$ dan mematuhi dukungan semua amatan?</li>
    <li>Pemeriksaan satuan dan skala: apakah nilai sepadan dengan rerata atau rentang data?</li>
    <li>Pemeriksaan lokalitas nilai likelihood: apakah $\ell(\hat{\theta}) \ge \ell(\hat{\theta} \pm \delta)$?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum sebuah penduga titik digunakan atau dilaporkan, pemeriksaan mandiri cepat melalui lima kriteria sederhana mampu menangkap sebagian besar kesalahan aljabar maupun salah ketik numerik (Wackerly et al., 2008) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Domain: pastikan $\hat{\theta} \in \Theta$ (misalnya $\hat{p} \in [0,1]$, $\hat{\sigma}^2 \gt 0$, $\hat{a} \le x_{(1)}$, $\hat{b} \ge x_{(n)}$).</li>
    <li>Skala dan kewajaran: bandingkan $\hat{\mu}$ terhadap rentang sampel dan $\hat{\sigma}$ terhadap kira-kira seperempat rentang data.</li>
    <li>Substitusi balik: masukkan $\hat{\theta}$ ke persamaan momen atau persamaan skor $U(\hat{\theta})$ dan pastikan mendekati $0$.</li>
    <li>Uji gangguan kecil: hitung $\ell(\hat{\theta})$ dan bandingkan dengan $\ell(\hat{\theta}-\delta)$ serta $\ell(\hat{\theta}+\delta)$ untuk memastikan posisi puncak.</li>
    <li>Dokumentasi: catat metode (MoM/MLE), konvensi parametrisasi, dan penanganan kasus batas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila dari sampel $n=5$ ($x = 2, 4, 5, 6, 8$) diperoleh $\hat{\mu}=5$ dan $\hat{\sigma}^2_{\text{MLE}}=4$, substitusi ke $U(\mu)$ memberi $0$, dan menggeser $\hat{\sigma}^2$ ke $3{,}9$ atau $4{,}1$ menurunkan nilai $\ell(5, v)$.</li>
    <li>Latihan 1: seseorang menghitung $\hat{p}_{\text{MLE}} = 1{,}25$ dari data binomial; langkah verifikasi mana yang langsung menggagalkannya (jawaban: pemeriksaan domain, karena peluang harus berada di $[0,1]$).</li>
    <li>Latihan 2: seseorang melaporkan $\hat{\theta}_{\text{MLE}} = 8$ untuk $\text{Seragam}[0,\theta]$ pada data $\{1, 3, 5, 10\}$; apa temuan auditnya (jawaban: melanggar dukungan sampel karena $8 \lt x_{(n)} = 10$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup tahap verifikasi pendugaan titik sebelum sintesis akhir dan transisi ke Buku 11 di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum disiplin audit numerik dari seluruh bab Buku 10 (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melaporkan angka langsung dari kalkulator tanpa pemeriksaan domain dan kewajaran skala.</li>
    <li>Lupa mengecek ulang nilai $U(\hat{\theta}) \approx 0$ pada soal numerik.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan Peta Jalan Menuju Buku 11–13</h2></summary>

<p><strong>Catatan:</strong> Ringkasan lintas keluarga rumus MoM dan MLE, batas pertanyaan Buku 10, serta peta jalan menuju kajian sifat penduga (Buku 11) dan selang kepercayaan (Buku 12–13).</p>

  <details>
  <summary><h3>A. Ringkasan peta rumus Metode Momen dan MLE lintas sebaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun seluruh rumus penduga titik utama yang telah diturunkan sepanjang Buku 10 ke dalam satu referensi terstruktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengelompokkan rumus berdasarkan keluarga diskret, kontinu mulus, dukungan bergantung parameter, dan implisit</li>
    <li>Memeriksa kembali notasi dan konvensi parametrisasi tiap rumus</li>
    <li>Menandai sebaran di mana MoM dan MLE identik versus berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sepanjang Buku 10, kita telah menurunkan penduga titik untuk seluruh sebaran baku dengan dua prinsip utama: menyamakan momen populasi ke momen sampel (MoM) serta memaksimumkan peluang gabungan sampel (MLE). Sintesis lintas keluarga ini merujuk pada cakupan baku statistika matematika (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Keluarga diskret: Bernoulli/Binomial ($\hat{p}=\bar{x}$ atau $S/N$), Geometrik ($1/\bar{x}$ untuk $X\ge 1$), Poisson ($\bar{x}$ atau $\sum x_i/\sum t_i$), Multinomial ($\hat{p}_j=x_j/n$).</li>
    <li>Keluarga kontinu mulus: Normal ($\hat{\mu}=\bar{x}$, $\hat{\sigma}^2=\frac{1}{n}\sum(x_i-\bar{x})^2$), Eksponensial ($\hat{\lambda}=1/\bar{x}$, $\hat{\beta}=\bar{x}$), Rayleigh ($\sqrt{\frac{1}{2n}\sum x_i^2}$).</li>
    <li>Keluarga batas dukungan: Seragam$[0,\theta]$ ($\hat{\theta}=x_{(n)}$ vs MoM $2\bar{x}$), Seragam$[a,b]$ ($(x_{(1)}, x_{(n)})$), Eksponensial tergeser ($\hat{\theta}=x_{(1)}$, $\hat{\lambda}=1/(\bar{x}-x_{(1)})$), Pareto ($\hat{x}_m=x_{(1)}$, $\hat{\alpha}=n/\sum\ln(x_i/x_{(1)})$).</li>
    <li>Keluarga tak terdiferensiasi dan implisit: Laplace (median dan rata-rata simpangan mutlak), Gamma/Weibull (profil numerik dengan tebakan awal MoM).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: perhatikan keseragaman bahwa pada Bernoulli, Poisson, Normal, dan Eksponensial, statistik $\bar{x}$ muncul berulang baik dalam MoM maupun MLE.</li>
    <li>Latihan 1: sebutkan pasangan penduga MLE untuk sebaran Pareto baku (jawaban: $\hat{x}_m = x_{(1)}$ dan $\hat{\alpha} = n / \sum_{i=1}^n \ln(x_i/x_{(1)})$).</li>
    <li>Latihan 2: sebutkan perbedaan rumus antara MLE varians Normal dan varians sampel lazim $S^2$ (jawaban: MLE membagi dengan $n$, sedangkan $S^2$ membagi dengan $n-1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum rumus penduga titik; evaluasi sifat statistiknya dibahas mulai Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis hasil Bab 2 sampai Bab 16 menjadi referensi ringkas satu tempat (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghafal daftar rumus akhir tanpa memahami konvensi parametrisasi tiap sebaran.</li>
    <li>Mencampuradukkan rumus sampel lengkap dengan rumus data tersensor kanan.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Tiga pertanyaan kunci yang tidak dijawab oleh Buku 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami batas pengetahuan pendugaan titik murni: mengapa kita belum tahu seberapa dekat $\hat{\theta}$ dengan $\theta$, apakah $\hat{\theta}$ bias, dan berapa rentang ketidakpastiannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: Apakah rata-rata nilai penduga tepat mengenai parameter sebenarnya (ketakbiasan)?</li>
    <li>Pertanyaan 2: Seberapa besar sebaran (varians/MSE) nilai penduga bila pengambilan sampel diulang?</li>
    <li>Pertanyaan 3: Bagaimana menyatakan ketidakpastian pendugaan dalam bentuk selang?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 10 sengaja berhenti pada konstruksi satu angka penduga $\hat{\theta}$. Namun dalam sains dan pengambilan keputusan, satu angka tunggal belum memberi tahu mutu statistik penduga maupun tingkat ketidakpastiannya (Wasserman, 2004) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Amati fakta bahwa bila sampel acak baru diambil, nilai $\hat{\theta}$ akan berubah mengikuti variasi sampel.</li>
    <li>Oleh karena itu, kita perlu menilai perilaku penduga sebagai peubah acak $\hat{\theta}(X_1,\dots,X_n)$.</li>
    <li>Kebutuhan tersebut langsung melahirkan agenda kajian Buku 11 (kualitas dan sifat penduga) serta Buku 12 sampai 13 (selang kepercayaan).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mengetahui $\hat{\sigma}^2_{\text{MLE}} = 4$ dari sampel $n=5$ belum menjawab apakah penduga itu cenderung lebih kecil dari $\sigma^2$ sebenarnya (jawabannya dibuktikan di Buku 11).</li>
    <li>Latihan 1: sebutkan satu alasan praktis mengapa dua metode (MoM dan MLE) yang menghasilkan angka berbeda perlu dibandingkan secara teoretis di Buku 11 (jawaban: untuk menentukan mana yang memiliki bias, varians, atau MSE lebih kecil).</li>
    <li>Latihan 2: mengapa satu angka $\hat{p} = 0{,}60$ dari $n=10$ tidak setara dengan $\hat{p} = 0{,}60$ dari $n=1000$ (jawaban: ukuran ketidakpastiannya berbeda jauh, yang akan dikuantifikasi oleh galat baku dan selang kepercayaan di Buku 11 sampai 13).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya merumuskan pertanyaan penghubung dan tidak menurunkan teori Buku 11 sampai 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menegakkan Batas Cakupan Buku 10 secara transparan dan menyiapkan transisi ke jilid berikutnya (Hogg et al., 2022) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap penduga titik tunggal sudah menyatakan kepastian mutlak atas nilai parameter populasi.</li>
    <li>Mencampurkan interpretasi selang kepercayaan ke dalam laporan pendugaan titik.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Peta jalan menuju Buku 11: kualitas dan sifat penduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan prasyarat dari Buku 10 yang akan langsung dianalisis pada Buku 11 (bias, varians, MSE, konsistensi, kecukupan, dan efisiensi Cramér-Rao).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan contoh $\hat{\sigma}^2_{\text{MLE}}$ dan $\hat{\theta}_{\text{MLE}} = X_{(n)}$ dengan kajian ketakbiasan</li>
    <li>Menghubungkan fungsi skor $U(\theta)$ dan informasi Fisher $I(\theta)$ dengan batas Cramér-Rao</li>
    <li>Menghubungkan statistik ringkas $(S, \bar{X}, X_{(n)})$ dengan konsep statistik cukup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh penduga yang baru dibangun di Buku 10 menjadi objek kajian utama di Buku 11. Di sanalah kita menilai apakah sebuah penduga tak bias, konsisten, cukup, dan efisien (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bawa hasil penduga Seragam$[0,\theta]$ ($X_{(n)}$ dan $2\bar{X}$) untuk dibandingkan bias dan MSE-nya.</li>
    <li>Bawa hasil $\hat{\sigma}^2_{\text{MLE}} = \frac{n-1}{n}S^2$ untuk memahami pembagi $n-1$ sebagai koreksi ketakbiasan.</li>
    <li>Bawa informasi Fisher $I(\theta)$ dari Bab 15C untuk mempelajari batas bawah varians Cramér-Rao dan efisiensi asimtotik MLE.</li>
    <li>Bawa faktorisasi kernel likelihood dari Bab 7 sampai 11 untuk mengenali teorema faktorisasi statistik cukup.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Bab 11A kita memperoleh $\hat{\theta}_{\text{MLE}} = X_{(n)}$ dan di Bab 3 memperoleh $\hat{\theta}_{\text{MoM}} = 2\bar{X}$. Buku 11 akan mengevaluasi sifat statistik keduanya secara eksak.</li>
    <li>Latihan 1: sebutkan dua konsep dari Buku 10 yang langsung menjadi bahan baku utama Buku 11 (jawaban: fungsi skor/informasi Fisher dan kandidat penduga seperti $X_{(n)}$ serta $\hat{\sigma}^2_{\text{MLE}}$).</li>
    <li>Latihan 2: apakah pembahasan bukti ketakbiasan $S^2$ termasuk dalam Buku 10 atau Buku 11 (jawaban: Buku 11).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa peta jalan prasyarat; tidak menguraikan pembuktian teorema Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kesinambungan kurikulum kelompok 03. Pendugaan Parameter dari Buku 10 menuju Buku 11 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melewatkan latihan penurunan MLE di Buku 10 sehingga kesulitan saat menganalisis sifatnya di Buku 11.</li>
    <li>Mengira sifat invariansi MLE di Bab 12 otomatis berarti sifat tak bias.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Peta jalan menuju Buku 12–13: selang kepercayaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penduga titik dan log-likelihood dari Buku 10 berkembang menjadi selang kepercayaan bagi rerata, proporsi, dan varians di Buku 12 sampai 13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menempatkan penduga titik $\hat{\theta}$ sebagai pusat atau jangkar awal selang kepercayaan</li>
    <li>Menghubungkan ukuran ketidakpastian dari informasi teramati $J(\hat{\theta})$ ke galat baku asimtotik</li>
    <li>Menegaskan bahwa interpretasi frekuensi selang 95% adalah cakupan prosedur jangka panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah kualitas penduga dievaluasi di Buku 11, Buku 12 dan 13 mengubah angka tunggal $\hat{\theta}$ menjadi rentang ketidakpastian yang mengukur seberapa presisi pendugaan kita pada tingkat kepercayaan tertentu (Hogg et al., 2022) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan $\hat{\mu}=\bar{x}$, $\hat{p}=S/n$, dan $\hat{\sigma}^2$ sebagai titik awal konstruksi selang.</li>
    <li>Pahami bahwa galat baku besarannya ditentukan oleh ukuran sampel $n$ dan variabilitas data (atau invers akar informasi Fisher $1/\sqrt{I(\hat{\theta})}$).</li>
    <li>Ingat kembali definisi cakupan: tingkat kepercayaan $95\%$ mengacu pada kinerja prosedur dalam pengulangan sampel jangka panjang.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: penduga titik $\hat{p} = 0{,}60$ dari Buku 10 akan dilengkapi margin galat di Buku 12 sehingga menjadi selang kepercayaan proporsi.</li>
    <li>Latihan 1: sebutkan tiga parameter utama pada Batas Cakupan Buku 10 yang selang kepercayaannya dibangun di Buku 12 sampai 13 (jawaban: rerata, proporsi, dan varians).</li>
    <li>Latihan 2: apakah pembentukan selang kepercayaan $z$ dan $t$ termasuk dalam cakupan Buku 10 (jawaban: tidak, termasuk dalam Buku 12 sampai 13).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan rumus selang kepercayaan $z$, $t$, atau $\chi^2$ yang merupakan milik Buku 12 sampai 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kesinambungan blok 03. Pendugaan Parameter bersama subbab C (Wasserman, 2004) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis selang kepercayaan secara tergesa-gesa sebelum memahami asal penduga titiknya.</li>
    <li>Salah menafsirkan selang kepercayaan sebagai peluang parameter acak berada di dalam satu selang tetap.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Daftar periksa penguasaan akhir Buku 10 dan latihan proyek mini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 10 dengan daftar periksa kompetensi inti serta satu skenario latihan terpadu dari perumusan data hingga verifikasi akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa penguasaan penurunan MoM satu dan dua parameter (Bab 2 sampai 4)</li>
    <li>Memeriksa penguasaan MLE tertutup, batas dukungan, invariansi, tersensor, dan numerik (Bab 5 sampai 15)</li>
    <li>Menjalankan verifikasi mandiri penuh atas hasil pendugaan titik (Bab 16 sampai 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan Buku 10 tercapai ketika pembaca mampu menurunkan sendiri penduga MoM dan MLE dari fungsi kerapatan atau massa peluang yang belum pernah dihafal sebelumnya, sekaligus memverifikasi keabsahannya secara kritis (Casella &amp; Berger, 2024) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Diberikan sebuah dataset baru, identifikasi apakah datanya diskret/kontinu, lengkap/tersensor/terpotong, serta dukungan tetap/bergantung parameter.</li>
    <li>Hitung penduga metode momen (bila momennya ada).</li>
    <li>Turunkan dan hitung penduga maksimum likelihood secara analitik atau numerik (dengan inisialisasi MoM).</li>
    <li>Gunakan invariansi MLE untuk menduga satu fungsi turunan parameter (seperti simpangan baku, odds, atau peluang ekor).</li>
    <li>Terapkan daftar periksa audit Bab 17F dan dokumentasikan hasilnya secara jernih.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: proyek mini 5 amatan positif $\{2, 4, 5, 7, 12\}$ dimodelkan sebagai Eksponensial($\lambda$). MoM dan MLE sama-sama memberi $\bar{x} = 6$, $\hat{\lambda} = 1/6 \approx 0{,}1667$, serta lewat invariansi peluang bertahan melebihi $6$ satuan adalah $e^{-1} \approx 0{,}3679$.</li>
    <li>Latihan 1: dari dataset proyek mini $\{2, 4, 5, 7, 12\}$, hitung MLE parameter jika data justru dimodelkan sebagai Seragam$[0,\theta]$ (jawaban: $\hat{\theta}_{\text{MLE}} = 12$, sedangkan $\hat{\theta}_{\text{MoM}} = 2(6) = 12$).</li>
    <li>Latihan 2: pada dataset $\{2, 4, 5, 7, 12\}$, hitung MLE lokasi dan skala jika dimodelkan sebagai Laplace (jawaban: $\hat{\theta} = 5$ median, simpangan mutlak $3,1,0,2,7$, maka $\hat{b} = 13/5 = 2{,}6$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Seluruh latihan akhir tetap berada dalam ranah pendugaan titik MoM dan MLE sesuai Batas Cakupan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 10 Statistika secara utuh dan siap diteruskan ke produksi naskah maupun ke Buku 11 (Wackerly et al., 2008) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Berfokus pada hafalan rumus tanpa melatih penurunan dari fungsi likelihood baru.</li>
    <li>Melewatkan langkah verifikasi batas domain dan substitusi balik pada akhir latihan terpadu.</li>
  </ul>
  </details>

</details>

<h2>Daftar Pustaka &amp; Sumber Rujukan Otoritatif</h2>
<p><strong>Tanggal Verifikasi:</strong> 2026-12-21</p>
<ul>
  <li>[S1] Casella, G., &amp; Berger, R. L. (2024; cetak ulang edisi ke-2, 2002). <em>Statistical Inference</em> (2nd ed.). Chapman &amp; Hall / CRC Press. ISBN-13: 978-1-032-59303-6 (eBook: 978-1-003-45628-5). URL: https://www.routledge.com/Statistical-Inference/Casella-Berger/p/book/9781032593036</li>
  <li>[S2] Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). <em>Mathematical Statistics with Applications</em> (7th ed.). Cengage Learning. ISBN-13: 978-0-495-11081-1. URL: https://www.cengage.com/c/mathematical-statistics-with-applications-7e-wackerly-mendenhall-scheaffer/9780495110811</li>
  <li>[S3] Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2022; 8th ed.). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson. ISBN-13: 978-0-13-753068-7. URL: https://www.pearson.com/en-us/subject-catalog/p/introduction-to-mathematical-statistics/P200000006211/9780137530687</li>
  <li>[S4] Wasserman, L. (2004). <em>All of Statistics: A Concise Course in Statistical Inference</em>. Springer Texts in Statistics. ISBN-13: 978-1-4419-2322-6. URL: https://www.stat.cmu.edu/~larry/all-of-statistics/=Rprograms/</li>
</ul>
