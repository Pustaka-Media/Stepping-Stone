<h1>Sebaran Uji: t, Khi-Kuadrat, dan F</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> sebaran <em>t</em> Student, khi-kuadrat (&chi;&sup2;), dan <em>F</em> &mdash; asal-usul dari penarikan sampel acak normal, sifat-sifat analitis dan momen, derajat kebebasan, hubungan aljabar antar-ketiganya, pembacaan tabel kuantil, hampiran numerik, serta audit ketepatan nilai kritis. Derivasi penuh teori peluang lanjut dan teorema Cochran menjadi milik cabang Probabilitas; pemakaian <em>t</em> dan <em>F</em> untuk uji hipotesis rata-rata menjadi milik Buku 16; pemakaian &chi;&sup2; untuk tabel kontingensi menjadi milik Buku 28; pemakaian <em>F</em> untuk ANOVA menjadi milik Buku 25.</p>

<details>
<summary><h2>Bab 1: Landasan Statistik Sampel dan Kebutuhan Sebaran Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan mengapa distribusi baku normal saja gagal ketika varians populasi tidak diketahui, sekaligus memetakan tiga sebaran turunan sampel normal beserta asumsi i.i.d. yang mendasarinya [S1][S2].</p>
  <details>
  <summary><h3>A. Transisi dari peubah normal ke statistik sampel acak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran sampel acak bebas-identik dalam membentuk fungsi peubah acak teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter populasi tetap dari statistik sampel yang memiliki distribusi peluang sendiri [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian sampel acak $X_1,\dots,X_n$ bebas dan berdistribusi identik (i.i.d.)</li>
    <li>Peran estimator titik $\bar{X}$ dan $S^2$ sebagai fungsi terukur dari vektor sampel</li>
    <li>Pergeseran distribusi ketika penyebut simpangan baku diganti dari $\sigma$ menjadi $S$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sampel acak berukuran $n$ adalah vektor $(X_1,\dots,X_n)$ saling bebas dengan PDF identik $f_X(x;\theta)$. Parameter $\theta=(\mu,\sigma^2)$ bernilai tetap dan tak diketahui; statistik $T=g(X_1,\dots,X_n)$ adalah peubah acak baru yang sebarannya bergantung pada $n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standardisasi ideal memakai $Z=(\bar{X}-\mu)/(\sigma/\sqrt{n})\sim N(0,1)$. Penggantian $\sigma$ dengan $S=\sqrt{\frac{1}{n-1}\sum_{i=1}^n (X_i-\bar{X})^2}$ mengubah rasio menjadi besaran pivotal $T=(\bar{X}-\mu)/(S/\sqrt{n})$ yang sebarannya tidak lagi Gaussian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 pengukuran kadar natrium (mg/L) bernilai 140, 142, 139, 141, 143 memberikan $\bar{x}=141$ dan $s=\sqrt{10/4}=1{,}5811$. Latihan: buktikan bahwa $Z$ memerlukan $\sigma$ sementara $T$ sepenuhnya bebas dari $\sigma$ untuk populasi normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kerangka statistik sampel sebagai prasyarat tiga sebaran uji; tidak mencakup sifat kecukupan atau batas Cramér-Rao milik buku pendugaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan langsung bagi subbab 1B tentang tak-biasnya $S^2$ serta Bab 2 mengenai pembentukan sebaran $t$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira simpangan baku sampel $s$ dapat langsung disubstitusikan ke tabel $Z$ pada ukuran sampel kecil $n\lt 30$.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakbiasan varians sampel dan pembagi n-1</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alasan matematis pembagi $n-1$ pada $S^2$ serta kaitannya dengan kehilangan satu kendala linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $E[S^2]=\sigma^2$ dari identitas jumlah kuadrat tanpa mengasumsikan normalitas populasi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi $\sum (X_i-\mu)^2 = \sum (X_i-\bar{X})^2 + n(\bar{X}-\mu)^2$</li>
    <li>Ekspektasi $E[\bar{X}-\mu]^2 = \sigma^2/n$ dan implikasinya terhadap $E[S^2]$</li>
    <li>Makna kendala $\sum (X_i-\bar{X}) = 0$ pada ruang sampel berdimensi $n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Varians sampel tak bias didefinisikan sebagai $S^2=\frac{1}{n-1}\sum_{i=1}^n(X_i-\bar{X})^2$, sedangkan versi MLE memakai pembagi $n$ dan dinotasikan $\hat{\sigma}^2=\frac{n-1}{n}S^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil ekspektasi identitas dekomposisi: $n\sigma^2 = E[\sum (X_i-\bar{X})^2] + n(\sigma^2/n) = E[(n-1)S^2] + \sigma^2$. Selesaikan aljabar sehingga diperoleh $E[S^2]=(n-1)\sigma^2/(n-1)=\sigma^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data 4 batang baut dengan panjang 50,0; 50,2; 49,8; 50,0 mm menghasilkan $\sum(x_i-\bar{x})^2=0{,}08$, sehingga $s^2=0{,}0267\text{ mm}^2$ dan $\hat{\sigma}^2=0{,}02\text{ mm}^2$. Latihan: hitung rasio bias $E[\hat{\sigma}^2]/\sigma^2$ untuk $n=5, 10, 50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ketidakbiasan simpangan baku sampel $E[S]\neq\sigma$ secara umum karena ketaksamaan Jensen.</p>
  <h4>Keterkaitan</h4>
  <p>Memerlukan aljabar ekspektasi dari subbab 1A dan menjadi jembatan menuju definisi derajat kebebasan pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena $S^2$ tak bias untuk $\sigma^2$, maka $\sqrt{S^2}$ otomatis tak bias untuk $\sigma$.</p>
  </details>
  <details>
  <summary><h3>C. Peran asumsi populasi normal dalam sebaran eksak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ketepatan eksak distribusi $t$, $\chi^2$, dan $F$ bertumpu pada asumsi normalitas data asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi konsekuensi simetri bola densitas normal multivariat terhadap statistik kuadrat dan rasio [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Densitas gabungan normal bebas $f(\mathbf{x})\propto \exp\{-\frac{1}{2\sigma^2}\sum(x_i-\mu)^2\}$</li>
    <li>Invariansi rotasi ortogonal pada $\mathbb{R}^n$</li>
    <li>Perbedaan antara sebaran eksak pada populasi normal dan hampiran asimtotik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $X_1,\dots,X_n\stackrel{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$ menyatakan vektor $\mathbf{X}$ memiliki kontur densitas konstan berbentuk hiperbola/bola di sekitar $\mu\mathbf{1}_n$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan matriks ortogonal $\mathbf{Q}$ ($\\text{baris pertama } n^{-1/2}\mathbf{1}_n^\top$), transformasi $\mathbf{Y}=\mathbf{Q}(\mathbf{X}-\mu\mathbf{1}_n)/\sigma$ mempertahankan normalitas dan kebebasan sehingga $Y_1=\sqrt{n}(\bar{X}-\mu)/\sigma$ bebas dari $\sum_{j=2}^n Y_j^2=(n-1)S^2/\sigma^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konstruksi matriks Helmert $3\times 3$ memisahkan $\bar{x}$ dari $(x_1-x_2)/\sqrt{2}$ dan $(x_1+x_2-2x_3)/\sqrt{6}$. Latihan: verifikasi sifat ortonormalitas $\mathbf{Q}\mathbf{Q}^\top=\mathbf{I}_3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi umum bentuk kuadrat multivariat dan teorema Cochran penuh diserahkan ke cabang Probabilitas lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab 1B dan menjelaskan fondasi kebebasan $\bar{X}$ dan $S^2$ yang dipakai pada Bab 2 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kebebasan $\bar{X}$ dan $S^2$ tetap berlaku untuk populasi tak-normal seperti eksponensial atau seragam.</p>
  </details>
  <details>
  <summary><h3>D. Peta tiga sebaran uji utama beserta besaran pivotalnya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan taksonomi ringkas sebaran $\chi^2$, $t$, dan $F$ sebagai keluarga saling terhubung dari sampel normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bentuk aljabar statistik sampel ke nama sebaran dan jumlah derajat kebebasan yang sesuai [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran $\chi^2_\nu$ sebagai sebaran jumlah kuadrat peubah normal baku</li>
    <li>Peran $t_\nu$ sebagai rasio normal baku terhadap akar $\chi^2_\nu/\nu$</li>
    <li>Peran $F_{\nu_1,\nu_2}$ sebagai rasio dua $\chi^2$ bebas yang diskalakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga parameter derajat kebebasan berturut-turut adalah $\nu\in\mathbb{N}$ untuk $\chi^2_\nu$ dan $t_\nu$, serta pasangan $(\nu_1,\nu_2)$ untuk $F_{\nu_1,\nu_2}$. Notasi $\perp$ menandai kebebasan stokastik pembilang dan penyebut [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan pencocokan struktural: (1) $\sum_{i=1}^\nu Z_i^2 \sim \chi^2_\nu$; (2) $Z/\sqrt{V/\nu}\sim t_\nu$ dengan $Z\perp V\sim\chi^2_\nu$; (3) $(U/\nu_1)/(V/\nu_2)\sim F_{\nu_1,\nu_2}$ dengan $U\perp V$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: statistik $(n-1)S^2/\sigma^2$ mengikuti $\chi^2_{n-1}$, sedangkan $S_1^2/S_2^2$ (bila $\sigma_1=\sigma_2$) mengikuti $F_{n_1-1,n_2-1}$. Latihan: klasifikasikan lima ekspresi aljabar peubah normal baku ke salah satu dari tiga keluarga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan bentuk kanonik; tidak mencakup aplikasi pengujian hipotesis rata-rata (Buku 16) maupun ANOVA (Buku 25).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum arsitektur keseluruhan buku dari Bab 2 (asal $t$), Bab 5 (asal $\chi^2$), hingga Bab 7 (asal $F$).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan derajat kebebasan $n$ dengan $n-1$ pada pembilang atau penyebut rasio varians sampel.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi gamma dan beta sebagai blok pembangun PDF</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua fungsi khusus yang selalu muncul dalam tetapan normalisasi densitas $t$, $\chi^2$, dan $F$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi nilai eksak $\Gamma(k)$ dan $\Gamma(k+\frac{1}{2})$ serta mengaitkannya dengan fungsi Beta $B(a,b)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi integral $\Gamma(\alpha)=\int_0^\infty x^{\alpha-1}e^{-x}\,dx$ untuk $\alpha>0$</li>
    <li>Sifat rekurensi $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$ dan nilai khusus $\Gamma(1/2)=\sqrt{\pi}$</li>
    <li>Identitas $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Gamma $\Gamma(\alpha)$ memperluas faktorial ke bilangan riil positif; fungsi Beta $B(a,b)=\int_0^1 u^{a-1}(1-u)^{b-1}\,du$ berlaku untuk $a,b>0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk evaluasi setengah-bulat: gunakan $\Gamma(n+\frac{1}{2})=\frac{(2n)!}{4^n n!}\sqrt{\pi}$. Untuk normalisasi PDF $F$ dan $t$, substitusi $u=x/(1+x)$ mengubah integral pada $(0,\infty)$ menjadi $B(a,b)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\Gamma(5/2)=\frac{3}{2}\cdot\frac{1}{2}\sqrt{\pi}=\frac{3}{4}\sqrt{\pi}$, dan $B(2,3)=1!\,2!/4!=1/12$. Latihan: hitung tetapan normalisasi $\Gamma(3)/(\Gamma(5/2)\Gamma(1/2))$ dalam bentuk $\pi$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan analitik fungsi Gamma ke bilangan kompleks atau deret Stirling tingkat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan secara langsung untuk menuliskan tetapan normalisasi PDF pada Bab 3 ($t$), Bab 6 ($\chi^2$), dan Bab 8 ($F$).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\Gamma(n)=n!$ alih-alih $(n-1)!$ ketika mengevaluasi tetapan PDF pada derajat kebebasan bilangan bulat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Asal-Usul dan Konstruksi Sebaran t Student</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri lahirnya statistik $t$ oleh William Sealy Gosset pada tahun 1908 beserta derivasi ketat rasio normal baku terhadap akar chi-kuadrat bebas [S1][S3].</p>
  <details>
  <summary><h3>A. Konteks eksperimen kecil Gosset tahun 1908</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji masalah historis pengendalian mutu malt di tempat kerja Gosset yang memicu penemuan sebaran $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan keterbatasan sampel kecil ($n=4$ hingga $6$) dengan ketidakakuratan estimasi galat baku klasik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Problem penaksiran rata-rata populasi dari sedikit ulangan laboratorium</li>
    <li>Koreksi bias pada simpangan baku yang dihitung dari sampel kecil</li>
    <li>Alasan penggunaan nama samaran Student dalam Biometrika volume 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada artikel 1908, Gosset mendefinisikan rasio $z=(\bar{x}-\mu)/s_{\text{pop}}$ dengan $s_{\text{pop}}$ menggunakan pembagi $n$; versi modern memakai $t=(\bar{x}-\mu)/(S/\sqrt{n})=\sqrt{n-1}\,z$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan hubungan konversi historis: karena $S^2=\frac{n}{n-1}s_{\text{pop}}^2$, maka $t=\frac{\bar{X}-\mu}{S/\sqrt{n}}=\sqrt{n-1}\,\frac{\bar{X}-\mu}{s_{\text{pop}}}$. Puncak kurva menjadi lebih lebar dan berekor tebal dibanding kurva normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $n=4$ dan nilai $z=1{,}20$ dari tabel Gosset 1908, padanan modernnya adalah $t=\sqrt{3}\times 1{,}20=2{,}0785$. Latihan: jelaskan mengapa nilai $t$ kritis selalu lebih besar daripada $Z$ kritis untuk $\alpha=0{,}05$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji motivasi historis dan transformasi notasi 1908 ke modern; bukan biografi panjang Gosset atau sejarah Guinness.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kebutuhan praktis Bab 1 dengan konstruksi matematis formal pada subbab 2B dan 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai tabel $z$ Gosset 1908 langsung sebagai nilai kritis $t$ modern tanpa faktor pengali $\sqrt{n-1}$.</p>
  </details>
  <details>
  <summary><h3>B. Teorema kebebasan rata-rata dan varians sampel normal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara singkat mengapa $\bar{X}$ dan $S^2$ saling bebas pada sampel normal menggunakan transformasi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan $\text{Cov}(\bar{X}, X_i-\bar{X})=0$ dan mengaitkannya dengan kebebasan stokastik pada vektor Gaussian [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan kovarians antara $\bar{X}$ dan setiap simpangan $X_i-\bar{X}$</li>
    <li>Sifat khusus vektor normal multivariat: kovarians nol menjamin kebebasan</li>
    <li>Konsekuensi bagi fungsi terukur $S^2=g(X_1-\bar{X},\dots,X_n-\bar{X})$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X_i\stackrel{\text{i.i.d.}}{\sim}N(\mu,\sigma^2)$, vektor $(\bar{X}, X_1-\bar{X},\dots,X_n-\bar{X})$ merupakan transformasi linier dari $\mathbf{X}$ sehingga tetap berdistribusi normal multivariat [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{Cov}(\bar{X}, X_i-\bar{X}) = \text{Cov}(\bar{X}, X_i) - \text{Var}(\bar{X}) = \frac{1}{n}\sigma^2 - \frac{1}{n}\sigma^2 = 0$. Karena gabungan mereka normal multivariat, $\bar{X}$ bebas dari seluruh vektor simpangan dan karenanya bebas dari $S^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=3$, pasangan $(\bar{X}, X_1-\bar{X})$ memiliki matriks kovarians diagonal dengan entri $\sigma^2/3$ dan $2\sigma^2/3$. Latihan: buktikan bahwa $E[\bar{X}(X_1-\bar{X})]=0$ menggunakan identitas normal baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian menggunakan fungsi pembangkit momen bersama (MGF) secara penuh dibahas pada cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak bagi konstruksi rasio $T$ pada subbab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap korelasi nol antara $\bar{X}$ dan $S^2$ selalu membuktikan kebebasan di luar populasi normal (misalnya populasi berdistribusi Poisson).</p>
  </details>
  <details>
  <summary><h3>C. Definisi kanonik peubah acak t dengan derajat kebebasan nu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sebaran $t_\nu$ sebagai rasio normal baku terhadap akar chi-kuadrat dibagi derajat kebebasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa statistik $(\bar{X}-\mu)/(S/\sqrt{n})$ identik dengan definisi kanonik $t_{n-1}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah acak pembilang $Z\sim N(0,1)$ dan penyebut $V\sim\chi^2_\nu$</li>
    <li>Syarat kebebasan mutlak $Z\perp V$</li>
    <li>Penggabungan $Z=\sqrt{n}(\bar{X}-\mu)/\sigma$ dan $V=(n-1)S^2/\sigma^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak $T=\frac{Z}{\sqrt{V/\nu}}$ disebut berdistribusi $t$ Student dengan derajat kebebasan $\nu>0$ (ditulis $T\sim t_\nu$) jika $Z\sim N(0,1)$, $V\sim\chi^2_\nu$, dan $Z\perp V$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi pembilang dan penyebut statistik sampel dengan $\sigma$: $\frac{\bar{X}-\mu}{S/\sqrt{n}}=\frac{\sqrt{n}(\bar{X}-\mu)/\sigma}{\sqrt{[(n-1)S^2/\sigma^2]/(n-1)}}=\frac{Z}{\sqrt{V/(n-1)}}$. Faktor $\sigma$ saling meniadakan sehingga sebaran bersifat bebas parameter gangguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel normal dengan $n=10$ menghasilkan $V=9S^2/\sigma^2\sim\chi^2_9$, sehingga rasio $T$ berdistribusi $t_9$. Latihan: identifikasi parameter $\nu$ untuk rasio $(Z_1+Z_2)/\sqrt{Z_3^2+Z_4^2+Z_5^2}$ (dikoreksi konstanta skalanya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus $t$ tak-sentral (noncentral $t$) dengan $Z\sim N(\delta,1)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil kebebasan subbab 2B dan mempersiapkan derivasi PDF pada subbab 2D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $V$ dengan $\nu$ di dalam tanda akar ketika membentuk $T$, sehingga sebaran meleset dengan faktor $\sqrt{\nu}$.</p>
  </details>
  <details>
  <summary><h3>D. Derivasi PDF sebaran t melalui transformasi Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi padat peluang eksplisit $t_\nu$ dari densitas gabungan $(Z,V)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan substitusi dua peubah dan mengintegralkan peubah bantu $w$ untuk memperoleh PDF $t_\nu$ [S2][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Densitas gabungan $f_{Z,V}(z,v)$ berdasarkan kebebasan stokastik</li>
    <li>Transformasi $T=Z/\sqrt{V/\nu}$ dan $W=V$ beserta determinan Jacobian</li>
    <li>Reduksi integral marginal terhadap $w\in(0,\infty)$ menjadi fungsi Gamma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi padat peluang $t_\nu$ untuk $t\in\mathbb{R}$ adalah $f_T(t)=\frac{\Gamma((\nu+1)/2)}{\sqrt{\nu\pi}\,\Gamma(\nu/2)}\left(1+\frac{t^2}{\nu}\right)^{-(\nu+1)/2}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan invers $z=t\sqrt{w/\nu}$ dan $v=w$ dengan Jacobian $|J|=\sqrt{w/\nu}$. Substitusikan ke $f_{Z,V}(z,v)$ lalu integralkan terhadap $w$: kenali kernel Gamma dengan parameter bentuk $(\nu+1)/2$ dan laju $\frac{1}{2}(1+t^2/\nu)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=1$, diperoleh $f_T(t)=\frac{\Gamma(1)}{\sqrt{\pi}\Gamma(1/2)}(1+t^2)^{-1}=\frac{1}{\pi(1+t^2)}$ (sebaran Cauchy). Latihan: verifikasi bahwa substitusi $\nu=2$ menghasilkan $f_T(t)=(2+t^2)^{-3/2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan PDF sentral satu dimensi; tidak mencakup sebaran $t$ multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai sifat fungsi Gamma dari subbab 1E dan menghasilkan rumus inti yang dianalisis pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung determinan Jacobian menjadi $w/\nu$ alih-alih $\sqrt{w/\nu}$, sehingga pangkat pada $(1+t^2/\nu)$ tidak sesuai.</p>
  </details>
  <details>
  <summary><h3>E. Konstruksi t sebagai campuran skala normal dengan varians terbalik-gamma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interpretasi alternatif $t_\nu$ sebagai rata-rata kontinum kurva normal dengan varians acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa $T\mid (V=v)\sim N(0, \nu/v)$ menghasilkan ekor yang lebih tebal secara intuitif [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi bersyarat $T\mid V=v$ ketika penyebut dikondisikan tetap</li>
    <li>Pengaruh realisasi kecil dari $V$ terhadap lonjakan simpangan baku bersyarat</li>
    <li>Perspektif pencampuran skala (scale mixture of normals)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi bersyarat $T\mid V=v \sim N(0, \nu/v)$ berarti rata-rata tetap nol sementara varians acaknya $W=\nu/V$ mengikuti sebaran terbalik-chi-kuadrat berskala [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum peluang total: $f_T(t)=\int_0^\infty f_{T\mid V}(t\mid v)\,f_V(v)\,dv$. Nilai $v$ mendekati nol membobot kurva normal bervarians sangat besar sehingga menebalkan ekor PDF marginal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=4$, ketika $v=1$, simpangan baku bersyarat $T$ adalah $\sqrt{4/1}=2$, jauh di atas 1. Latihan: bandingkan densitas bersyarat $T\mid V=2$ dan $T\mid V=8$ di titik $t=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inferensi Bayesian atau prior konjugat normal-gamma secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi mekanis mengapa ekor $t_\nu$ meluruh secara polinomial sebagaimana diukur pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pelebaran kurva $t$ terjadi karena rata-rata sampel berubah, padahal penyebab utamanya adalah ketidakpastian varians acak di penyebut.</p>
  </details>
  <details>
  <summary><h3>F. Bentuk kasus khusus: Cauchy dan derajat kebebasan kecil</h3></summary>
  <p><strong>Catatan:</strong> Membedah perilaku ekstrem $t_1$ dan $t_2$ untuk menunjukkan dampak ketiadaan momen tingkat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara analitis mengapa $E[|T|]$ divergen pada $\nu=1$ dan $\text{Var}(T)$ divergen pada $\nu=2$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis integral $\int_{-\infty}^\infty |t|f_T(t)\,dt$ untuk $\nu=1$</li>
    <li>Analisis integral $\int_{-\infty}^\infty t^2 f_T(t)\,dt$ untuk $\nu=2$</li>
    <li>Perilaku ekor aljabar $f_T(t)\sim c\,|t|^{-(\nu+1)}$ saat $|t|\to\infty$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran $t_1$ identik dengan Cauchy baku $\text{Cauchy}(0,1)$. Fungsi distribusi kumulatifnya tertutup: $F_{t_1}(t)=\frac{1}{2}+\frac{1}{\pi}\arctan(t)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ekor kanan besar, $(1+t^2/\nu)^{-(\nu+1)/2}\approx \nu^{(\nu+1)/2}t^{-(\nu+1)}$. Menurut uji-$p$ integral tak wajar, $E[|T|^k]\lt\infty$ jika dan hanya jika $k\lt\nu$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai $P(T>12{,}706)$ untuk $t_1$ adalah $0{,}025$ karena $\frac{1}{2}-\frac{1}{\pi}\arctan(12{,}706)\approx 0{,}025$. Latihan: hitung $P(|T|\le 1)$ secara eksak untuk $\nu=1$ dan $\nu=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji stabilitas umum atau sebaran Lévy di luar kasus $t_1$ dan $t_2$.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup konstruksi Bab 2 dan mempersiapkan klasifikasi momen umum pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata teoretis $t_1$ bernilai nol hanya karena grafik densitasnya tampak simetris di sekitar sumbu tegak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sifat-Sifat Analitis dan Momen Sebaran t</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis simetri, bentuk puncak, ekor tebal, eksistensi momen, serta konvergensi $t_\nu$ menuju normal baku ketika $\nu$ membesar [S1][S2].</p>
  <details>
  <summary><h3>A. Simetri, median, modus, dan unimodalitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kerapatan $t_\nu$ simetris terhadap nol, berbentuk lonceng tunggal, dan memiliki modus tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi $f_T(-t)=f_T(t)$ dan membuktikan turunan pertama bernilai nol hanya di $t=0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti aljabar fungsi genap dari bentuk $(1+t^2/\nu)^{-(\nu+1)/2}$</li>
    <li>Letak median dan modus di $t=0$ untuk semua $\nu>0$</li>
    <li>Tanda turunan kedua di $t=0$ dan titik belok kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi densitas $f_T(t)$ memenuhi $f_T(-t)=f_T(t)$ sehingga $F_T(-t)=1-F_T(t)$. Titik belok terletak pada $t=\pm\sqrt{\nu/(\nu+2)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan $\ln f_T(t) = c - \frac{\nu+1}{2}\ln(1+t^2/\nu)$ menghasilkan $\frac{d}{dt}\ln f_T(t) = -\frac{(\nu+1)t}{\nu+t^2}$. Nilai nol tunggal terjadi di $t=0$; tanda positif untuk $t\lt 0$ dan negatif untuk $t>0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=4$, titik belok kurva $t_4$ berada di $t=\pm\sqrt{4/6}=\pm 0{,}8165$, lebih dekat ke nol dibanding titik belok $N(0,1)$ di $\pm 1$. Latihan: hitung rasio tinggi puncak $f_{t_4}(0)/f_Z(0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sebaran $t$ miring (skew-$t$).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil PDF subbab 2D dan menjadi dasar pembacaan simetri tabel $t$ pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan titik belok kurva $t_\nu$ dengan nilai simpangan bakunya $\sqrt{\nu/(\nu-2)}$.</p>
  </details>
  <details>
  <summary><h3>B. Eksistensi dan rumus tertutup momen ke-k</h3></summary>
  <p><strong>Catatan:</strong> Menentukan syarat mutlak keberadaan momen $t_\nu$ serta rumus eksak varians dan kurtosis berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[T^2]=\nu/(\nu-2)$ untuk $\nu>2$ dan membuktikan semua momen ganjil yang ada bernilai nol [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keberadaan $E[|T|^k]\lt\infty \iff k\lt\nu$</li>
    <li>Turunan eksak $E[T^2]=E[Z^2]\,E[\nu/V]$ melalui kebebasan</li>
    <li>Rumus kurtosis berlebih $\kappa_{\text{ex}}=6/(\nu-4)$ untuk $\nu>4$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $T\sim t_\nu$: $E[T]=0$ ($\nu>1$), $\text{Var}(T)=\frac{\nu}{\nu-2}$ ($\nu>2$), $\text{Skew}(T)=0$ ($\nu>3$), dan kurtosis total $3+\frac{6}{\nu-4}$ ($\nu>4$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kebebasan $Z\perp V$: $E[T^2]=E[Z^2]\cdot\nu E[V^{-1}]$. Karena $V\sim\chi^2_\nu$, integral ekspektasi terbalik menghasilkan $E[V^{-1}]=\frac{1}{\nu-2}$ untuk $\nu>2$, sehingga $\text{Var}(T)=\nu/(\nu-2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=6$, $\text{Var}(T)=6/4=1{,}5$ dan kurtosis berlebih $=6/2=3{,}0$. Latihan: tentukan nilai minimum $\nu$ bilangan bulat agar kurtosis berlebih kurang dari $0{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Momen fraksional umum dan fungsi karakteristik Bessel termodifikasi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperumum kasus khusus subbab 2F dan membandingkan kelajuan ekor terhadap distribusi normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $\nu/(\nu-2)$ untuk $\nu=2$ atau $\nu=1$ sehingga menghasilkan pembagian nol atau varians negatif.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan tinggi puncak dan ketebalan ekor terhadap N(0,1)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi secara eksak bagaimana kurva $t_\nu$ berada di bawah $N(0,1)$ di sekitar pusat dan di atasnya pada ekor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan nilai $f_{t_\nu}(t)$ dan $\phi(t)$ di beberapa titik kritis dan menjelaskan implikasi kuantilnya [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan tinggi puncak $f_{t_\nu}(0)\lt\phi(0)$ untuk semua $\nu$ berhingga</li>
    <li>Titik potong dua kurva yang bergeser mendekati nilai $\pm 2$ saat $\nu$ membesar</li>
    <li>Rasio peluang ekor $P(T>c)/P(Z>c)$ untuk $c=2,3,4$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekor sebaran $t_\nu$ bersifat leptokurtik ($\text{kurtosis}>3$). Nilai peluang $P(|T|>c)$ selalu melampaui $P(|Z|>c)$ untuk ambang $c$ yang cukup besar [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio densitas $R(t)=f_{t_\nu}(t)/\phi(t)$ pada $t=0$ dan $t=3$. Karena $f_{t_\nu}(t)$ meluruh seperti $t^{-(\nu+1)}$ sedangkan $\phi(t)$ meluruh seperti $e^{-t^2/2}$, maka $\lim_{t\to\infty} R(t)=\infty$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=5$, $P(T>3)=0{,}01505$ dibandingkan $P(Z>3)=0{,}00135$ (lebih dari sebelas kali lipat). Latihan: hitung rasio tinggi puncak $f_{t_{10}}(0)/\phi(0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian normalitas berbasis rasio kurtosis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar praktis ketika menaksir nilai kritis dan memilih hampiran normal pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Beranggapan ekor $t_\nu$ dan $N(0,1)$ sudah sama persis begitu $\nu=10$ untuk tingkat signifikansi ekstrem $\alpha=0{,}001$.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi distribusi kumulatif (CDF) dan hubungan ke Beta tak lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan CDF $t_\nu$ dalam fungsi Beta tak lengkap teregularisasi yang dipakai perangkat lunak statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan peluang dua sisi $P(|T|\le t)$ ke bentuk integral Beta $I_x(\nu/2, 1/2)$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi trigonometri dan aljabar $x=\nu/(\nu+t^2)$</li>
    <li>Ekspresi CDF dua sisi menggunakan $I_x(a,b)$</li>
    <li>Kemudahan komputasi CDF tertutup untuk $\nu=1,2,3,4$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Beta tak lengkap teregularisasi didefinisikan sebagai $I_x(a,b)=\frac{1}{B(a,b)}\int_0^x u^{a-1}(1-u)^{b-1}\,du$ untuk $0\le x\le 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $t\ge 0$, $P(|T|\le t) = 1 - I_{\nu/(\nu+t^2)}(\nu/2, 1/2)$. Dengan simetri, $F_{t_\nu}(t)=1-\frac{1}{2}I_{\nu/(\nu+t^2)}(\nu/2, 1/2)$ untuk $t\ge 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu=2$ dan $t=2$, $x=2/(2+4)=1/3$, dan rumus tertutup $F_{t_2}(t)=\frac{1}{2}+\frac{t}{2\sqrt{2+t^2}}$ memberi $0{,}5+2/(2\sqrt{6})=0{,}90825$. Latihan: verifikasi identitas tersebut menggunakan substitusi $I_{1/3}(1,1/2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma ekspansi pecahan berlanjut untuk $I_x(a,b)$ diimplementasikan di bab numerik dan bukan dibuktikan secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat analitis Bab 3 dengan tabel kuantil Bab 10 dan perhitungan nilai kritis Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus CDF satu sisi seolah-olah dua sisi sehingga mengabaikan faktor $\frac{1}{2}$ di depan fungsi Beta tak lengkap.</p>
  </details>
  <details>
  <summary><h3>E. Konvergensi menuju sebaran normal baku saat nu tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa barisan peubah $t_\nu$ konvergen dalam distribusi ke $Z\sim N(0,1)$ saat $\nu\to\infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan limit Stirling untuk tetapan Gamma dan limit $(1+t^2/\nu)^{-\nu/2}\to e^{-t^2/2}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit faktor polinomial $(1+t^2/\nu)^{-(\nu+1)/2}\to e^{-t^2/2}$</li>
    <li>Limit rasio tetapan normalisasi melalui rumus Stirling</li>
    <li>Penerapan teorema Scheffé dari konvergensi PDF ke konvergensi CDF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $t_\nu \xrightarrow{d} N(0,1)$ berarti $\lim_{\nu\to\infty} F_{t_\nu}(t)=\Phi(t)$ untuk semua $t\in\mathbb{R}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah menjadi dua faktor: $(1+t^2/\nu)^{-1/2}\to 1$ dan $(1+t^2/\nu)^{-\nu/2}\to e^{-t^2/2}$. Menggunakan hampiran Stirling $\Gamma(x)\sim\sqrt{2\pi}x^{x-1/2}e^{-x}$, rasio $\frac{\Gamma((\nu+1)/2)}{\sqrt{\nu/2}\Gamma(\nu/2)}\to 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih $t_{0{,}975;\nu}-z_{0{,}975}$ turun dari $0{,}268$ ($\nu=10$) menjadi $0{,}086$ ($\nu=30$) dan $0{,}024$ ($\nu=100$). Latihan: hitung pendekatan galat orde pertama memakai ekspansi $1+\frac{z^3+z}{4\nu}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian menyeluruh teorema Scheffé atau laju Berry-Esseen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan teoretis bagi kajian sensitivitas ukuran sampel di Bab 17 dan hampiran nilai kritis di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan bahwa karena $t_\nu$ konvergen ke normal, populasi asal data juga otomatis menjadi normal pada sampel besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Derajat Kebebasan pada Sebaran t</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan makna geometris dan aljabar derajat kebebasan $\nu$, membedakan kendala estimasi rata-rata tunggal versus kasus dua sampel [S1][S4].</p>
  <details>
  <summary><h3>A. Interpretasi aljabar sebagai dimensi ruang simpangan</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan derajat kebebasan sebagai banyaknya koordinat bebas setelah dikurangi kendala linier sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ruang bagian $\{\mathbf{r}\in\mathbb{R}^n : \sum_{i=1}^n r_i = 0\}$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $n$ pengamatan dengan $1$ parameter lokasi yang diduga</li>
    <li>Persamaan bidang hiper yang ditempati vektor residu $\mathbf{x}-\bar{x}\mathbf{1}$</li>
    <li>Generalisasi ke $p$ kendala linier bebas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika vektor sampel $\mathbf{x}\in\mathbb{R}^n$ diproyeksikan ke komplemen ortogonal dari subruang berdimensi $p$, maka derajat kebebasannya adalah $\nu=n-p$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi semua kendala linier independen pada penyebut statistik. Pada satu sampel normal, kendala tunggal $\mathbf{1}^\top(\mathbf{x}-\bar{x}\mathbf{1})=0$ mereduksi dimensi dari $n$ menjadi $n-1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga titik data dengan rata-rata $\bar{x}=10$ bebas menentukan $x_1$ dan $x_2$, sedangkan $x_3=30-x_1-x_2$ langsung terkunci sehingga $\nu=2$. Latihan: tentukan $\nu$ untuk data pasangan $(X_i,Y_i)$ sebanyak 12 pasang yang diambil selisihnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup derajat kebebasan model regresi berganda matriks desain penuh (milik buku regresi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa penyebut $S^2$ pada subbab 1B memakai $n-1$ sekaligus menyiapkan aturan untuk $\chi^2$ pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung derajat kebebasan data berpasangan $n$ pasang sebagai $2n-2$ alih-alih $n-1$.</p>
  </details>
  <details>
  <summary><h3>B. Derajat kebebasan sampel tunggal dan sampel berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur kendala pada statistik $t$ satu populasi dan $t$ dari selisih pengamatan berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi masalah pengukuran sebelum-sesudah menjadi satu variabel selisih $D_i=X_i-Y_i$ dengan $\nu=n-1$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi peubah selisih $D_i$ dan rata-rata $\bar{D}$</li>
    <li>Mengapa korelasi antar-pasangan tidak melanggar asumsi kebebasan antar-subjek</li>
    <li>Dampak ukuran sampel kecil terhadap pelebaran nilai kritis $t_{n-1}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan bebas $(X_i,Y_i)$, $i=1,\dots,n$, definisikan $D_i=X_i-Y_i$ dengan simpangan baku selisih $S_D=\sqrt{\frac{1}{n-1}\sum_{i=1}^n(D_i-\bar{D})^2}$. Statistik $T=(\bar{D}-\mu_D)/(S_D/\sqrt{n})$ mengikuti $t_{n-1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah pasangan $i$ dan $j$ ($i\neq j$) saling bebas. Bila ya, gunakan $\nu=n-1$ (bukan $2n-2$) karena hanya ada $n$ nilai selisih yang digunakan dalam varians $S_D^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 8 pasien diukur tekanan darahnya sebelum dan sesudah terapi menghasilkan 8 selisih $d_i$; derajat kebebasannya adalah $8-1=7$. Latihan: jelaskan efek pengurangan korelasi positif terhadap $S_D^2$ dibanding $S_X^2+S_Y^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji struktur sebaran dan derajat kebebasan, bukan tata laksana pengujian hipotesis klinis (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan subbab 4A dengan perbandingan dua sampel bebas pada subbab 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan 16 pengukuran sebelum-sesudah milik 8 pasien sebagai dua sampel independen dengan $\nu=14$.</p>
  </details>
  <details>
  <summary><h3>C. Derajat kebebasan dua sampel bebas dengan varians sama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penggabungan dua varians sampel normal independen menghasilkan $\nu=n_1+n_2-2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dua peubah $\chi^2$ independen untuk membentuk varians gabungan $S_p^2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat aditif $\chi^2_{n_1-1}+\chi^2_{n_2-1}\sim\chi^2_{n_1+n_2-2}$</li>
    <li>Bobot derajat kebebasan dalam varians gabungan $S_p^2$</li>
    <li>Kondisi syarat $\sigma_1^2=\sigma_2^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Varians gabungan dirumuskan sebagai $S_p^2=\frac{(n_1-1)S_1^2+(n_2-1)S_2^2}{n_1+n_2-2}$ dengan jumlah derajat kebebasan total $\nu=n_1+n_2-2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $\frac{(n_1+n_2-2)S_p^2}{\sigma^2}=\frac{(n_1-1)S_1^2}{\sigma^2}+\frac{(n_2-1)S_2^2}{\sigma^2}\sim\chi^2_{n_1+n_2-2}$. Karena $\bar{X}_1-\bar{X}_2$ bebas dari $S_1^2$ dan $S_2^2$, rasio terstandardisasi mengikuti $t_{n_1+n_2-2}$ secara eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n_1=12$ dan $n_2=15$ dengan $s_1^2=4$ dan $s_2^2=6$ menghasilkan $s_p^2=(11\cdot 4+14\cdot 6)/25=5{,}12$ dengan $\nu=25$. Latihan: tunjukkan bahwa bila $n_1=n_2$, $S_p^2$ tereduksi menjadi rata-rata aritmetika $S_1^2$ dan $S_2^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kesamaan varians Levene atau prosedur keputusan Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi perbandingan terhadap pendekatan Welch-Satterthwaite pada subbab 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $S_p^2$ saat $n_1=5, s_1^2=100$ dan $n_2=50, s_2^2=2$ padahal varians kedua kelompok jauh berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Hampiran derajat kebebasan Welch-Satterthwaite</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara mendekati sebaran rasio dua sampel dengan varians tidak sama menggunakan pencocokan dua momen pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\nu_{\text{WS}}$ dan memahami batas rentangnya $\min(n_1-1,n_2-1)\le \nu_{\text{WS}}\le n_1+n_2-2$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan distribusi eksak untuk masalah Behrens-Fisher</li>
    <li>Pencocokan rata-rata dan varians dari kombinasi linier dua $\chi^2$ bebas</li>
    <li>Aturan pembulatan ke bawah versus interpolasi perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran Welch-Satterthwaite menggunakan $\nu_{\text{WS}}=\frac{(w_1+w_2)^2}{w_1^2/(n_1-1)+w_2^2/(n_2-1)}$, dengan $w_i=S_i^2/n_i$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $w_1=s_1^2/n_1$ dan $w_2=s_2^2/n_2$. Substitusikan ke rumus $\nu_{\text{WS}}$; jika dihitung manual untuk tabel cetak, bulatkan ke bawah demi menjaga kekonservatifan nilai kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n_1=6, s_1^2=16$ ($w_1=2{,}667$) dan $n_2=10, s_2^2=4$ ($w_2=0{,}4$) memberi $\nu_{\text{WS}}=(3{,}067)^2/(2{,}667^2/5+0{,}4^2/9)=6{,}53$ (dibulatkan ke bawah menjadi 6). Latihan: verifikasi bahwa jika $w_1=w_2$ dan $n_1=n_2$, maka $\nu_{\text{WS}}=2n_1-2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji derivasi momen pendekatan; bukan aturan desain eksperimen klinis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab 4C dan menggunakan sifat momen $\chi^2$ yang dibuktikan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $\nu_{\text{WS}}$ ke atas saat membaca tabel cetak sehingga memperkecil nilai kritis secara terlalu optimistis.</p>
  </details>
  <details>
  <summary><h3>E. Efek perubahan derajat kebebasan terhadap lebar selang dan daya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis secara kuantitatif bagaimana penambahan $n$ memperkecil faktor pengali $t_{\alpha/2;\nu}$ dengan laju menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan marjinal kuantil $t_{0{,}975;\nu}$ per tambahan satu pengamatan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan turunan laju turun kuantil pada $\nu\in[2,10]$ versus $\nu>30$</li>
    <li>Pengaruh ganda $n$ pada rasio $t_{0{,}975;n-1}/\sqrt{n}$</li>
    <li>Implikasi efisiensi desain ukuran sampel awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor setengah-lebar baku dinotasikan $h(n)=t_{1-\alpha/2;\,n-1}/\sqrt{n}$ untuk $\alpha\in(0,1)$ tetap [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan persentase penurunan $h(n)$ saat $n$ dinaikkan dari 4 ke 8 dibandingkan dari 30 ke 34. Pada $n$ kecil, baik $t_{\alpha/2;n-1}$ maupun $1/\sqrt{n}$ menyusut tajam sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\alpha=0{,}05$, $t_{0{,}975;3}/\sqrt{4}=1{,}591$, $t_{0{,}975;7}/\sqrt{8}=0{,}836$ (turun 47%), sedangkan $t_{0{,}975;29}/\sqrt{30}=0{,}373$ ke $n=34$ hanya turun 6%. Latihan: hitung $h(n)$ untuk $n=5,15,25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji geometri faktor skala $t/\sqrt{n}$; perhitungan ukuran sampel uji penuh berada di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep derajat kebebasan Bab 4 dengan sensitivitas ukuran sampel Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Beranggapan menaikkan ukuran sampel dari 4 menjadi 8 memberi penghematan lebar selang yang sama dengan menaikkannya dari 30 menjadi 34.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Asal-Usul dan Konstruksi Sebaran Khi-Kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan sebaran $\chi^2_\nu$ mulai dari kuadrat satu peubah normal baku, penjumlahan bebasnya, hingga kaitannya dengan varians sampel normal [S1][S2].</p>
  <details>
  <summary><h3>A. Sebaran kuadrat satu peubah normal baku</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF $\chi^2_1$ langsung dari teknik fungsi distribusi kumulatif $Y=Z^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $f_Y(y)=\frac{1}{\sqrt{2\pi}}y^{-1/2}e^{-y/2}$ untuk $y>0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peristiwa $\{Z^2\le y\}=\{-\sqrt{y}\le Z\le \sqrt{y}\}$</li>
    <li>Pendiferensialan $F_Y(y)=2\Phi(\sqrt{y})-1$ menggunakan aturan rantai</li>
    <li>Identifikasi sebagai kasus khusus $\text{Gamma}(1/2, 2)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $Z\sim N(0,1)$, peubah $Y=Z^2$ memiliki dukungan $y\in(0,\infty)$ dan berdistribusi $\chi^2_1\equiv\text{Gamma}(\alpha=1/2, \beta=2)$ (parameter skala $\beta$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan $f_Y(y)=\frac{d}{dy}[2\Phi(\sqrt{y})-1]=2\phi(\sqrt{y})\cdot\frac{1}{2\sqrt{y}}=\frac{1}{\sqrt{2\pi y}}e^{-y/2}$. Cocokkan dengan bentuk Gamma $\frac{1}{\Gamma(1/2)2^{1/2}}y^{1/2-1}e^{-y/2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P(\chi^2_1 \le 3{,}8415)=P(|Z|\le 1{,}9600)=0{,}95$. Latihan: hitung $P(0{,}25 \le Z^2 \le 2{,}25)$ dari tabel normal baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan kasus satu dimensi; konvolusi umum dibahas pada subbab 5B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi blok atomik pembentuk seluruh keluarga $\chi^2_\nu$ dan $F_{\nu_1,\nu_2}$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan densitas normal baku dengan faktor $2$ saat melipat dua sisi negatif dan positif $Z$ ke $Y=Z^2$.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah kuadrat nu peubah normal baku bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat reproduktif dan PDF $\chi^2_\nu$ melalui fungsi pembangkit momen (MGF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $M_{\chi^2_\nu}(t)=(1-2t)^{-\nu/2}$ dan menyimpulkan $\chi^2_\nu\equiv\text{Gamma}(\nu/2, 2)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan MGF untuk $Y=Z^2$: $M_Y(t)=(1-2t)^{-1/2}$ untuk $t\lt 1/2$</li>
    <li>MGF penjumlahan peubah acak bebas sebagai hasil kali MGF</li>
    <li>Sifat keunikan MGF untuk mengidentifikasi PDF $\chi^2_\nu$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $Z_1,\dots,Z_\nu\stackrel{\text{i.i.d.}}{\sim}N(0,1)$, maka $V=\sum_{i=1}^\nu Z_i^2\sim\chi^2_\nu$ dengan PDF $f_V(v)=\frac{1}{2^{\nu/2}\Gamma(\nu/2)}v^{\nu/2-1}e^{-v/2}$ untuk $v>0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $M_{Z^2}(t)=E[e^{tZ^2}]=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^\infty e^{-(1-2t)z^2/2}\,dz=(1-2t)^{-1/2}$ untuk $t\lt 1/2$. Kalikan $\nu$ kali menghasilkan $(1-2t)^{-\nu/2}$, yang identik dengan MGF $\text{Gamma}(\nu/2,2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=2$, PDF tereduksi menjadi $f_V(v)=\frac{1}{2}e^{-v/2}$, yaitu sebaran Eksponensial dengan rata-rata 2. Latihan: gunakan PDF $\chi^2_2$ untuk menghitung $P(V>6)$ secara eksak tanpa tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi parameter Gamma yang dipakai buku ini adalah parameter skala $\beta=2$ (bukan laju $\lambda=1/2$).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan subbab 5A dan langsung digunakan untuk menaksir sebaran varians sampel pada subbab 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai domain $t\in\mathbb{R}$ untuk MGF khi-kuadrat padahal integral divergen saat $t\ge 1/2$.</p>
  </details>
  <details>
  <summary><h3>C. Sebaran (n-1)S kuadrat dibagi sigma kuadrat dari sampel normal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema fundamental bahwa $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$ menggunakan dekomposisi jumlah kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan selisih $\sum(X_i-\mu)^2/\sigma^2$ dan $Z^2=n(\bar{X}-\mu)^2/\sigma^2$ via pembagian MGF [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $U = V + W$ dengan $U=\sum((X_i-\mu)/\sigma)^2\sim\chi^2_n$</li>
    <li>Kebebasan $V=(n-1)S^2/\sigma^2$ dan $W=n(\bar{X}-\mu)^2/\sigma^2\sim\chi^2_1$</li>
    <li>Pembagian MGF $M_V(t)=M_U(t)/M_W(t)=(1-2t)^{-(n-1)/2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik $V=\frac{(n-1)S^2}{\sigma^2}$ adalah besaran pivotal untuk varians populasi normal $\sigma^2$ dengan distribusi eksak $\chi^2_{n-1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena $V\perp W$ (bukti kebebasan $\bar{X}$ dan $S^2$ di subbab 2B), $M_U(t)=M_V(t)M_W(t)$. Substitusikan $M_U(t)=(1-2t)^{-n/2}$ dan $M_W(t)=(1-2t)^{-1/2}$ untuk mendapatkan $M_V(t)=(1-2t)^{-(n-1)/2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 11 kaleng cat dengan $\sigma=2$ mL menghasilkan $P(S^2>6{,}28)=P(10S^2/4>15{,}70)=P(\chi^2_{10}>15{,}70)\approx 0{,}109$. Latihan: hitung nilai $c$ sehingga $P(S^2\le c\sigma^2)=0{,}95$ untuk $n=15$.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi tidak berlaku apabila populasi asal melanggar asumsi normalitas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kebebasan subbab 2B dengan MGF subbab 5B dan menyuplai penyebut sebaran $t$ (Bab 2) dan $F$ (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembagi $n$ alih-alih $n-1$ pada $\frac{(n-1)S^2}{\sigma^2}$ sehingga menyebut $nS^2/\sigma^2\sim\chi^2_n$.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah kuadrat terstandar dan interpretasi jarak Mahalanobis</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan statistik $\chi^2_k$ sebagai kuadrat jarak Euclidean dari pusat distribusi normal baku berdimensi $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan bola berjari-jari $r$ di $\mathbb{R}^k$ dengan kuantil $\chi^2_k$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kuadrat $\mathbf{Z}^\top\mathbf{Z}=\sum_{i=1}^k Z_i^2$</li>
    <li>Perluasan matriks kovarians $\mathbf{\Sigma}$ menjadi $(\mathbf{X}-\boldsymbol{\mu})^\top\mathbf{\Sigma}^{-1}(\mathbf{X}-\boldsymbol{\mu})$</li>
    <li>Makna elipsoid kepercayaan berdimensi $k$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak Mahalanobis kuadrat didefinisikan sebagai $D^2=(\mathbf{X}-\boldsymbol{\mu})^\top\mathbf{\Sigma}^{-1}(\mathbf{X}-\boldsymbol{\mu})$. Untuk $\mathbf{X}\sim N_k(\boldsymbol{\mu},\mathbf{\Sigma})$ dengan $\mathbf{\Sigma}$ definit positif, $D^2\sim\chi^2_k$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan $\mathbf{\Sigma}^{-1/2}$ (Cholesky atau dekomposisi spektral), lalu terapkan $\mathbf{Z}=\mathbf{\Sigma}^{-1/2}(\mathbf{X}-\boldsymbol{\mu})\sim N_k(\mathbf{0},\mathbf{I}_k)$. Maka $D^2=\mathbf{Z}^\top\mathbf{Z}\sim\chi^2_k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor dua sumbu ($k=2$) dengan galat normal bebas $\sigma=1$ mm memiliki elips 95% berjari-jari $\sqrt{\chi^2_{0{,}95;2}}=\sqrt{5{,}991}=2{,}448$ mm. Latihan: hitung jari-jari bola 95% untuk $k=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendugaan matriks kovarians sampel atau statistik Hotelling $T^2$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang normal dengan keluarga $\chi^2$ sebelum masuk ke tabel sifat pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas 95% dua dimensi dengan $\pm 1{,}96$ per sumbu secara independen sehingga cakupan sebenarnya turun menjadi $0{,}95^2=0{,}9025$.</p>
  </details>
  <details>
  <summary><h3>E. Bentuk kuadrat idempoten dan catatan batas terhadap teorema Cochran</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan syarat aljabar matriks proyeksi agar $\mathbf{Z}^\top\mathbf{A}\mathbf{Z}$ berdistribusi $\chi^2$ secara eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sifat simetris dan idempoten ($\mathbf{A}^2=\mathbf{A}$) serta menentukan $\nu=\text{tr}(\mathbf{A})$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian matriks pemusatan $\mathbf{H}=\mathbf{I}_n-\frac{1}{n}\mathbf{1}\mathbf{1}^\top$</li>
    <li>Verifikasi $\mathbf{H}^2=\mathbf{H}$ dan $\text{rank}(\mathbf{H})=\text{tr}(\mathbf{H})=n-1$</li>
    <li>Penyebutan singkat batas ke cabang Probabilitas untuk bukti Cochran penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\mathbf{Z}\sim N_n(\mathbf{0},\mathbf{I}_n)$ dan matriks simetris idempoten $\mathbf{A}$ berpangkat $r$, berlaku $\mathbf{Z}^\top\mathbf{A}\mathbf{Z}\sim\chi^2_r$ dengan $r=\text{tr}(\mathbf{A})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga syarat pada $\mathbf{A}$: (1) $\mathbf{A}^\top=\mathbf{A}$, (2) $\mathbf{A}^2=\mathbf{A}$, (3) nilai eigen hanya 0 atau 1. Lalu tulis $\mathbf{Z}^\top\mathbf{A}\mathbf{Z}=\sum_{j=1}^r Y_j^2$ di basis eigen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=4$, matriks pemusatan $\mathbf{H}$ berdiagonal $3/4$ dan luar-diagonal $-1/4$; nilai $\text{tr}(\mathbf{H})=4(3/4)=3$, tepat sama dengan derajat kebebasan $S^2$. Latihan: verifikasi $\mathbf{H}^2=\mathbf{H}$ untuk $n=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian teorema Cochran lengkap untuk dekomposisi banyak bentuk kuadrat sekaligus menjadi milik cabang Probabilitas dan Buku 25 (ANOVA).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa $\sum(X_i-\bar{X})^2/\sigma^2\sim\chi^2_{n-1}$ dalam bentuk matriks kompak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung derajat kebebasan matriks proyeksi sebagai $n$ padahal trace-nya bernilai $n-1$ atau kurang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sifat-Sifat Analitis dan Hampiran Sebaran Khi-Kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas momen, kecondongan kanan, modus, sifat aditif, dan dua hampiran normal klasik (klasik dan Wilson-Hilferty) bagi sebaran $\chi^2_\nu$ [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Rata-rata, varians, kecondongan, dan kurtosis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan momen pusat pertama hingga keempat dari MGF $\chi^2_\nu$ dan fungsi pembangkit kumulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh momen dasar dari parameter $\nu$ tanpa mengintegralkan ulang PDF [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pembangkit kumulan $K(t)=-\frac{\nu}{2}\ln(1-2t)$</li>
    <li>Kumulan ke-$r$: $\kappa_r=2^{r-1}(r-1)!\,\nu$</li>
    <li>Nilai eksak rata-rata $\nu$, varians $2\nu$, kecondongan $\sqrt{8/\nu}$, dan kurtosis berlebih $12/\nu$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $V\sim\chi^2_\nu$, berlaku $E[V]=\nu$, $\text{Var}(V)=2\nu$, $\text{Skew}(V)=\sqrt{8/\nu}$, dan kurtosis berlebih $12/\nu$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan deret Maclaurin $\ln(1-2t)=-\sum_{r=1}^\infty\frac{(2t)^r}{r}$ sehingga $K(t)=\sum_{r=1}^\infty \frac{2^{r-1}(r-1)!\nu}{r!}t^r$. Ambil koefisien $t^r/r!$ untuk memperoleh kumulan ke-$r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\chi^2_{10}$ memiliki rata-rata $10$, simpangan baku $\sqrt{20}=4{,}472$, kecondongan $\sqrt{0{,}8}=0{,}894$, dan kurtosis berlebih $1{,}2$. Latihan: cari $\nu$ minimum agar kecondongan kurang dari $0{,}2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas momen negatif berorde tinggi selain yang dibutuhkan untuk $E[V^{-1}]$ di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan MGF subbab 5B dan menjadi dasar evaluasi kualitas hampiran normal pada subbab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira varians $\chi^2_\nu$ sama dengan $\nu$ seperti pada sebaran Poisson, padahal nilainya $2\nu$.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk kurva, dukungan positif, dan letak modus</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan perubahan geometri kurva $\chi^2_\nu$ ketika $\nu$ meningkat dari $1$ hingga nilai besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah kurva asimtotik di nol, menurun monoton, atau unimodal dengan modus di $\nu-2$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku $\lim_{v\to 0^+}f_V(v)$ untuk $\nu=1$, $\nu=2$, dan $\nu\ge 3$</li>
    <li>Penurunan letak modus $v_{\text{mod}}=\nu-2$ untuk $\nu\ge 2$</li>
    <li>Hubungan ketaksamaan modus $\lt $ median $\lt $ rata-rata pada kecondongan kanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dukungan $\chi^2_\nu$ adalah $(0,\infty)$ untuk $\nu\le 2$ (atau $[0,\infty)$ untuk $\nu>2$). Modus eksak untuk $\nu\ge 2$ adalah $\nu-2$, dan mediannya kira-kira $\nu(1-\frac{2}{9\nu})^3$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setel turunan $\frac{d}{dv}\ln f_V(v)=\frac{\nu/2-1}{v}-\frac{1}{2}=0$ sehingga $v=\nu-2$ (berlaku untuk $\nu>2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=8$, modus $=6$, median $\approx 7{,}344$, dan rata-rata $=8$. Latihan: jelaskan mengapa grafik $\chi^2_1$ dan $\chi^2_2$ tidak memiliki puncak interior.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji $\chi^2$ sentral; kasus non-sentral dengan parameter $\lambda>0$ dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan asimetri yang menjelaskan mengapa tabel $\chi^2$ tidak bisa dilipat dua seperti tabel $t$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari titik kritis kiri $\chi^2_{0{,}025;\nu}$ dengan membalik tanda nilai kanan $\chi^2_{0{,}975;\nu}$.</p>
  </details>
  <details>
  <summary><h3>C. Sifat aditif dan dekomposisi bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan penjumlahan dua atau lebih peubah $\chi^2$ saling bebas tetap dalam keluarga yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dan menguraikan komponen $\chi^2$ independen beserta syarat eksaknya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan $U\sim\chi^2_{\nu_1}$ dan $V\sim\chi^2_{\nu_2}$ bebas $\implies U+V\sim\chi^2_{\nu_1+\nu_2}$</li>
    <li>Implikasi sebaliknya (hanya bila selisih diketahui non-negatif dan bebas dari salah satu komponen)</li>
    <li>Peringatan mengenai peubah berkorelasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $U_1,\dots,U_k$ saling bebas dengan $U_j\sim\chi^2_{\nu_j}$, maka $\sum_{j=1}^k U_j\sim\chi^2_{\sum_{j=1}^k \nu_j}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan MGF: $M_{\sum U_j}(t)=\prod_{j=1}^k (1-2t)^{-\nu_j/2}=(1-2t)^{-(\sum \nu_j)/2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dua varians sampel independen $n_1=9$ dan $n_2=13$ berasal dari populasi normal bervarians sama $\sigma^2$, maka $(8S_1^2+12S_2^2)/\sigma^2\sim\chi^2_{20}$. Latihan: tunjukkan mengapa $2Z_1^2$ tidak berdistribusi $\chi^2_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus bentuk kuadrat berkorelasi umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung konstruksi penyebut $S_p^2$ (Bab 4) dan analisis rasio $F$ (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $\chi^2_3+\chi^2_3$ ketika kedua peubah berasal dari data yang sama sehingga tidak bebas.</p>
  </details>
  <details>
  <summary><h3>D. Hampiran normal klasik via Teorema Limit Pusat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pendekatan $(V-\nu)/\sqrt{2\nu}\approx N(0,1)$ dan menguji galatnya pada ekor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas kecukupan hampiran normal langsung untuk nilai $\nu$ besar [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi $V$ sebagai jumlah $\nu$ peubah i.i.d. $\chi^2_1$</li>
    <li>Penerapan TLP langsung menghasilkan rata-rata $\nu$ dan simpangan baku $\sqrt{2\nu}$</li>
    <li>Keterbatasan kelambatan konvergensi pada ekor kanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan TLP, $Z_{\text{klasik}}=\frac{V-\nu}{\sqrt{2\nu}}\xrightarrow{d}N(0,1)$ saat $\nu\to\infty$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hampiran kuantil $\chi^2_{p;\nu}\approx \nu + z_p\sqrt{2\nu}$. Bandingkan dengan nilai eksak untuk $\nu=30$ dan $\nu=100$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=30, p=0{,}95$, hampiran klasik memberi $30+1{,}6449\sqrt{60}=42{,}741$ vs eksak $43{,}773$ (galat $-1{,}032$). Latihan: hitung galat yang sama pada $\nu=100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengevaluasi galat kuantil; hampiran yang jauh lebih akurat dibahas pada subbab 6E.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan momen subbab 6A dan menjadi tolok ukur dibandingkan transformasi akar kubik subbab 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran klasik pada $\nu=10$ untuk tingkat ekor ekstrem $p=0{,}999$ tanpa memeriksa besarnya kecondongan.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi Wilson-Hilferty untuk akurasi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan transformasi pangkat $1/3$ yang mereduksi kecondongan $\chi^2_\nu$ secara drastis dibanding hampiran klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus Wilson-Hilferty untuk menaksir kuantil $\chi^2_{p;\nu}$ dengan galat sangat kecil [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motivasi pengurangan kecondongan dengan transformasi daya $(V/\nu)^{1/3}$</li>
    <li>Rata-rata hampiran $1-\frac{2}{9\nu}$ dan varians $\frac{2}{9\nu}$</li>
    <li>Perbandingan akurasi terhadap hampiran akar kuadrat Fisher</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Wilson-Hilferty (1931): $\chi^2_{p;\nu}\approx \nu\left(1-\frac{2}{9\nu}+z_p\sqrt{\frac{2}{9\nu}}\right)^3$ untuk $p\in(0,1)$ dan $\nu\ge 3$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $a=\frac{2}{9\nu}$, evaluasi $1-a+z_p\sqrt{a}$, pangkatkan tiga, lalu kalikan dengan $\nu$. Akurasi sangat baik bahkan untuk $\nu$ serendah $5$ hingga $10$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu=30, p=0{,}95$, $a=2/270=0{,}007407$, hasil $=30(1-0{,}007407+1{,}6449\cdot 0{,}086066)^3=43{,}780$ vs eksak $43{,}773$ (galat hanya $+0{,}007$!). Latihan: hitung kuantil $p=0{,}05$ untuk $\nu=10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deret Cornish-Fisher orde keempat secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi algoritma cepat berakurasi tinggi saat tabel cetak tidak tersedia pada Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memangkatkan tiga suku dalam kurung sebelum mengalikannya dengan $\nu$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Asal-Usul dan Konstruksi Sebaran F</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan distribusi $F$ sebagai rasio dua peubah $\chi^2$ bebas yang dinormalisasi derajat kebebasannya, serta menurunkan PDF-nya melalui Jacobian [S1][S2].</p>
  <details>
  <summary><h3>A. Konteks rasio dua varians sampel dan penamaan F oleh Snedecor</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan motivasi awal perbandingan dua keragaman sampel normal dan hubungan historis dengan transformasi $z$ Fisher.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan statistik $z$ Fisher (1924) dari rasio varians $F$ yang dipopulerkan Snedecor [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $\sigma_1^2$ dan $\sigma_2^2$ melalui rasio bebas satuan $S_1^2/S_2^2$</li>
    <li>Definisi transformasi Fisher $z_{\text{F}}=\frac{1}{2}\ln F$</li>
    <li>Asal-usul rasio varians bebas parameter ketika $\sigma_1^2=\sigma_2^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S_1^2$ dan $S_2^2$ adalah varians sampel normal independen dengan parameter $\sigma_1^2$ dan $\sigma_2^2$, maka $\frac{S_1^2/\sigma_1^2}{S_2^2/\sigma_2^2}\sim F_{n_1-1,n_2-1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika kedua varians populasi sama ($\sigma_1^2=\sigma_2^2$), rasio $S_1^2/S_2^2$ menjadi besaran pivotal berdistribusi $F_{n_1-1,n_2-1}$ tanpa perlu mengetahui nilai bersama $\sigma^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji keragaman mesin A ($n_1=10, s_1^2=14{,}4$) dan mesin B ($n_2=16, s_2^2=6{,}0$) memberi $F=14{,}4/6{,}0=2{,}40$ pada $(9,15)$ derajat kebebasan. Latihan: hitung nilai padanan $z_{\text{F}}=\frac{1}{2}\ln(2{,}40)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel ANOVA atau penguraian varians faktor (Buku 25).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hasil $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$ dari Bab 5C sebagai pembilang dan penyebut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio $S_1^2/S_2^2$ selalu mengikuti $F_{n_1-1,n_2-1}$ meskipun $\sigma_1^2\neq\sigma_2^2$.</p>
  </details>
  <details>
  <summary><h3>B. Definisi kanonik rasio dua chi-kuadrat bebas terbagi derajat kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan definisi formal peubah acak $F_{\nu_1,\nu_2}$ dengan urutan parameter yang ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat tak-komutatif urutan $(\nu_1,\nu_2)$ pada pembilang dan penyebut [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah $U\sim\chi^2_{\nu_1}$ dan $V\sim\chi^2_{\nu_2}$ saling bebas</li>
    <li>Pembagian dengan derajat kebebasan masing-masing</li>
    <li>Arti indeks pertama $\nu_1$ (pembilang) dan kedua $\nu_2$ (penyebut)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah $W=\frac{U/\nu_1}{V/\nu_2}$ berdistribusi $F_{\nu_1,\nu_2}$ apabila $U\sim\chi^2_{\nu_1}$, $V\sim\chi^2_{\nu_2}$, dan $U\perp V$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa faktor skala $\nu_2/\nu_1$ dalam bentuk $W=\frac{\nu_2}{\nu_1}\frac{U}{V}$. Kesalahan menukar $\nu_1$ dan $\nu_2$ mengubah distribusi menjadi $1/W$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $U=Z_1^2+Z_2^2$ dan $V=Z_3^2+Z_4^2+Z_5^2+Z_6^2$ bebas, rasio $2U/V$ berdistribusi $F_{2,4}$. Latihan: identifikasi parameter $(\nu_1,\nu_2)$ dari $3Z_1^2/(Z_2^2+Z_3^2+Z_4^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sebaran $F$ non-sentral dengan pembilang $\chi^2_{\nu_1}(\lambda)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi penurunan PDF $F$ pada subbab 7C dan hubungan resiprokal pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $\nu_1$ dan $\nu_2$ saat membaca nilai kritis pada tabel $F$ dua indeks.</p>
  </details>
  <details>
  <summary><h3>C. Derivasi PDF sebaran F melalui transformasi Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus densitas eksplisit $F_{\nu_1,\nu_2}$ pada dukungan positif $(0,\infty)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan substitusi $w=(u/\nu_1)/(v/\nu_2)$ dan $y=v$ hingga diperoleh tetapan fungsi Beta [S2][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Densitas gabungan $f_{U,V}(u,v)=f_U(u)f_V(v)$</li>
    <li>Substitusi invers $u=(\nu_1/\nu_2)wy$ dan $v=y$ dengan Jacobian $|J|=(\nu_1/\nu_2)y$</li>
    <li>Pengintegralan terhadap $y\in(0,\infty)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi padat peluang $F_{\nu_1,\nu_2}$ untuk $w>0$ adalah $f_W(w)=\frac{\Gamma((\nu_1+\nu_2)/2)}{\Gamma(\nu_1/2)\Gamma(\nu_2/2)}\left(\frac{\nu_1}{\nu_2}\right)^{\nu_1/2}\frac{w^{\nu_1/2-1}}{\left(1+\frac{\nu_1}{\nu_2}w\right)^{(\nu_1+\nu_2)/2}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan eksponen $y$: $y^{(\nu_1+\nu_2)/2-1}\exp\left\{-\frac{y}{2}\left(1+\frac{\nu_1}{\nu_2}w\right)\right\}$. Integralkan terhadap $y$ memakai identitas Gamma sehingga muncul tetapan Beta $1/B(\nu_1/2,\nu_2/2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(\nu_1,\nu_2)=(2,2)$, diperoleh $f_W(w)=(1+w)^{-2}$ untuk $w>0$. Latihan: verifikasi integral $\int_0^\infty (1+w)^{-2}\,dw=1$ dan hitung $P(F_{2,2}>3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan sebaran $F$ matriks (Wishart).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan fungsi Gamma/Beta dari subbab 1E dan menghasilkan rumus inti untuk Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor $(\nu_1/\nu_2)^{\nu_1/2}$ pada konstanta depan sehingga integral total tidak sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi ke sebaran Beta dan Beta terbalik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa $Y=\frac{\nu_1 F}{\nu_2+\nu_1 F}$ mengikuti sebaran $\text{Beta}(\nu_1/2,\nu_2/2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang ekor $F$ dari CDF sebaran Beta baku [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aljabar substitusi $y=\frac{U}{U+V}$ dari rasio $F$</li>
    <li>Penentuan Jacobian $dw/dy = \frac{\nu_2}{\nu_1(1-y)^2}$</li>
    <li>Aplikasi pada komputasi kuantil numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $W\sim F_{\nu_1,\nu_2}$, maka $Y=\frac{(\nu_1/\nu_2)W}{1+(\nu_1/\nu_2)W}\sim\text{Beta}\left(\frac{\nu_1}{2},\frac{\nu_2}{2}\right)$ dengan $Y\in(0,1)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $w=\frac{\nu_2}{\nu_1}\frac{y}{1-y}$ ke $f_W(w)|dw/dy|$. Seluruh faktor $(\nu_1/\nu_2)$ hilang dan tersisa $y^{\nu_1/2-1}(1-y)^{\nu_2/2-1}/B(\nu_1/2,\nu_2/2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $W\sim F_{4,6}$ dan $w=3$, $y=(4\cdot 3)/(6+12)=2/3$, sehingga $P(F_{4,6}\le 3)=I_{2/3}(2,3)$. Latihan: hitung nilai eksak $I_{2/3}(2,3)$ secara manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode inferensi proporsi Bayesian berbasis prior Beta.</p>
  <h4>Keterkaitan</h4>
  <p>Memadankan cara kerja fungsi Beta tak lengkap untuk $t$ (subbab 3D) dan $F$ (subbab 7D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $y=w/(1+w)$ tanpa memasukkan faktor rasio $\nu_1/\nu_2$ saat $\nu_1\neq\nu_2$.</p>
  </details>
  <details>
  <summary><h3>E. Kasus khusus (2, v2) dan (v1, 2) dalam bentuk tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap kesederhanaan PDF dan CDF ketika salah satu derajat kebebasan bernilai 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi nilai kritis eksak $F_{2,\nu_2}$ dan $F_{\nu_1,2}$ tanpa membuka tabel atau komputer [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk CDF tertutup untuk $\nu_1=2$ sebagai fungsi rasional dari $w$</li>
    <li>Bentuk CDF tertutup untuk $\nu_2=2$ via kebalikan</li>
    <li>Contoh pemakaian cepat untuk verifikasi kode perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $W\sim F_{2,\nu_2}$: $F_W(w)=1-\left(1+\frac{2w}{\nu_2}\right)^{-\nu_2/2}$. Untuk $W\sim F_{\nu_1,2}$: $F_W(w)=\left(\frac{\nu_1 w}{2+\nu_1 w}\right)^{\nu_1/2}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus invers $w_p=\frac{\nu_2}{2}\left[(1-p)^{-2/\nu_2}-1\right]$ untuk mencari kuantil atas $F_{2,\nu_2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $F_{2,8}$ dan $p=0{,}95$, $w_{0{,}95}=4(0{,}05^{-1/4}-1)=4(2{,}1147-1)=4{,}4590$. Latihan: hitung kuantil $p=0{,}95$ untuk $F_{8,2}$ dan bandingkan dengan kebalikan kuantil $0{,}05$ dari $F_{2,8}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila tepat satu atau kedua parameter bernilai $2$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan jembatan uji cepat menuju sifat resiprokal $F$ pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus tertutup $(2,\nu_2)$ untuk pasangan derajat kebebasan genap lain seperti $(4,8)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sifat-Sifat Analitis, Momen, dan Resiprokal Sebaran F</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas momen $F_{\nu_1,\nu_2}$, modus, sifat kebalikan (resiprokal), serta limit menuju $\chi^2$ dan normal [S1][S2].</p>
  <details>
  <summary><h3>A. Rata-rata dan varians eksak beserta syarat keberadaannya</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $E[F]$ dan $\text{Var}(F)$ menggunakan kebebasan pembilang dan penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $E[F]$ hanya bergantung pada $\nu_2$ dan tidak ada bila $\nu_2\le 2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $E[W]=\frac{\nu_2}{\nu_1}E[U]\,E[V^{-1}]$</li>
    <li>Syarat eksistensi momen ke-$k$: $k\lt\nu_2/2$</li>
    <li>Rumus varians tertutup untuk $\nu_2>4$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $W\sim F_{\nu_1,\nu_2}$: $E[W]=\frac{\nu_2}{\nu_2-2}$ ($\nu_2>2$), dan $\text{Var}(W)=\frac{2\nu_2^2(\nu_1+\nu_2-2)}{\nu_1(\nu_2-2)^2(\nu_2-4)}$ ($\nu_2>4$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $E[V^{-1}]=1/(\nu_2-2)$ dan $E[V^{-2}]=1/[(\nu_2-2)(\nu_2-4)]$ dari distribusi $\chi^2_{\nu_2}$, sementara $E[U]=\nu_1$ dan $E[U^2]=\nu_1(\nu_1+2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $F_{5,10}$ memiliki rata-rata $10/8=1{,}25$ dan varians $=200(13)/(5\cdot 64\cdot 6)=1{,}3542$. Latihan: buktikan bahwa $\lim_{\nu_2\to\infty}E[F]=1$ terlepas dari nilai $\nu_1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas momen negatif berorde tinggi selain lewat sifat resiprokal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi struktur PDF subbab 7C dan membandingkan eksistensi momen dengan $t_\nu$ pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rata-rata $F_{\nu_1,\nu_2}$ tepat bernilai $1$ untuk semua derajat kebebasan berhingga.</p>
  </details>
  <details>
  <summary><h3>B. Sifat resiprokal: hubungan F(v1, v2) dan 1/F(v2, v1)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas kebalikan yang memungkinkan tabel $F$ hanya mencetak kuantil ekor kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kuantil kiri $F_{\alpha;\nu_1,\nu_2}$ dari nilai kanan $F_{1-\alpha;\nu_2,\nu_1}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti aljabar langsung dari definisi $1/W=(V/\nu_2)/(U/\nu_1)$</li>
    <li>Urutan pertukaran indeks $(\nu_1,\nu_2)\leftrightarrow(\nu_2,\nu_1)$</li>
    <li>Konsekuensi untuk perhitungan selang kepercayaan rasio varians</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat resiprokal menyatakan $W\sim F_{\nu_1,\nu_2}\iff W^{-1}\sim F_{\nu_2,\nu_1}$. Dalam notasi kuantil: $F_{p;\,\nu_1,\nu_2}=\frac{1}{F_{1-p;\,\nu_2,\nu_1}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menemukan nilai kiri $F_{0{,}025;\,5,10}$, tukar indeks menjadi $(10,5)$, cari nilai ekor kanan $F_{0{,}975;\,10,5}$, lalu ambil kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $F_{0{,}975;\,10,5}=6{,}619$, maka $F_{0{,}025;\,5,10}=1/6{,}619=0{,}1511$. Latihan: gunakan sifat resiprokal untuk menentukan batas bawah selang rasio varians $95\%$ dengan $(n_1,n_2)=(8,12)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku eksak hanya untuk distribusi $F$ sentral.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan utama pembacaan tabel cetak dua arah di Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kebalikan $1/F_{0{,}975;\,5,10}$ tanpa menukar posisi derajat kebebasan pembilang dan penyebut.</p>
  </details>
  <details>
  <summary><h3>C. Kecondongan kanan, modus, dan median</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kurva $F$ selalu miring ke kanan dan letak puncaknya berada di bawah angka 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan modus eksak $F_{\nu_1,\nu_2}$ dan membandingkan posisinya terhadap 1 dan rata-rata [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keberadaan modus interior $\nu_1>2$</li>
    <li>Turunan log-densitas menghasilkan modus $\frac{\nu_1-2}{\nu_1}\cdot\frac{\nu_2}{\nu_2+2}$</li>
    <li>Bentuk menurun monoton untuk $\nu_1=1$ dan $\nu_1=2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modus $F_{\nu_1,\nu_2}$ untuk $\nu_1>2$ adalah $w_{\text{mod}}=\frac{\nu_1-2}{\nu_1}\cdot\frac{\nu_2}{\nu_2+2}\lt 1$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil $\frac{d}{dw}\ln f_W(w)=\frac{\nu_1/2-1}{w}-\frac{(\nu_1+\nu_2)/2\cdot(\nu_1/\nu_2)}{1+(\nu_1/\nu_2)w}=0$ dan selesaikan untuk $w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $F_{10,20}$, modus $=(8/10)(20/22)=0{,}7273$, sementara rata-rata $=20/18=1{,}1111$. Latihan: hitung selisih modus dan rata-rata untuk $F_{4,6}$ dan $F_{40,60}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kecondongan tingkat tinggi untuk $\nu_2\le 6$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri kurva dengan cara menilai kewajaran nilai $F$ hasil pengamatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena $F\lt 1$ di sampel, varians kedua kelompok pasti tidak berbeda jauh tanpa memeriksa nilai kritis kiri.</p>
  </details>
  <details>
  <summary><h3>D. Limit saat derajat kebebasan penyebut membesar menuju tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa $\nu_1 F_{\nu_1,\nu_2}\xrightarrow{d}\chi^2_{\nu_1}$ ketika $\nu_2\to\infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hukum bilangan besar lemah pada $V/\nu_2\xrightarrow{p}1$ dan teorema Slutsky [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi dalam peluang $V/\nu_2\xrightarrow{p}1$</li>
    <li>Perkalian $\nu_1 W = U / (V/\nu_2)$</li>
    <li>Aplikasi langsung dalam uji serentak sampel besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $\nu_1$ tetap dan $\nu_2\to\infty$, berlaku $\nu_1 F_{\nu_1,\nu_2}\xrightarrow{d}\chi^2_{\nu_1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena $E[V/\nu_2]=1$ dan $\text{Var}(V/\nu_2)=2/\nu_2\to 0$, ketaksamaan Chebyshev menjamin $V/\nu_2\xrightarrow{p}1$. Menurut Slutsky, $U/(V/\nu_2)\xrightarrow{d}U\sim\chi^2_{\nu_1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu_1=3, \alpha=0{,}05$, nilai $3\cdot F_{0{,}95;\,3,120}=3(2{,}6802)=8{,}041$ mendekati $\chi^2_{0{,}95;\,3}=7{,}815$. Latihan: hitung selisihnya pada $\nu_2=1000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $\nu_1$ tetap; kasus kedua parameter membesar bersamaan dibahas pada subbab 8E.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun jembatan langsung dari Bab 8 ke Bab 9 tentang relasi menyeluruh antar-tiga sebaran uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $F_{\nu_1,\nu_2}$ sendiri (tanpa dikalikan $\nu_1$) yang konvergen ke $\chi^2_{\nu_1}$.</p>
  </details>
  <details>
  <summary><h3>E. Limit saat kedua derajat kebebasan membesar bersamaan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perilaku $F_{\nu_1,\nu_2}$ ketika baik $\nu_1$ maupun $\nu_2$ menuju tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konvergensi titik $F\xrightarrow{p}1$ dan normalitas asimtotik $\ln F$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians asimtotik $\text{Var}(F)\approx 2(\nu_1^{-1}+\nu_2^{-1})$</li>
    <li>Sifat simetris dari statistik Fisher $z_{\text{F}}=\frac{1}{2}\ln F$</li>
    <li>Hampiran normal $\ln F\approx N(0, 2(\nu_1^{-1}+\nu_2^{-1}))$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\nu_1,\nu_2$ besar, metode delta pada $\ln F$ menghasilkan hampiran $N\!\left(\frac{1}{\nu_2}-\frac{1}{\nu_1},\, 2\left(\frac{1}{\nu_1}+\frac{1}{\nu_2}\right)\right)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $\ln F = \ln(U/\nu_1)-\ln(V/\nu_2)$. Untuk $\nu$ besar, $\text{Var}(\ln(U/\nu))\approx 2/\nu$ dan distribusi masing-masing makin simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu_1=60,\nu_2=80$, simpangan baku $\ln F\approx\sqrt{2(1/60+1/80)}=0{,}2415$. Latihan: taksir $F_{0{,}95;\,60,80}$ dari $\exp(1{,}6449\cdot 0{,}2415)$ dan bandingkan terhadap nilai eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan saddlepoint untuk rasio bentuk kuadrat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar matematis bagi hampiran nilai kritis tabel $F$ besar pada Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran normal langsung pada skala asli $F$ yang miring kanan daripada pada skala logaritmik $\ln F$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Hubungan Aljabar antara t, Khi-Kuadrat, dan F</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ketiga sebaran uji ke dalam satu peta identitas eksak dan transformasi limit, menunjukkan bagaimana $t^2=F_{1,\nu}$ mengaitkan ketiga keluarga [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Identitas eksak kuadrat sebaran t sama dengan F(1, nu)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika $T\sim t_\nu$, maka $T^2\sim F_{1,\nu}$ secara aljabar maupun melalui transformasi PDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi nilai kritis dua sisi $t_{1-\alpha/2;\,\nu}$ menjadi nilai kritis satu sisi kanan $F_{1-\alpha;\,1,\nu}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $T^2=Z^2/(V/\nu)=(Z^2/1)/(V/\nu)$</li>
    <li>Bukti kesetaraan peluang $P(|T|>c)=P(F_{1,\nu}>c^2)$</li>
    <li>Mengapa kesetaraan ini hanya berlaku untuk $t$ dua sisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $T\sim t_\nu$, maka $T^2\sim F_{1,\nu}$. Secara ekuivalen, $(t_{1-\alpha/2;\,\nu})^2 = F_{1-\alpha;\,1,\nu}$ untuk setiap $\alpha\in(0,1)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pembuktian definisi: $Z\sim N(0,1)\implies Z^2\sim\chi^2_1$, dan $Z^2\perp V\sim\chi^2_\nu$. Maka $T^2=(Z^2/1)/(V/\nu)\sim F_{1,\nu}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=10, \alpha=0{,}05$, $(t_{0{,}975;\,10})^2=(2{,}2281)^2=4{,}9646=F_{0{,}95;\,1,10}$. Latihan: hitung $F_{0{,}99;\,1,20}$ hanya dengan melihat kolom $0{,}005$ ekor kanan tabel $t_{20}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas kuadrat menghilangkan informasi tanda ($+$ atau $-$) sehingga tidak membedakan arah alternatif satu sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat langsung konstruksi $t$ (Bab 2) dan $F$ (Bab 7) dalam satu teorema simetris.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $(t_{0{,}95;\,\nu})^2$ dengan $F_{0{,}95;\,1,\nu}$ alih-alih $F_{0{,}90;\,1,\nu}$.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi kebalikan dari F(1, nu) ke t melalui akar bertanda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat pemulihan distribusi $t_\nu$ dari peubah $W\sim F_{1,\nu}$ dengan penentuan tanda simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $S\sqrt{W}\sim t_\nu$ bila $S\in\{-1,+1\}$ adalah peubah Rademacher bebas dari $W$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakmungkinan memulihkan tanda dari $W=T^2$ saja</li>
    <li>Peran koin adil Rademacher $P(S=1)=P(S=-1)=1/2$</li>
    <li>Simetri PDF yang menjamin pemulihan distribusi $t_\nu$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $W\sim F_{1,\nu}$ dan $P(S=\pm 1)=1/2$ independen dari $W$, maka $T=S\sqrt{W}\sim t_\nu$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peluang total: untuk $t>0$, $P(S\sqrt{W}\le t)=\frac{1}{2}+\frac{1}{2}P(W\le t^2)=\frac{1}{2}+\frac{1}{2}P(|T|\le t)=F_{t_\nu}(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $F_{0{,}90;\,1,15}=3{,}0732$, maka $\sqrt{3{,}0732}=1{,}7531=t_{0{,}95;\,15}$. Latihan: hitung $t_{0{,}995;\,12}$ dari $F_{0{,}99;\,1,12}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk $\nu_1=1$; untuk $\nu_1\ge 2$ akar dari $F_{\nu_1,\nu_2}$ tidak mengikuti $t$.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kebalikan fungsional dari subbab 9A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil $\sqrt{F_{1,\nu}}$ positif saja lalu memperlakukannya sebagai $t_\nu$, padahal sebenarnya itu adalah half-$t$.</p>
  </details>
  <details>
  <summary><h3>C. Jaring diagram limit antar N(0,1), t, chi-kuadrat, dan F</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh jalur transformasi eksak dan asimtotik ke dalam satu peta relasi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri setiap panah transformasi beserta kondisi limit parameter ($
u\to\infty$, $\nu_1\to\infty$, atau $\nu_2\to\infty$) [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur $Z\to\chi^2_1\to\chi^2_\nu$</li>
    <li>Jalur $t_\nu\to N(0,1)$ dan $t_\nu^2=F_{1,\nu}\to\chi^2_1$</li>
    <li>Jalur $\nu_1 F_{\nu_1,\nu_2}\to\chi^2_{\nu_1}$ dan $1/F_{\nu_1,\nu_2}=F_{\nu_2,\nu_1}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan relasi limit: (i) $t_\nu\xrightarrow{d}Z$; (ii) $t_\nu^2=F_{1,\nu}\xrightarrow{d}\chi^2_1$; (iii) $\nu_1 F_{\nu_1,\nu_2}\xrightarrow{d}\chi^2_{\nu_1}$ ($\nu_2\to\infty$); (iv) $\nu_2/F_{\nu_1,\nu_2}\xrightarrow{d}\chi^2_{\nu_2}$ ($\nu_1\to\infty$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi (iv) sebagai cerminan (iii) lewat sifat resiprokal $1/F_{\nu_1,\nu_2}=F_{\nu_2,\nu_1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\nu_1=1, \nu_2\to\infty$, $\lim F_{0{,}95;\,1,\nu_2}=\chi^2_{0{,}95;\,1}=3{,}8415=(1{,}9600)^2$. Latihan: susun tabel verifikasi numerik lima titik dari ketiga limit tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan sebaran eksponensial, Weibull, atau gamma umum di luar kasus $\chi^2_\nu=\text{Gamma}(\nu/2,2)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh Bab 2 sampai Bab 8 menjadi satu peta konsep terpadu sebelum masuk ke pembacaan tabel di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor $\nu_1$ atau $\nu_2$ saat menggunakan limit $F$ menuju $\chi^2$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan peran statistik t dan F melalui satu peubah normal ganda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu vektor sampel normal tunggal melahirkan tiga besaran uji yang berbeda fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih di antara $t$, $\chi^2$, dan $F$ berdasarkan besaran populasi target ($\mu$, $\sigma^2$, atau $\sigma_1^2/\sigma_2^2$) [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sasaran parameter lokasi $\mu$ memakai $t$</li>
    <li>Sasaran parameter skala tunggal $\sigma^2$ memakai $\chi^2$</li>
    <li>Sasaran perbandingan dua skala $\sigma_1^2/\sigma_2^2$ memakai $F$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan pivotal normal: $T=(\bar{X}-\mu)/(S/\sqrt{n})\sim t_{n-1}$, $V=(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$, $W=(S_1^2/\sigma_1^2)/(S_2^2/\sigma_2^2)\sim F_{n_1-1,n_2-1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah parameter sasaran berbentuk selisih lokasi, kuadrat simpangan baku tunggal, atau rasio dua kuadrat simpangan baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang insinyur ingin mengecek rata-rata diameter poros ia memilih $t$; untuk batas toleransi varians ia memilih $\chi^2$; untuk membandingkan konsistensi dua mesin bubut ia memilih $F$. Latihan: identifikasi sebaran uji bagi tiga kasus kualitas pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji pemilihan sebaran uji pivotal; prosedur pengujian hipotesis formal ada di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju Bab 15 (soal cerita pemilihan sebaran uji).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan statistik $t$ untuk membandingkan keragaman dua kelompok hanya karena jumlah kelompoknya dua.</p>
  </details>
  <details>
  <summary><h3>E. Kesetaraan nilai p antara uji dua arah t dan F satu arah</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara analitis bahwa nilai-$p$ dua sisi dari $|t_{\text{hit}}|$ identik dengan nilai-$p$ ekor kanan dari $F_{\text{hit}}=t_{\text{hit}}^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keluaran perangkat lunak regresi yang melaporkan keduanya sekaligus [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi $p_t = 2\cdot P(T\ge |t_{\text{hit}}|)$</li>
    <li>Fungsi $p_F = P(F_{1,\nu}\ge t_{\text{hit}}^2)$</li>
    <li>Identitas numerik penuh $p_t = p_F$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan riil $t_0$ dan $\nu>0$, $P(|t_\nu|\ge |t_0|)=P(F_{1,\nu}\ge t_0^2)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t_0^2$ dari statistik $t$ pengamatan dan bandingkan dengan statistik $F$ yang memiliki $\nu_1=1$. Apabila keduanya tidak cocok pada keluaran program, ada kesalahan spesifikasi derajat kebebasan atau jumlah ekor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t_{\text{hit}}=-2{,}45$ dengan $\nu=18$ memberi $F_{\text{hit}}=6{,}0025$ pada $(1,18)$; keduanya menghasilkan nilai-$p=0{,}0247$. Latihan: periksa apakah $t_{\text{hit}}=1{,}80$ ($\nu=10$) memiliki nilai-$p$ dua sisi sama dengan $F_{1,10}=3{,}24$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk satu kendala linier ($\nu_1=1$).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali subbab 9A dalam konteks pembacaan keluaran komputasi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai-$p$ satu sisi dari $t$ dengan nilai-$p$ $F_{1,\nu}$ sehingga terdapat selisih faktor tepat dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>F. Transformasi ke sebaran Beta dari t dan F secara paralel</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan rumus CDF $t_\nu$ dan $F_{\nu_1,\nu_2}$ melalui satu struktur integral Beta tak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat $t^2=F_{1,\nu}$ secara langsung pada argumen fungsi Beta tak lengkap [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $\nu_1=1$ pada argumen $y=\frac{\nu_1 w}{\nu_2+\nu_1 w}$</li>
    <li>Hasil $1-y=\frac{\nu}{\nu+t^2}$ yang identik dengan subbab 3D</li>
    <li>Implikasi efisiensi pustaka numerik tunggal (seperti SciPy/R)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Melalui sifat simetri fungsi Beta tak lengkap $I_y(a,b)=1-I_{1-y}(b,a)$, kasus $\nu_1=1$ dan $w=t^2$ menghasilkan $P(T^2\le t^2)=I_{t^2/(\nu+t^2)}(1/2,\nu/2)=1-I_{\nu/(\nu+t^2)}(\nu/2,1/2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu fungsi inti $I_x(a,b)$ untuk mengevaluasi peluang baik $t_\nu$ maupun $F_{\nu_1,\nu_2}$ hanya dengan memetakan argumen $(x,a,b)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $t_4$ dengan $t=2$, $x=4/8=0{,}5$, sehingga $P(|T|\le 2)=1-I_{0{,}5}(2,0{,}5)=0{,}8839$. Latihan: verifikasi angka yang sama memakai $I_{0{,}5}(0{,}5,2)$ sebagai $F_{1,4}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail implementasi bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian aljabar tiga sebaran (Bab 1–9) dan membuka blok keterampilan operasional tabel (Bab 10–11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan argumen $(a,b)$ fungsi Beta tanpa mengganti $y$ menjadi $1-y$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Teknik Membaca Tabel Sebaran Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca membaca tabel cetak $t$, $\chi^2$, dan $F$ secara tepat tanpa tertukar antara luas ekor kiri, ekor kanan, maupun satu/dua sisi [S1][S4].</p>
  <details>
  <summary><h3>A. Konvensi header tabel: ekor kanan vs ekor kiri vs kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan pembaca mengidentifikasi definisi peluang di kepala setiap tabel sebelum mengambil angka kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi konvensi tabel menggunakan satu nilai patokan yang diketahui (misalnya $\nu=1$ atau $\nu=\infty$) [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan notasi $t_\alpha$ ($P(T>t_\alpha)=\alpha$) dengan kuantil $t_{1-\alpha}$ ($P(T\le t_{1-\alpha})=1-\alpha$)</li>
    <li>Header satu sisi versus dua sisi pada tabel $t$</li>
    <li>Header ekor atas pada tabel $\chi^2$ dan $F$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini memakai konvensi kuantil kumulatif $q_p$ yang memenuhi $P(X\le q_p)=p$, dan secara eksplisit menulis ekor kanan sebagai $q_{1-\alpha}$ sehingga $P(X>q_{1-\alpha})=\alpha$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum membaca baris target, uji satu sel acuan: untuk $\alpha=0{,}05$ satu sisi pada baris $\nu=\infty$ tabel $t$, nilai harus terbaca $1{,}645$ (bukan $1{,}960$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah tabel menampilkan angka $2{,}228$ pada baris $\nu=10$ dan kolom bertajuk $0{,}05$; artinya kolom itu adalah **dua sisi** ($0{,}025$ per ekor). Latihan: uji konvensi tabel $\chi^2$ dengan mengecek apakah sel $\nu=1,\alpha=0{,}05$ bernilai $3{,}841$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format keluaran perangkat lunak spreadsheet modern (dibahas pada Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pemeriksaan wajib sebelum menggunakan seluruh tabel pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil angka dari kolom bertajuk $0{,}05$ dua sisi lalu menggunakannya sebagai batas satu sisi.</p>
  </details>
  <details>
  <summary><h3>B. Membaca tabel sebaran t untuk peluang satu sisi dan dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan titik kritis simetris maupun searah pada berbagai derajat kebebasan $\nu$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi pertanyaan batas negatif, batas positif, dan selang tengah menjadi indeks kolom yang benar [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan nilai negatif $-t_{1-\alpha;\,\nu}$ dari simetri nol</li>
    <li>Pemecahan $\alpha$ menjadi $\alpha/2$ untuk selang dua sisi</li>
    <li>Menaksir rentang nilai-$p$ di antara dua kolom tetangga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri $t_\nu$ menjamin $P(T\lt -c)=P(T>c)$ dan $P(-c\le T\le c)=1-2P(T>c)$ untuk $c>0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menaksir nilai-$p$ dari nilai hitung $t_0=2{,}50$ pada $\nu=12$, apit $2{,}50$ di antara $t_{0{,}975;\,12}=2{,}179$ dan $t_{0{,}99;\,12}=2{,}681$, sehingga nilai-$p$ satu sisi berada di $(0{,}01;\,0{,}025)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=8$ dan $P(-c\le T\le c)=0{,}90$, cari $P(T>c)=0{,}05$ sehingga $c=1{,}860$. Latihan: tentukan batas bawah daerah 5% terkecil untuk $t_{15}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai nilai $\nu$ yang tersedia langsung; interpolasi dibahas pada Bab 10E.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat simetri Bab 3A dan konvensi header Bab 10A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus ketika mencari kuantil di bawah median $p\lt 0{,}50$ pada tabel $t$.</p>
  </details>
  <details>
  <summary><h3>C. Membaca tabel sebaran khi-kuadrat untuk kedua ekor</h3></summary>
  <p><strong>Catatan:</strong> Melatih pencarian nilai kritis kanan dan kiri secara terpisah tanpa memanfaatkan pencerminan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil pasangan $(\chi^2_{\alpha/2;\,\nu},\chi^2_{1-\alpha/2;\,\nu})$ untuk selang dua sisi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari ekor kanan pada kolom $1-\alpha/2$ (atau peluang atas $\alpha/2$)</li>
    <li>Mencari ekor kiri pada kolom $\alpha/2$ (atau peluang atas $1-\alpha/2$)</li>
    <li>Mengapa kedua angka selalu positif dan tidak berjarak sama dari $\nu$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang dua sisi $(1-\alpha)$ pada $\chi^2_\nu$ ditulis $[\chi^2_{\alpha/2;\,\nu},\,\chi^2_{1-\alpha/2;\,\nu}]$, memenuhi $P(\chi^2_{\alpha/2;\,\nu}\le V\le \chi^2_{1-\alpha/2;\,\nu})=1-\alpha$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi kolom peluang atas $0{,}975$ untuk batas kiri dan $0{,}025$ untuk batas kanan pada selang $95\%$. Periksa kewajaran: batas kiri selalu kurang dari $\nu$ dan batas kanan selalu lebih dari $\nu$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu=10$, selang tengah $95\%$ adalah $[3{,}247,\,20{,}483]$; jarak kiri dari $10$ adalah $6{,}753$, sedangkan jarak kanan adalah $10{,}483$. Latihan: temukan pasangan selang $90\%$ untuk $\nu=15$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kebaikan suai tabel kontingensi (Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan asimetri kurva dari Bab 6B untuk verifikasi kewajaran angka tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira batas kiri $\chi^2_{0{,}025;\,10}$ dapat dihitung sebagai $20 - 20{,}483$ (pencerminan di sekitar rata-rata).</p>
  </details>
  <details>
  <summary><h3>D. Membaca tabel F dua dimensi dan mencari ekor kiri lewat resiprokal</h3></summary>
  <p><strong>Catatan:</strong> Melatih navigasi baris $\nu_2$ dan kolom $\nu_1$ pada tabel $F$, termasuk pengambilan nilai ekor kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih lembar halaman tabel berdasarkan $\alpha$, membaca pasangan $(\nu_1,\nu_2)$ tanpa tertukar, dan menerapkan $1/F_{1-p;\,\nu_2,\nu_1}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap tingkat $\alpha$ biasanya menempati satu halaman tabel terpisah</li>
    <li>Kolom menyatakan $\nu_1$ (pembilang) dan baris menyatakan $\nu_2$ (penyebut)</li>
    <li>Penerapan sifat resiprokal untuk peluang ekor kiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel $F$ standar menyajikan nilai $F_{1-\alpha;\,\nu_1,\nu_2}$ untuk $\alpha\in\{0{,}10;\,0{,}05;\,0{,}025;\,0{,}01\}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menemukan $F_{0{,}95;\,4,12}$, buka halaman $\alpha=0{,}05$, geser ke kolom $\nu_1=4$, turun ke baris $\nu_2=12$. Untuk $F_{0{,}05;\,4,12}$, buka halaman sama lalu baca kolom $12$, baris $4$, kemudian hitung kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $F_{0{,}95;\,4,12}=3{,}259$, sedangkan $F_{0{,}95;\,12,4}=5{,}912$, sehingga $F_{0{,}05;\,4,12}=1/5{,}912=0{,}1691$. Latihan: cari selang tengah $95\%$ untuk $F_{6,10}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji navigasi tabel cetak klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teorema resiprokal subbab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kolom $\nu_2$ dan baris $\nu_1$ terbalik saat tabel yang dipakai memiliki $\nu_1$ yang besar.</p>
  </details>
  <details>
  <summary><h3>E. Interpolasi linier dan harmonik untuk derajat kebebasan tak tercantum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa interpolasi berdasarkan $1/\nu$ jauh lebih akurat daripada interpolasi linier langsung terhadap $\nu$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpolasi nilai kritis $t$, $\chi^2$, atau $F$ yang derajat kebebasannya melompat pada tabel cetak [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkungan nilai kritis terhadap $\nu$ yang tajam di $\nu$ kecil dan landai di $\nu$ besar</li>
    <li>Interpolasi harmonik memakai peubah $u=1/\nu$</li>
    <li>Aturan konservatif pembulatan ke $\nu$ lebih kecil jika tanpa interpolasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi harmonik antara $\nu_a\lt\nu\lt\nu_b$ memakai bobot $w=\frac{1/\nu - 1/\nu_a}{1/\nu_b - 1/\nu_a}$, sehingga $q(\nu)\approx q(\nu_a)+w[q(\nu_b)-q(\nu_a)]$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $\nu_a,\nu,\nu_b$ menjadi kebalikannya. Hitung bobot $w\in(0,1)$ lalu interpolasi linier antar-kuantil $q(\nu_a)$ dan $q(\nu_b)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $F_{0{,}95;\,3,45}$ antara $\nu_2=40$ ($2{,}839$) dan $\nu_2=60$ ($2{,}758$), bobot harmonik $w=(1/45-1/40)/(1/60-1/40)=1/3$, menghasilkan $2{,}812$ (nilai eksak $2{,}812$!). Bandingkan dengan linier biasa ($2{,}819$). Latihan: interpolasi $t_{0{,}975;\,45}$ antara $\nu=40$ dan $\nu=60$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk interpolasi satu arah pada tabel standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cara kerja tabel cetak dengan hampiran numerik presisi tinggi di Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan interpolasi linier biasa di antara $\nu=60$ dan $\nu=\infty$ (tidak dapat dilakukan karena $\infty$ bukan bilangan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel Referensi Kuantil t, Khi-Kuadrat, dan F</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan tata cara penyusunan tabel acuan cepat, sifat monotonisitas baris-kolom, serta angka patokan eksak untuk memeriksa cetakan tabel eksternal [S1][S4].</p>
  <details>
  <summary><h3>A. Nilai patokan tabel kuantil t Student dari nu=1 hingga tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan angka acuan terverifikasi untuk memeriksa ketepatan tabel cetak $t$ pada berbagai tingkat peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi akurasi tabel $t$ menggunakan titik uji eksak pada $\nu=1, 2, 5, 10, 30, \infty$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris $\nu=1$ (Cauchy): $t_{0{,}975}=12{,}706$ dan $t_{0{,}95}=6{,}314$</li>
    <li>Baris $\nu=10$ dan $\nu=30$ untuk tingkat $\alpha=0{,}10; 0{,}05; 0{,}01$ dua sisi</li>
    <li>Baris limit $\nu=\infty$: $1{,}645; 1{,}960; 2{,}576$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantil atas $t_{1-\alpha;\,\nu}$ menurun secara ketat terhadap bertambahnya $\nu$ untuk setiap $\alpha\lt 0{,}5$, dengan asimtot bawah $z_{1-\alpha}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sebuah tabel asing dengan mengecek tiga nilai: $t_{0{,}975;\,1}=12{,}706$, $t_{0{,}975;\,10}=2{,}228$, dan $t_{0{,}975;\,\infty}=1{,}960$. Periksa apakah tabel tersebut memenuhi kemonotonan menurun ke bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih dari $\nu=1$ ke $\nu=2$ ($12{,}706\to 4{,}303$) sebesar $8{,}403$, sedangkan dari $\nu=30$ ke $\infty$ ($2{,}042\to 1{,}960$) hanya $0{,}082$. Latihan: cek tiga buku teks statistik untuk mendeteksi selisih pembulatan desimal keempat.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan mencetak tabel penuh 100 baris; fokus pada struktur verifikasi dan angka patokan inti.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10B dan menjadi kontrol mutu bagi bab komputasi nilai kritis Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyadari kesalahan cetak satu digit pada tabel fotokopi karena tidak memeriksa kemonotonan menurun terhadap $\nu$.</p>
  </details>
  <details>
  <summary><h3>B. Struktur baris dan kolom tabel kuantil khi-kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pola kenaikan kuantil $\chi^2_{p;\,\nu}$ terhadap $\nu$ dan mengecek titik eksak untuk $\nu$ genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai tabel $\chi^2$ pada $\nu=1,2,4,10,20,30$ memakai hubungan eksak ke $Z$ dan Eksponensial [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris $\nu=1$: kuadrat kuantil normal baku $(z_{1-\alpha/2})^2$</li>
    <li>Baris $\nu=2$: rumus tertutup $-2\ln(1-p)$</li>
    <li>Pola kenaikan mendekati linier saat $\nu$ membesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\nu=2$, kuantil eksak adalah $\chi^2_{p;\,2}=-2\ln(1-p)$. Untuk $\nu=1$, $\chi^2_{p;\,1}=\left[\Phi^{-1}\!\left(\frac{1+p}{2}\right)\right]^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kedua rumus tersebut untuk menguji keabsahan tabel: pada $p=0{,}95$, $\chi^2_{0{,}95;\,1}=1{,}9600^2=3{,}8415$ dan $\chi^2_{0{,}95;\,2}=-2\ln(0{,}05)=5{,}9915$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $p=0{,}99$, $\chi^2_{0{,}99;\,2}=-2\ln(0{,}01)=9{,}2103$, dan $\chi^2_{0{,}99;\,1}=2{,}5758^2=6{,}6349$. Latihan: hitung kuantil eksak $p=0{,}05$ dan $p=0{,}90$ untuk $\nu=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa struktur tabel $\chi^2$ sentral.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat Bab 5A–5B dengan latihan pembacaan tabel Bab 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kuantil $p=0{,}50$ (median) pada tabel $\chi^2$ tepat sama dengan $\nu$, padahal nilainya selalu sedikit kurang dari $\nu$.</p>
  </details>
  <details>
  <summary><h3>C. Struktur kisi dua arah tabel F dan sifat monotonisitas indeks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan nilai kritis $F_{1-\alpha;\,\nu_1,\nu_2}$ saat salah satu atau kedua indeks digeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi arah perubahan nilai kritis $F$ terhadap perubahan $\nu_1$ maupun $\nu_2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemonotonan ketat menurun terhadap $\nu_2$ untuk $\alpha\le 0{,}10$ (ekor kanan)</li>
    <li>Perilaku terhadap $\nu_1$ menuju batas $\chi^2$ / $\nu_1$ saat $\nu_2$ besar</li>
    <li>Nilai batas sudut kanan-bawah $(\infty,\infty)=1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekor kanan ($p\ge 0{,}90$), nilai $F_{p;\,\nu_1,\nu_2}$ turun menuju $1$ seiring $(\nu_1,\nu_2)\to(\infty,\infty)$. Batas baris bawah $\nu_2=\infty$ adalah $\chi^2_{p;\,\nu_1}/\nu_1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sudut tabel halaman $\alpha=0{,}05$: di $(\nu_1=1,\nu_2=1)$ nilainya $161{,}45$; di $(\infty,1)$ nilainya $254{,}31$; di $(1,\infty)$ nilainya $3{,}84$; di $(\infty,\infty)$ nilainya $1{,}00$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhatikan bahwa untuk $\nu_2=1$, $F_{0{,}95;\,\nu_1,1}$ justru **naik** seiring $\nu_1$ membesar ($161{,}45\to 199{,}50\to 254{,}31$), sedangkan untuk $\nu_2=30$ nilainya **turun** ($4{,}17\to 3{,}32\to 1{,}84$). Latihan: jelaskan mengapa arah perubahan bergantung pada $\nu_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji struktur kisi ekor atas standar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan navigasi tabel Bab 10D dan memeriksa ketepatan interpolasi Bab 10E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan nilai kritis $F$ selalu menurun setiap kali $\nu_1$ bertambah besar, tanpa memperhatikan kecilnya $\nu_2$.</p>
  </details>
  <details>
  <summary><h3>D. Ketelitian pembulatan dan perambatan galat pada tabel cetak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak pemotongan desimal tabel terhadap keputusan batas ambang dan selang kepercayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi seberapa besar selisih dua atau tiga angka di belakang koma memengaruhi batas keputusan [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pembulatan 3 desimal versus 4 desimal pada $\alpha=0{,}05$</li>
    <li>Dampak pembulatan besar pada $F$ ketika $\nu_2$ kecil ($\nu_2\le 3$)</li>
    <li>Kapan harus beralih ke evaluasi perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif kuantil $e_r = |q_{\text{tabel}} - q_{\text{eksak}}| / q_{\text{eksak}}$. Pada ekor kanan $\alpha\le 0{,}001$, galat pembulatan kecil pada statistik dapat menggeser nilai-$p$ secara proporsional tajam [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan: pertahankan minimal 4 angka signifikan selama perhitungan antara, dan lakukan pembulatan akhir hanya saat melaporkan hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membulatkan $t_{0{,}975;\,10}=2{,}2281$ menjadi $2{,}23$ menggeser batas selang dengan galat relatif hanya $0{,}085\%$, namun membulatkan $F_{0{,}95;\,1,1}=161{,}4476$ menjadi $161$ menggeser $0{,}28\%$. Latihan: hitung selisih batas bawah selang $F_{0{,}05;\,5,8}$ bila penyebut dibulatkan ke 2 vs 4 desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis galat floating-point IEEE 754 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi Bab 12 (kesalahan umum) dan Bab 16 (menaksir nilai kritis numerik).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan statistik sampel dan nilai kritis di tengah perhitungan bertahap sehingga galat menumpuk di hasil akhir.</p>
  </details>
  <details>
  <summary><h3>E. Desain tabel ringkas lintas distribusi untuk referensi cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip penyusunan satu lembar rangkuman nilai kritis yang menyatukan $Z$, $t$, $\chi^2$, dan $F_{1,\nu}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kartu referensi satu halaman tanpa redundansi dengan memanfaatkan identitas $t^2=F_{1,\nu}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan baris $t_{\nu}$ dan $\sqrt{F_{1,\nu}}$</li>
    <li>Penyelarasan tingkat signifikansi dua sisi $t$ terhadap satu sisi kanan $F$ dan $\chi^2$</li>
    <li>Penandaan kolom untuk batas kiri $\chi^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu lembar rangkuman efisiensi tinggi mengaitkan kolom $\alpha_{\text{2-sisi}}$ bagi $t_\nu$, $\alpha_{\text{atas}}$ bagi $F_{1,\nu}=t_\nu^2$, serta $\chi^2_{\alpha/2;\,\nu}$ dan $\chi^2_{1-\alpha/2;\,\nu}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup cetak kolom $t_{0{,}975;\,\nu}$ dan beri catatan kaki bahwa kuadratnya langsung menjadi $F_{0{,}95;\,1,\nu}$. Tambahkan kolom $\chi^2_{0{,}025}$ dan $\chi^2_{0{,}975}$ untuk melengkapi kebutuhan varians.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada baris $\nu=20$, tercantum $t_{0{,}975}=2{,}086$, sehingga $F_{0{,}95;\,1,20}=2{,}086^2=4{,}351$ tanpa perlu membuka lembar tabel $F$. Latihan: lengkapi baris $\nu=5, 12, 25$ untuk kartu referensi pribadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk efisiensi $\nu_1=1$ pada keluarga $F$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan keterampilan tabel Bab 10–11 dengan relasi aljabar Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan perbedaan makna satu sisi dan dua sisi di header kartu referensi sehingga membingungkan pengguna berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Diagnosis Kesalahan Umum pada Sebaran Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan konseptual dan komputasional yang paling sering muncul dalam pemakaian $t$, $\chi^2$, dan $F$, lengkap dengan uji deteksi cepat [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Salah memilih antara sebaran t dan normal baku pada sampel kecil</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan konsekuensi penggunaan $Z$ ketika varians populasi sebenarnya diduga dari sampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa besar tingkat galat tipe I sebenarnya ketika $z_{0{,}975}=1{,}96$ dipakai menggantikan $t_{0{,}975;\,n-1}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara $\sigma$ diketahui versus $S$ terhitung dari data</li>
    <li>Mengapa nilai $P(|T_{n-1}|>1{,}96)$ selalu melampaui $0{,}05$</li>
    <li>Pengaruh paling parah pada $n\lt 15$ dan $\alpha$ kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat penolakan aktual ketika $z_{1-\alpha/2}$ dipakai secara keliru adalah $\alpha_{\text{aktual}}=P(|t_{n-1}|>z_{1-\alpha/2})>\alpha$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji kewajaran: setiap kali angka simpangan baku berasal dari data sampel yang sama, jangan pernah memakai $Z$ pada sampel kecil meskipun grafik datanya tampak menyerupai lonceng.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=5$ ($\nu=4$), memakai ambang $\pm 1{,}96$ menghasilkan $\alpha_{\text{aktual}}=P(|t_4|>1{,}96)=0{,}1215$ (lebih dari dua kali lipat target $0{,}05$!). Latihan: hitung $\alpha_{\text{aktual}}$ untuk $n=10$ dan $n=30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengevaluasi kesalahan pemilihan sebaran; bukan pembahasan lengkap kontrol kesalahan tipe I.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbandingan ekor Bab 3C dengan praktik pelaporan akurat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa ukuran sampel $n=10$ sudah boleh memakai tabel $Z$ karena "distribusinya normal".</p>
  </details>
  <details>
  <summary><h3>B. Kekeliruan penerapan derajat kebebasan pada berbagai desain</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan kesalahan klasik seperti memakai $n$ alih-alih $n-1$, atau $2n-2$ untuk data berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit rumus derajat kebebasan berdasarkan jumlah parameter yang diduga dari data [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan $\nu=n$ (rata-rata diketahui) vs $\nu=n-1$ (rata-rata diduga)</li>
    <li>Perbedaan $\nu=n-1$ (berpasangan) vs $\nu=n_1+n_2-2$ (dua sampel bebas)</li>
    <li>Kekeliruan mengganti $\nu_{\text{WS}}$ dengan $n_1+n_2-2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan audit: setiap satu parameter lokasi populasi yang diganti oleh estimator sampel mengurangi derajat kebebasan sebanyak $1$ satuan [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan tiga hal: (1) apakah $\mu$ diketahui atau diduga? (2) apakah data berpasangan? (3) apakah varians dua kelompok diasumsikan sama?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua kelompok masing-masing $n=10$ subjek yang sama (sebelum vs sesudah) memiliki $\nu=9$, bukan $18$. Latihan: identifikasi galat derajat kebebasan dalam empat skenario penelitian laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup statistik satu/dua sampel dasar (bukan model campuran atau desain tersarang).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman Bab 4 melalui contoh tandingan langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap banyaknya angka mentah dalam tabel data sama dengan banyaknya pengamatan independen.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan perlakuan simetri pada sebaran khi-kuadrat dan F</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kebiasaan keliru memindahkan logika simetri kurva lonceng ke dua sebaran miring kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi setiap upaya penggunaan tanda negatif atau pencerminan rata-rata pada $\chi^2$ dan $F$ [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dukungan ketat positif $(0,\infty)$ untuk $\chi^2$ dan $F$</li>
    <li>Kesalahan mencari $\chi^2_{0{,}05}$ sebagai $-\chi^2_{0{,}95}$</li>
    <li>Kesalahan mencari $F_{0{,}05;\,\nu_1,\nu_2}$ sebagai $1/F_{0{,}95;\,\nu_1,\nu_2}$ tanpa menukar indeks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peubah positif miring kanan: $q_p>0$ untuk semua $p\in(0,1)$, dan $q_{1-p}-\mu \neq \mu-q_p$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan uji tanda dan kewajaran: (1) tolak setiap batas kritis $\chi^2$ atau $F$ bernilai negatif; (2) periksa apakah batas kiri berada di bawah rata-rata dan batas kanan di atas rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung $F_{0{,}05;\,3,10}$ dengan $1/F_{0{,}95;\,3,10}=1/3{,}708=0{,}270$ keliru; nilai benarnya adalah $1/F_{0{,}95;\,10,3}=1/8{,}786=0{,}114$. Latihan: tunjukkan besaran galat pada pasangan $(2,20)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji non-parametrik sebagai pengganti bila data asal sangat miring.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan antitesis langsung dari sifat Bab 6B dan Bab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan pencerminan tabel $t$ (yang bernilai negatif di kiri) dengan aturan kebalikan tabel $F$.</p>
  </details>
  <details>
  <summary><h3>D. Salah mengabaikan pelanggaran asumsi normalitas dan kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mana di antara $t$, $\chi^2$, dan $F$ yang paling rapuh ketika populasi asal berekor tebal atau miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ketahanan relatif (robustness) statistik $t$ terhadap kerapuhan ekstrem $\chi^2$ dan $F$ untuk varians [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketahanan relatif $t$ pada sampel sedang-besar akibat TLP</li>
    <li>Kerapuhan parah $(n-1)S^2/\sigma^2$ dan $S_1^2/S_2^2$ terhadap kurtosis populasi $\kappa\neq 3$</li>
    <li>Dampak autokorelasi pengamatan terhadap pelanggaran kebebasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Varians asimtotik dari $\sqrt{n}(S^2-\sigma^2)$ adalah $\sigma^4(\kappa-1)$, bukan $2\sigma^4$. Ketika $\kappa>3$ (ekor tebal), sebaran eksak $\chi^2$ dan $F$ meleset jauh berapa pun besarnya $n$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa histogram, Q-Q plot, dan pencilan sebelum mempercayai nilai kritis $\chi^2$ dan $F$ untuk varians.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila data berasal dari distribusi $t_5$ (kurtosis total $9$), varians aktual $S^2$ menjadi empat kali lipat dari prediksi $\chi^2$, sehingga peluang penolakan palsu melonjak drastis. Latihan: bandingkan dampak pencilan tunggal terhadap $t$ versus $F$ rasio varians.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji robust varians seperti Brown-Forsythe secara mendalam (milik Buku 25).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat asumsi Bab 1C dengan keterbatasan praktis di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Beranggapan ukuran sampel besar ($n=100$) selalu membuat statistik rasio varians $F$ aman terhadap ketidaknormalan populasi.</p>
  </details>
  <details>
  <summary><h3>E. Kekeliruan membedakan nilai kritis dari statistik hitung dan nilai p</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kebingungan terminologi antara ambang batas distribusi tetap ($q_{1-\alpha}$) dan realisasi sampel acak ($T_{\text{hit}}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan posisi relatif nilai hitung dan nilai kritis pada kurva serta arah ketaksamaan nilai-$p$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai kritis ditentukan sebelum melihat data (fungsi dari $\alpha$ dan $\nu$)</li>
    <li>Statistik hitung adalah angka hasil substitusi sampel</li>
    <li>Arah perbandingan: $|t_{\text{hit}}|>t_{\text{kritis}} \iff p\lt\alpha$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi nilai-$p$ ekor kanan: $p=P(X\ge x_{\text{hit}})$ dengan $X$ mengikuti distribusi uji di bawah hipotesis nol [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan kurva densitas, beri tanda titik kritis di sumbu mendatar sesuai $\alpha$, lalu tempatkan nilai hitung. Bandingkan luas ekor kanan dari nilai hitung terhadap $\alpha$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $t_{0{,}95;\,14}=1{,}761$ dan $t_{\text{hit}}=2{,}10$, maka $p=P(t_{14}\ge 2{,}10)=0{,}027\lt 0{,}05$. Latihan: koreksi pernyataan keliru "karena $t_{\text{hit}}=2{,}10\gt 0{,}05$ maka hasilnya signifikan".</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengklarifikasi konsep distribusi uji dan nilai-$p$; tidak menggantikan diskusi filosofis inferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok diagnosis kesalahan dan menyiapkan latihan komputasi intensif di Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai statistik hitung $t_{\text{hit}}$ langsung terhadap angka $\alpha=0{,}05$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Sebaran t</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian soal bertingkat sebaran $t$, mulai dari evaluasi peluang dan kuantil hingga transformasi aljabar dan verifikasi sifat momen [S1][S4].</p>
  <details>
  <summary><h3>A. Latihan penentuan kuantil dan peluang ekor sebaran t</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran mengonversi luas ekor kanan, kiri, dan selang tengah menjadi nilai kritis $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal peluang dan kuantil dengan berbagai kombinasi $\nu$ dan $\alpha$ tanpa kebingungan arah [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal peluang satu sisi atas dan satu sisi bawah</li>
    <li>Soal penentuan batas simetris untuk cakupan $90\%, 95\%, 99\%$</li>
    <li>Soal pembatasan rentang nilai-$p$ dari nilai hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi standar latihan: $P(t_\nu\le q_p)=p$ dan $c=t_{1-\alpha/2;\,\nu}$ memenuhi $P(|t_\nu|\le c)=1-\alpha$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sketsa kurva simetris terlebih dahulu, arsir daerah peluang yang ditanyakan, lalu tentukan apakah angka akhir bernilai positif atau negatif berdasarkan posisinya terhadap nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: cari $c$ agar $P(t_9\le c)=0{,}025$. Karena $0{,}025\lt 0{,}5$, $c=-t_{0{,}975;\,9}=-2{,}262$. Latihan: (1) cari $P(t_{12}\lt -1{,}782)$; (2) tentukan $a$ sehingga $P(-a\le t_{18}\le a)=0{,}98$; (3) apit nilai-$p$ dua sisi bagi $t_{\text{hit}}=-2{,}60$ pada $\nu=15$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan dan kalkulasi sebaran; bukan narasi desain penelitian lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan Bab 10B dan sifat simetri Bab 3A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif saat membaca peluang kumulatif di bawah $0{,}50$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan verifikasi momen dan perbandingan ekor t terhadap normal</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan eksak varians, kurtosis berlebih, dan perbandingan peluang ekor terhadap $N(0,1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung parameter bentuk $t_\nu$ dan memprediksi kapan momen tertentu menjadi tak hingga [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $\text{Var}(T)=\nu/(\nu-2)$ untuk $\nu=3,6,12,30$</li>
    <li>Evaluasi kurtosis berlebih $6/(\nu-4)$ untuk $\nu=5,8,20$</li>
    <li>Rasio peluang ekor $P(T>3)/P(Z>3)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus acuan: $\mu_2=\nu/(\nu-2)$ ($\nu>2$) dan $\kappa_{\text{ex}}=6/(\nu-4)$ ($\nu>4$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat eksistensi $\nu>k$ terlebih dahulu sebelum memasukkan angka $\nu$ ke dalam rumus momen ke-$k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: bandingkan $\text{Var}(t_4)=4/2=2{,}0$ dengan $\text{Var}(Z)=1{,}0$; simpangan baku $t_4$ sebesar $\sqrt{2}=1{,}414$. Latihan: hitung nilai $\nu$ agar varians $t_\nu$ tepat $1{,}05$, lalu hitung kurtosis berlebihnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan perhitungan momen berbasis fungsi Bessel.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman analitis Bab 3B–3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti $\nu=4$ ke dalam rumus kurtosis berlebih sehingga terjadi pembagian nol.</p>
  </details>
  <details>
  <summary><h3>C. Latihan konstruksi statistik t dari peubah acak bebas</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan mengenali struktur $Z/\sqrt{V/\nu}$ tersembunyi dalam kombinasi peubah normal baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan faktor pengali konstanta yang tepat agar sebuah rasio menjadi tepat berdistribusi $t_\nu$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi pembilang agar bervarians tepat $1$</li>
    <li>Normalisasi penyebut agar memuat jumlah kuadrat normal baku bebas</li>
    <li>Penentuan konstanta $c$ pada $c\cdot R\sim t_\nu$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X\sim N(0,\sigma_x^2)$ independen dari $Y_i\stackrel{\text{i.i.d.}}{\sim}N(0,\sigma_y^2)$, maka $\frac{X/\sigma_x}{\sqrt{(\sum_{i=1}^k Y_i^2/\sigma_y^2)/k}}\sim t_k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah setiap peubah acak ke bentuk $Z$ baku, pastikan tidak ada peubah yang muncul baik di pembilang maupun penyebut, lalu kumpulkan seluruh konstanta skalar ke depan rasio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: tentukan $c$ agar $c\cdot (Z_1+Z_2)/\sqrt{Z_3^2+Z_4^2+Z_5^2}\sim t_3$. Karena $Z_1+Z_2\sim N(0,2)$, faktor pembilang adalah $1/\sqrt{2}$, dan penyebut butuh $1/\sqrt{3}$; maka $c=\sqrt{3/2}$. Latihan: kerjakan soal serupa untuk $(Z_1-2Z_2)/\sqrt{Z_3^2+Z_4^2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kombinasi linier peubah normal baku bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan definisi kanonik Bab 2C secara langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan varians pembilang ketika dua peubah normal baku dijumlahkan atau dikalikan konstanta.</p>
  </details>
  <details>
  <summary><h3>D. Latihan perhitungan statistik t pada sampel tunggal dan berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengerjaan utuh dari data mentah kecil hingga penetapan posisi relatif $t_{\text{hit}}$ terhadap kuantil kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{x}$, $s$, derajat kebebasan, dan posisi nilai kritis untuk satu sampel maupun pasangan [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengolahan data mentah berukuran $n=5$ hingga $n=8$</li>
    <li>Reduksi pasangan $(x_i,y_i)$ menjadi $d_i=x_i-y_i$</li>
    <li>Interpretasi rentang nilai-$p$ tanpa perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan rumus stabil $s^2=\frac{1}{n-1}\sum_{i=1}^n (x_i-\bar{x})^2$ dan $t_{\text{hit}}=(\bar{x}-\mu_0)/(s/\sqrt{n})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata dahulu, kurangkan tiap nilai dari rata-rata, kuadratkan selisihnya, bagi dengan $n-1$, ambil akar untuk $s$, lalu evaluasi $t_{\text{hit}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: data 50,2; 50,4; 49,9; 50,3; 49,7 mm terhadap $\mu_0=50{,}0$ memberi $\bar{x}=50{,}10$, $s=0{,}2915$, $t_{\text{hit}}=0{,}10/(0{,}2915/\sqrt{5})=0{,}767$ ($\nu=4$, di bawah $t_{0{,}975;\,4}=2{,}776$). Latihan: selesaikan 6 pasang data waktu reaksi sebelum dan sesudah pelatihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai pembandingan statistik dengan sebaran $t$; tidak merumuskan narasi kesimpulan kebijakan uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4B dengan alur komputasi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah kuadrat simpangan dengan $n$ bukan $n-1$ pada langkah perhitungan $s$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan kasus t dengan derajat kebebasan Welch-Satterthwaite</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan $\nu_{\text{WS}}$ dan pembandingan hasilnya terhadap $\nu_{\text{pooled}}=n_1+n_2-2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kapan varians tidak sama memangkas derajat kebebasan secara drastis [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $w_1=s_1^2/n_1$ dan $w_2=s_2^2/n_2$</li>
    <li>Substitusi ke rumus Welch-Satterthwaite</li>
    <li>Pembulatan konservatif ke bawah untuk tabel cetak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas teoretis: $\min(n_1-1,n_2-1)\le \nu_{\text{WS}}\le n_1+n_2-2$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah hasil $\nu_{\text{WS}}$ jatuh di dalam rentang batas teoretis tersebut; bila keluar dari rentang, pasti terdapat kesalahan aritmetika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $n_1=5, s_1^2=25$ ($w_1=5$) dan $n_2=21, s_2^2=4$ ($w_2=0{,}1905$) memberi $\nu_{\text{WS}}=(5{,}1905)^2/(25/4+0{,}0363/20)=4{,}31\approx 4$, turun jauh dari $24$. Latihan: hitung $\nu_{\text{WS}}$ bila $n_1=10, s_1^2=9$ dan $n_2=10, s_2^2=12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji mekanika komputasi $\nu_{\text{WS}}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan subbab 4D dalam bentuk soal angka nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan pembilang $(w_1+w_2)$ tanpa mengkuadratkannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terstruktur Sebaran Khi-Kuadrat dan F</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan kuantil dua ekor, sifat aditif, resiprokal, dan konstruksi rasio varians bagi $\chi^2$ dan $F$ [S1][S2].</p>
  <details>
  <summary><h3>A. Latihan penentuan batas kritis kiri dan kanan sebaran khi-kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengambilan pasangan kuantil tak simetris untuk selang varians maupun evaluasi peluang dua sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kolom $1-\alpha/2$ dan $\alpha/2$ dengan benar serta mengecek kewajarannya terhadap $\nu$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan selang tengah $90\%, 95\%, 99\%$ pada $\nu=5, 12, 24$</li>
    <li>Penggunaan rumus eksak $\nu=2$ sebagai pembanding</li>
    <li>Evaluasi peluang ekor kiri $P(\chi^2_\nu\le c)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan kuantil tengah $(1-\alpha)$: $L=\chi^2_{\alpha/2;\,\nu}$ dan $U=\chi^2_{1-\alpha/2;\,\nu}$ dengan $0\lt L\lt \nu\lt U$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga syarat kewajaran setelah membaca tabel: (1) $L>0$; (2) $L\lt\nu\lt U$; (3) $U-\nu > \nu-L$ (karena ekor kanan lebih panjang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: untuk $\nu=12$ dan cakupan $95\%$, $L=\chi^2_{0{,}025;\,12}=4{,}404$ dan $U=\chi^2_{0{,}975;\,12}=23{,}337$. Jarak kiri $=7{,}596$, jarak kanan $=11{,}337$. Latihan: susun selang tengah $99\%$ untuk $\nu=8$ dan $\nu=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada distribusi $\chi^2$ sentral.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6A–6B dan Bab 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $L$ dan $U$ sehingga menulis selang terbalik $[23{,}337;\,4{,}404]$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan sifat aditif dan peluang varians sampel normal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$ untuk menjawab soal batas keragaman sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi pertanyaan tentang $S^2$ atau $S$ menjadi peluang $\chi^2_{n-1}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengubahan $P(S^2>c)$ menjadi $P(\chi^2_{n-1}>(n-1)c/\sigma^2)$</li>
    <li>Penggabungan dua varians sampel bebas via sifat aditif</li>
    <li>Konversi batas simpangan baku $S$ dengan mengkuadratkan terlebih dahulu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $S_1^2,S_2^2$ bebas dengan $\sigma_1=\sigma_2=\sigma$: $\frac{(n_1-1)S_1^2+(n_2-1)S_2^2}{\sigma^2}\sim\chi^2_{n_1+n_2-2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati bila soal menyebut simpangan baku $S$ dan $\sigma$: kuadratkan keduanya sebelum membentuk statistik $\chi^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: pabrik memproduksi kawat dengan $\sigma=0{,}5$ mm. Untuk sampel $n=10$, tentukan $P(S>0{,}7)=P(S^2>0{,}49)=P(\chi^2_9>9\cdot 0{,}49/0{,}25)=P(\chi^2_9>17{,}64)\approx 0{,}040$. Latihan: hitung $c$ agar $P(S\le c\sigma)=0{,}90$ untuk $n=16$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kebaikan suai kategorik (Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 5C dan sifat aditif Bab 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan $S$ dan $\sigma$ saat melakukan substitusi ke $(n-1)S^2/\sigma^2$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan penerapan sifat resiprokal dan kuantil kiri sebaran F</h3></summary>
  <p><strong>Catatan:</strong> Melatih penukaran indeks $(\nu_1,\nu_2)$ secara akurat untuk menentukan batas bawah distribusi $F$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal selang tengah $F$ dua sisi tanpa kesalahan indeks [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan $F_{1-\alpha/2;\,\nu_1,\nu_2}$ secara langsung</li>
    <li>Pengambilan $F_{\alpha/2;\,\nu_1,\nu_2}=1/F_{1-\alpha/2;\,\nu_2,\nu_1}$</li>
    <li>Verifikasi dengan rumus tertutup untuk kasus $(\nu_1=2,\nu_2=2)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $W\sim F_{\nu_1,\nu_2}$, berlaku $P\left(\frac{1}{F_{1-\alpha/2;\,\nu_2,\nu_1}}\le W\le F_{1-\alpha/2;\,\nu_1,\nu_2}\right)=1-\alpha$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan kedua pasangan indeks secara terpisah di kertas kerja: $(\nu_1,\nu_2)$ untuk batas kanan dan $(\nu_2,\nu_1)$ untuk penyebut batas kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: untuk $F_{4,8}$ pada selang $90\%$, batas kanan $=F_{0{,}95;\,4,8}=3{,}838$. Untuk batas kiri, tukar indeks menjadi $(8,4)$: $F_{0{,}95;\,8,4}=6{,}041$, maka batas kiri $=1/6{,}041=0{,}1655$. Latihan: tentukan selang $95\%$ untuk $F_{5,12}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk distribusi $F$ sentral.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman Bab 8B dan Bab 10D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $F_{0{,}95;\,4,8}$ sebagai penyebut sehingga memperoleh $1/3{,}838=0{,}261$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan konstruksi dan pengenalan rasio F dari peubah normal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan statistik $F_{\nu_1,\nu_2}$ dari berbagai bentuk kuadrat peubah normal baku bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor skala konstanta agar rasio dua bentuk kuadrat mengikuti $F$ yang tepat [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan kebebasan antar-variabel pembilang dan penyebut</li>
    <li>Penghitungan jumlah suku kuadrat sebagai derajat kebebasan</li>
    <li>Penggabungan faktor skala $\nu_2/\nu_1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $U=\sum_{i=1}^{a} Z_i^2$ dan $V=\sum_{j=1}^{b} W_j^2$ saling bebas dari $N(0,1)$, maka $\frac{b}{a}\frac{U}{V}\sim F_{a,b}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan tiap komponen menjadi kuadrat $Z_i^2$ baku, hitung $a$ dan $b$, lalu kalikan rasio dengan $b/a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: untuk $Z_1,\dots,Z_5\stackrel{\text{i.i.d.}}{\sim}N(0,1)$, tentukan sebaran $\frac{3Z_1^2}{Z_2^2+Z_3^2+Z_4^2}$. Pembilang memuat $a=1$, penyebut $b=3$, faktor $=3/1=3$, sehingga sebarannya tepat $F_{1,3}$. Latihan: tentukan sebaran $\frac{4(Z_1^2+Z_2^2)}{Z_3^2+\dots+Z_6^2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup bentuk kuadrat diagonal (bukan korelasi silang).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 7B melalui latihan identifikasi struktural.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut rasio $Z_1^2/(Z_2^2+Z_3^2)$ berdistribusi $F_{1,2}$ tanpa mengalikan faktor $2$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan konversi lintas t, chi-kuadrat, dan F melalui identitas eksak</h3></summary>
  <p><strong>Catatan:</strong> Melatih perpindahan lancar antar tiga tabel berbeda menggunakan $t^2=F_{1,\nu}$ dan $\chi^2_1=Z^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi celah nilai kritis satu tabel yang hilang memakai tabel keluarga lainnya [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari $F_{0{,}95;\,1,16}$ dari $t_{0{,}975;\,16}$</li>
    <li>Mencari $\chi^2_{0{,}95;\,1}$ dari $z_{0{,}975}$</li>
    <li>Mencari batas atas $F_{0{,}95;\,3,\infty}$ dari $\chi^2_{0{,}95;\,3}/3$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas kerja: $t_{1-\alpha/2;\,\nu}^2=F_{1-\alpha;\,1,\nu}$, $z_{1-\alpha/2}^2=\chi^2_{1-\alpha;\,1}$, dan $F_{1-\alpha;\,\nu_1,\infty}=\chi^2_{1-\alpha;\,\nu_1}/\nu_1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan alur segitiga konversi: $Z\leftrightarrow\chi^2_1$, $t_\nu\leftrightarrow F_{1,\nu}$, dan $F_{\nu_1,\infty}\leftrightarrow\chi^2_{\nu_1}/\nu_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: hitung $F_{0{,}99;\,1,\infty}$ dari tabel $Z$: $z_{0{,}995}=2{,}5758$, sehingga $F_{0{,}99;\,1,\infty}=2{,}5758^2=6{,}6349$. Latihan: hitung $F_{0{,}90;\,5,\infty}$ dari $\chi^2_{0{,}90;\,5}$ dan bandingkan dengan nilai $F_{0{,}90;\,5,120}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk $\nu_1\ge 2$ bila mengaitkan dengan $t$.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh teorema Bab 9 dalam latihan operasional terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $\chi^2_{0{,}95;\,\nu_1}$ dengan $\nu_1$ saat mencari baris $\nu_2=\infty$ pada tabel $F$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal Cerita dan Pemilihan Sebaran Uji yang Tepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penalaran kontekstual untuk memetakan persoalan nyata ke sebaran uji yang sesuai ($Z$, $t$, $\chi^2$, atau $F$) beserta parameter derajat kebebasannya [S1][S4].</p>
  <details>
  <summary><h3>A. Kerangka keputusan empat cabang: Z, t, khi-kuadrat, dan F</h3></summary>
  <p><strong>Catatan:</strong> Menyusun diagram alir pertanyaan diagnostik berdasarkan parameter target dan status informasi varians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sebaran uji yang benar hanya dalam tiga langkah tanya-jawab struktural [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: tentukan parameter target ($\mu$, $\sigma^2$, atau $\sigma_1^2/\sigma_2^2$)</li>
    <li>Langkah 2: periksa apakah $\sigma$ diketahui (untuk target $\mu$)</li>
    <li>Langkah 3: periksa apakah sampel tunggal, berpasangan, atau dua sampel bebas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan kanonik: $\mu$ ($\sigma$ diketahui) $\to Z$; $\mu$ ($\sigma$ diduga) $\to t$; $\sigma^2$ tunggal $\to\chi^2$; $\sigma_1^2/\sigma_2^2$ dua populasi bebas $\to F$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa tiga langkah sebelum menulis satu rumus pun. Selalu verifikasi asumsi normalitas data asal sebagai syarat eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: "insinyur ingin memeriksa apakah ketebalan rata-rata pelat baja memenuhi target 2,0 mm dari 9 sampel tanpa tahu simpangan baku mesin" $\implies$ parameter $\mu$, $\sigma$ diduga $\implies$ $t_8$. Latihan: klasifikasikan lima deskripsi masalah kualitas manufaktur.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji sebaran uji parametrik berbasis normal; tidak mencakup proporsi atau tabel kontingensi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum pemilihan sebaran dari Bab 9D menjadi alur keputusan aplikatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $\chi^2$ hanya karena soal menyebut kata "kuadrat" tanpa melihat apakah parameter targetnya benar varians tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus manufaktur dan kendali toleransi varians</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis soal cerita yang memfokuskan perhatian pada konsistensi proses (varians) dibandingkan rata-rata proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan masalah pergeseran rata-rata dari masalah pelebaran sebaran proses [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi batas atas varians mesin pengisian cairan</li>
    <li>Pemilihan $\chi^2_{n-1}$ untuk satu mesin</li>
    <li>Pemilihan $F_{n_1-1,n_2-1}$ saat membandingkan konsistensi dua lini produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik tolok ukur: $V=(n-1)S^2/\sigma_0^2\sim\chi^2_{n-1}$ untuk satu lini; $W=S_1^2/S_2^2\sim F_{n_1-1,n_2-1}$ untuk dua lini dengan varians target sama [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca kata kunci soal: "presisi", "konsistensi", "keragaman", atau "simpangan baku" selalu mengarah ke $\chi^2$ (satu sampel) atau $F$ (dua sampel).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua lini pengemasan menghasilkan varians isi $s_1^2=1{,}8\text{ g}^2$ ($n_1=13$) dan $s_2^2=0{,}6\text{ g}^2$ ($n_2=16$). Gunakan $F_{12,15}=3{,}00$ dan bandingkan terhadap $F_{0{,}975;\,12,15}=2{,}963$. Latihan: ubah masalah menjadi evaluasi satu lini terhadap target $\sigma_0=0{,}8$ g.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peta kendali mutu $R$-chart atau $S$-chart jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 14B–14C ke konteks industri nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan statistik $t$ pada data dua lini produksi ketika yang dipertanyakan adalah kesamaan presisi, bukan rata-rata isi.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus laboratorium dan pengukuran berulang kecil</h3></summary>
  <p><strong>Catatan:</strong> Menangani persoalan sains berulang kecil ($n=4$ hingga $10$) yang menuntut kepekaan tinggi terhadap derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan desain independen dua kelompok dari desain berpasangan pada sampel kecil [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri pengukuran dua metode kimia pada bahan uji yang sama (berpasangan)</li>
    <li>Penggunaan $t_{n-1}$ pada selisih kadar $d_i$</li>
    <li>Perbandingan terhadap dua kelompok tikus percobaan terpisah ($t_{n_1+n_2-2}$ atau Welch)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemisahan: jika setiap baris pengamatan dari kelompok 1 terkait secara unik dengan satu baris dari kelompok 2, gunakan $D_i=X_i-Y_i$ dan $t_{n-1}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis diagram pasangan subjek sebelum menghitung rata-rata dan simpangan baku. Jangan mencampur varians dua kolom jika kedua kolom berasal dari subjek yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 7 sampel tanah diukur kadar pH-nya dengan elektroda lama dan elektroda baru $\implies$ berpasangan, $\nu=6$. Latihan: bedakan pemilihan sebaran antara uji obat pada 10 pasien yang sama versus 10 pasien obat A dan 10 pasien obat B.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengidentifikasi sebaran dan derajat kebebasan; tidak membahas desain blok lengkap acak.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pembedaan Bab 4B vs Bab 4C dalam konteks cerita.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketergantungan pasangan dan memakai derajat kebebasan $2n-2$ sehingga sebaran uji menjadi terlalu sempit.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus jebakan: kapan tidak boleh memakai t, khi-kuadrat, atau F</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skenario soal cerita di mana salah satu dari tiga sebaran normal tersebut menjadi tidak sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali data biner, data cacahan kecil, dan data berekor sangat berat sebagai batas penerapan buku ini [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data cacahan/proporsi biner bukan sampel normal kecil</li>
    <li>Distribusi sangat miring dengan pencilan ekstrem</li>
    <li>Pengamatan berderet waktu dengan autokorelasi tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat sah distribusi eksak: $X_1,\dots,X_n$ i.i.d. dari populasi kontinu yang mendekati normal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan tiga pertanyaan penapis: (1) apakah datanya kontinu? (2) apakah pengamatan saling bebas? (3) apakah terdapat pencilan masif atau kemiringan ekstrem?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur waktu tunggu layanan pelanggan ($n=8$) yang memiliki 7 nilai di sekitar 2 menit dan 1 nilai 45 menit melanggar normalitas parah sehingga $t_7$ dan $\chi^2_7$ tidak layak. Latihan: identifikasi alasan penolakan pemakaian $\chi^2$ pada 12 nilai indeks saham harian.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menunjukkan batas berlaku; metode pengganti (non-parametrik/bootstrap) berada di buku terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan peringatan Bab 12D ke dalam penalaran kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan perhitungan rasio varians $F$ pada data kategorik berskala ordinal 1–5.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi lintas kasus dengan satu dataset gabungan</h3></summary>
  <p><strong>Catatan:</strong> Mengajukan beberapa pertanyaan statistik berbeda terhadap satu kumpulan data yang sama untuk melatih ketajaman pemetaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak statistik $t$, $\chi^2$, dan $F$ secara benar dari satu set data percobaan dua kelompok [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan rata-rata kelompok 1 memakai $t_{n_1-1}$</li>
    <li>Pertanyaan toleransi simpangan baku kelompok 2 memakai $\chi^2_{n_2-1}$</li>
    <li>Pertanyaan perbandingan keragaman kedua kelompok memakai $F_{n_1-1,n_2-1}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu pasang sampel normal $(X_1,\dots,X_{n_1})$ dan $(Y_1,\dots,Y_{n_2})$ independen mendukung empat statistik pivotal berbeda sesuai pertanyaan riset [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap pertanyaan turunan, isolasi kembali variabel yang dipakai, parameter sasaran, dan derajat kebebasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari dataset baterai merek A ($n_1=10$) dan merek B ($n_2=12$), cek (a) rata-rata A $\to t_9$; (b) varians B $\to \chi^2_{11}$; (c) rasio varians A/B $\to F_{9,11}$; (d) selisih rata-rata A$-$B (varians sama) $\to t_{20}$. Latihan: susun keempat angka statistik hitung dari satu tabel data sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi pengujian jamak (multiple testing) atas empat pertanyaan sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis keterampilan praktis sebelum masuk ke komputasi nilai kritis Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu derajat kebebasan tunggal untuk menjawab seluruh pertanyaan terhadap dataset dua kelompok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir dan Menghitung Nilai Kritis secara Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode penaksiran nilai kritis ketika tabel tidak tersedia atau derajat kebebasan sangat besar, mulai dari rumus hampiran klasik hingga fungsi Beta tak lengkap [S1][S4].</p>
  <details>
  <summary><h3>A. Hampiran Cornish-Fisher orde awal untuk kuantil sebaran t</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan deret koreksi polinomial untuk mendekati $t_{p;\,\nu}$ dari kuantil normal baku $z_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t_{p;\,\nu}$ hingga ketelitian tiga angka desimal tanpa membuka tabel untuk $\nu\ge 10$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku koreksi orde $1/\nu$: $\frac{z_p^3+z_p}{4}$</li>
    <li>Suku koreksi orde $1/\nu^2$: $\frac{5z_p^5+16z_p^3+3z_p}{96}$</li>
    <li>Evaluasi galat terhadap nilai tabel eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi asimtotik kuantil $t$ (Cornish-Fisher): $t_{p;\,\nu}\approx z_p + \frac{z_p^3+z_p}{4\nu} + \frac{5z_p^5+16z_p^3+3z_p}{96\nu^2}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $z_p$ terlebih dahulu, lalu evaluasi suku pertama ($O(\nu^{-1})$). Tambahkan suku kedua ($O(\nu^{-2})$) bila $\nu$ berada di rentang $5\le\nu\le 15$ atau $p\ge 0{,}99$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\nu=10, p=0{,}975$ ($z_p=1{,}9600$), suku ke-0 $=1{,}9600$, suku ke-1 $=(7{,}5295+1{,}9600)/40=0{,}2372$, suku ke-2 $=0{,}0290$; jumlah $=2{,}2262$ (eksak $2{,}2281$, galat hanya $-0{,}0019$). Latihan: taksir $t_{0{,}95;\,20}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Divergen untuk $\nu$ sangat kecil ($\nu\le 3$) pada ekor ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti konvergensi Bab 3E dengan rumus kerja kuantitatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda minus di depan suku koreksi sehingga menghasilkan nilai kritis di bawah $z_p$.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma penaksiran kuantil khi-kuadrat dengan Wilson-Hilferty dan Fisher</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi dua rumus hampiran cepat $\chi^2_{p;\,\nu}$ yang populer untuk kalkulator saku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan mengevaluasi hampiran terbaik untuk $\nu\ge 5$ di kedua ekor [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampiran akar kuadrat Fisher: $\frac{1}{2}(z_p+\sqrt{2\nu-1})^2$</li>
    <li>Hampiran akar kubik Wilson-Hilferty: $\nu(1-\frac{2}{9\nu}+z_p\sqrt{\frac{2}{9\nu}})^3$</li>
    <li>Uji perbandingan galat pada ekor kiri $p=0{,}025$ dan kanan $p=0{,}975$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran Fisher (1922): $\chi^2_{p;\,\nu}\approx\frac{1}{2}(z_p+\sqrt{2\nu-1})^2$. Wilson-Hilferty (1931) jauh lebih unggul karena menekan kecondongan orde pertama menjadi nol [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Fisher hanya sebagai pengecekan kasar di kepala; pakai Wilson-Hilferty bila dibutuhkan ketepatan hingga dua desimal tanpa komputer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu=15, p=0{,}025$ ($z_p=-1{,}9600$), eksak $=6{,}262$. Fisher memberi $\frac{1}{2}(-1{,}96+\sqrt{29})^2=5{,}866$ (galat $-0{,}396$), sedangkan Wilson-Hilferty memberi $6{,}267$ (galat $+0{,}005$). Latihan: bandingkan keduanya untuk $\nu=40, p=0{,}99$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji rumus analitik tertutup tanpa iterasi akar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas subbab 6D–6E ke perbandingan lintas metode.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai kuadrat negatif ketika $z_p+\sqrt{2\nu-1}\lt 0$ pada $\nu$ kecil dan $p$ sangat kecil dengan rumus Fisher.</p>
  </details>
  <details>
  <summary><h3>C. Hampiran Paulson untuk kuantil sebaran F</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan generalisasi Wilson-Hilferty pada rasio dua peubah $\chi^2$ bebas untuk menaksir nilai kritis $F$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan transformasi akar kubik Paulson (1942) untuk sebaran $F_{\nu_1,\nu_2}$ pada nilai $\nu_2\ge 5$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ide transformasi rasio $(U/\nu_1)^{1/3}/(V/\nu_2)^{1/3}$ menuju normalitas</li>
    <li>Parameter $a=\frac{2}{9\nu_1}$ dan $b=\frac{2}{9\nu_2}$</li>
    <li>Solusi persamaan kuadrat untuk menaksir $F^{1/3}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $a=\frac{2}{9\nu_1}$ dan $b=\frac{2}{9\nu_2}$, peubah $u=\frac{(1-b)F^{1/3}-(1-a)}{\sqrt{bF^{2/3}+a}}\approx N(0,1)$ (Paulson, 1942) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencari $F_{p;\,\nu_1,\nu_2}$, selesaikan persamaan kuadrat dalam $y=F^{1/3}$: $[(1-b)^2-z_p^2 b]y^2 - 2(1-a)(1-b)y + [(1-a)^2-z_p^2 a]=0$, pilih akar yang konsisten dengan tanda $z_p$, lalu pangkatkan tiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $F_{0{,}95;\,5,10}$ ($a=0{,}04444, b=0{,}02222, z=1{,}6449$), diperoleh $y\approx 1{,}493$, sehingga $y^3=3{,}328$ (eksak $3{,}326$). Latihan: verifikasi rumus Paulson untuk $F_{0{,}95;\,10,20}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila penyebut persamaan kuadrat $(1-b)^2-z_p^2 b\le 0$ (terjadi saat $\nu_2$ amat kecil dan $z_p$ besar).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan transformasi Wilson-Hilferty (Bab 6E) ke dalam keluarga $F$ dua indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar kuadrat yang salah tanda pada persamaan kuadrat Paulson sehingga memperoleh kuantil kiri bukan kanan.</p>
  </details>
  <details>
  <summary><h3>D. Inversi numerik CDF dengan metode biseksi dan Newton-Raphson</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan bagaimana komputer modern mencari kuantil presisi mesin dari CDF berbasis fungsi Beta dan Gamma tak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan alur akar $F_X(q)-p=0$ menggunakan biseksi terjamin dan langkah Newton cepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunikan akar karena fungsi CDF kontinu dan monoton naik ketat</li>
    <li>Jaminan konvergensi biseksi pada selang $[a,b]$</li>
    <li>Percepatan kuadratik iterasi Newton $q_{k+1}=q_k-\frac{F(q_k)-p}{f(q_k)}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan target: $g(q)=F_X(q)-p=0$ dengan turunan $g'(q)=f_X(q)>0$ pada dukungan sebaran [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hampiran Cornish-Fisher/Wilson-Hilferty/Paulson sebagai tebakan awal $q_0$. Terapkan 3–5 iterasi Newton-Raphson (dibatasi selang aman) hingga $|F_X(q_k)-p|\lt 10^{-10}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $t_2$, $F(q)=\frac{1}{2}+\frac{q}{2\sqrt{2+q^2}}$ dengan $p=0{,}95$, tebakan awal $q_0=2{,}8$ menghasilkan konvergensi ke $2{,}9200$ dalam 3 langkah Newton. Latihan: tuliskan pseudokode biseksi untuk mencari $\chi^2_{0{,}95;\,4}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pecahan berlanjut tingkat rendah untuk mengevaluasi $I_x(a,b)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus CDF Bab 3D dan 7D dengan praktik komputasi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai langkah Newton tanpa penjagaan selang sehingga tebakan melonjak ke nilai negatif di luar dukungan $\chi^2$ atau $F$.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan praktis fungsi statistik di R, Python, dan spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Memetakan nama fungsi baku di tiga ekosistem perangkat lunak populer agar pembaca tidak tertukar antara ekor kiri dan kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pemanggilan fungsi CDF dan kuantil yang tepat untuk $t$, $\chi^2$, dan $F$ pada R, SciPy, serta Excel/Sheets [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi R: `pt/qt`, `pchisq/qchisq`, `pf/qf` (bawaan ekor kiri)</li>
    <li>Konvensi Python `scipy.stats`: `.cdf` / `.ppf` / `.sf` / `.isf`</li>
    <li>Konvensi spreadsheet: `T.DIST`, `T.INV.2T`, `CHISQ.DIST.RT`, `F.INV.RT`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan parameter ekor: R memakai `lower.tail=TRUE` secara bawaan; Excel/Sheets memiliki varian `.RT` (right-tail) dan `.2T` (two-tail) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu validasi satu panggilan fungsi terhadap nilai patokan Bab 11 sebelum memasukkannya ke skrip analisis produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencari $t_{0{,}975;\,10}=2{,}2281$: di R `qt(0.975, 10)`; di Python `stats.t.ppf(0.975, 10)`; di Sheets `=T.INV.2T(0.05, 10)`. Latihan: tulis perintah ekuivalen di ketiga alat untuk $F_{0{,}95;\,4,12}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan tutorial pemrograman penuh; hanya peta pemanggilan fungsi sebaran uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keterampilan praktis perhitungan manual dan beralih ke penggunaan alat modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh `0.025` ke dalam `T.INV.2T` sehingga memperoleh nilai kritis untuk $\alpha=0{,}0125$ per ekor.</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan akurasi silang antar metode manual, hampiran, dan komputer</h3></summary>
  <p><strong>Catatan:</strong> Merancang daftar uji validasi numerik untuk memastikan hasil hitungan bebas dari kesalahan rumus atau salah ketik argumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap galat input perangkat lunak menggunakan batas sederhana dan rumus hampiran cepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda dan dukungan</li>
    <li>Pemeriksaan terhadap batas asimtotik ($z_p$, $\nu$, atau $1$)</li>
    <li>Perbandingan cepat dengan Wilson-Hilferty atau Cornish-Fisher</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Protokol verifikasi tiga lapis: (1) validasi rentang (kewajaran); (2) validasi nilai patokan terdekat; (3) validasi identitas aljabar ($t^2=F_{1,\nu}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan evaluasi singkat menggunakan satu nilai yang sudah dihafal ($1{,}960$; $3{,}841$; $1{,}000$) tiap kali berpindah perangkat lunak atau tabel baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila skrip melaporkan $F_{0{,}95;\,1,20}=2{,}086$ (angka $t$, bukan $t^2$), uji identitas kuadrat langsung menangkap kekeliruan. Latihan: audit keluaran tabel 6 nilai kritis buatan yang sengaja diselipkan dua kesalahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian unit perangkat lunak formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 9, Bab 11, dan Bab 16 menjadi kebiasaan verifikasi analitis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai penuh angka keluaran perangkat lunak tanpa pernah memeriksa kewajaran orde besar dan derajat kebebasannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengaruh Ukuran Sampel terhadap Sebaran Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis dinamika perubahan bentuk, varians, dan sensitivitas ketiga sebaran uji seiring pertumbuhan ukuran sampel $n$ [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Laju penurunan perbedaan antara sebaran t dan normal baku</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seberapa cepat kuantil $t$ mendekati kuantil $Z$ pada berbagai tingkat signifikansi $\alpha$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa aturan praktis "$n\ge 30$" berlaku berbeda untuk $\alpha=0{,}05$ dibandingkan $\alpha=0{,}001$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih absolut dan relatif $|t_{1-\alpha/2;\,n-1}-z_{1-\alpha/2}|$</li>
    <li>Mengapa ekor lebih ekstrem membutuhkan $\nu$ jauh lebih besar</li>
    <li>Pemetaan titik transisi praktis untuk galat relatif $\lt 2\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif kuantil orde pertama mengikuti $\frac{t_{1-\alpha/2;\,\nu}-z_{1-\alpha/2}}{z_{1-\alpha/2}}\approx \frac{z_{1-\alpha/2}^2+1}{4\nu}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan target galat relatif $\varepsilon$ dan nilai $z$: selesaikan $\nu_{\text{min}}\approx \frac{z^2+1}{4\varepsilon}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk galat relatif $\varepsilon=0{,}02$: pada $\alpha=0{,}05$ ($z=1{,}96$), butuh $\nu\ge (3{,}84+1)/0{,}08\approx 61$; pada $\alpha=0{,}001$ ($z=3{,}29$), butuh $\nu\ge 148$. Latihan: hitung selisih relatif pada $\nu=29$ untuk $\alpha=0{,}10; 0{,}05; 0{,}01$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji galat kuantil distribusi; bukan toleransi pelanggaran normalitas populasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan deret Cornish-Fisher Bab 16A dengan konvergensi teoretis Bab 3E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan dogma kaku "$n\ge 30$ maka $t$ dan $Z$ identik" untuk tingkat signifikansi ekstrem seperti $p\lt 0{,}001$.</p>
  </details>
  <details>
  <summary><h3>B. Perubahan rasio ketajaman dan kecondongan sebaran khi-kuadrat terhadap n</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana penyusutan koefisien variasi $\sqrt{2/\nu}$ memusatkan distribusi $\chi^2_\nu/\nu$ di sekitar 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara kuantitatif bahwa distribusi rasio $S^2/\sigma^2$ makin menyempit dengan laju $1/\sqrt{n}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians $S^2/\sigma^2$ sebesar $2/(n-1)$</li>
    <li>Penurunan kecondongan $\sqrt{8/(n-1)}$</li>
    <li>Bandingkan lebar selang tengah $95\%$ pada $n=10, 30, 100$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah terstandar $R=S^2/\sigma^2=\chi^2_{n-1}/(n-1)$ memiliki $E[R]=1$ dan $\text{SD}(R)=\sqrt{2/(n-1)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas tengah $95\%$ dari $[\chi^2_{0{,}025;\,n-1}/(n-1),\,\chi^2_{0{,}975;\,n-1}/(n-1)]$ untuk menilai ketidakpastian estimasi varians.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=10$, selang $95\%$ untuk $S^2/\sigma^2$ adalah $[0{,}300;\,2{,}114]$ (rasio atas/bawah $=7{,}05$); pada $n=100$, menjadi $[0{,}742;\,1{,}296]$ (rasio $=1{,}75$). Latihan: cari $n$ minimum agar $\text{SD}(S^2/\sigma^2)\le 0{,}10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila populasi asal berdistribusi normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan momen Bab 6A ke implikasi ukuran sampel estimasi varians.</p>
  <h4>Kesalahan umum</h4>
  <p>Beranggapan sampel kecil $n=10$ sudah mampu mengestimasi varians populasi dengan ketelitian tinggi seperti mengestimasi rata-rata.</p>
  </details>
  <details>
  <summary><h3>C. Konvergensi rasio varians F saat ukuran sampel tidak seimbang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku $F_{n_1-1,n_2-1}$ ketika ukuran dua kelompok sama versus sangat timpang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa $n_2$ kecil lebih mendominasi pelebaran ekor kanan $F$ dibandingkan $n_1$ kecil [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan momen $E[F]$ dan $\text{Var}(F)$ terhadap $\nu_2$</li>
    <li>Perbandingan $F_{0{,}95;\,5,50}$ versus $F_{0{,}95;\,50,5}$</li>
    <li>Implikasi efisiensi alokasi pengamatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\nu_2$ tetap besar dan $\nu_1$ kecil, $\nu_1 F_{\nu_1,\nu_2}\approx \chi^2_{\nu_1}$ masih memiliki varians terhingga. Sebaliknya, jika $\nu_2\le 4$, varians $F$ tak hingga berapa pun besarnya $\nu_1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kuantil ekor kanan dari pasangan yang dibalik indeksnya untuk mengukur sensitivitas terhadap ukuran kelompok penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $F_{0{,}95;\,5,50}=2{,}400$, sedangkan $F_{0{,}95;\,50,5}=4{,}444$ (hampir dua kali lipat lebih tinggi). Latihan: bandingkan lebar selang tengah $95\%$ dari $F_{6,30}$ versus $F_{30,6}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimisasi desain eksperimen multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan asimetri peran $(\nu_1,\nu_2)$ Bab 8A dengan praktik desain sampel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kelompok berukuran sampel lebih kecil di penyebut lalu mengira nilai kritis ekor kanan tidak berubah jauh.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas terhadap pelanggaran normalitas seiring bertambahnya n</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kapan sampel besar menyelamatkan distribusi uji ($t$) dan kapan tidak ($\chi^2$ dan $F$ untuk varians).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan konvergensi distribusi akibat TLP dari ketidakkonvergenan varians ketika kurtosis berbeda dari 3 [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek TLP pada $t$ untuk populasi miring sedang ketika $n$ besar</li>
    <li>Sifat non-konvergensi $\chi^2$ bagi varians populasi non-normal</li>
    <li>Bukti faktor koreksi kurtosis $(\kappa-1)/2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara asimtotik, $\frac{(n-1)S^2}{\sigma^2}$ memiliki varians $n(\kappa-1)$, sehingga untuk $\kappa\neq 3$ rasio terhadap prediksi $\chi^2$ ($2n$) menyimpang permanen dengan faktor $(\kappa-1)/2$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurtosis sampel $g_2+3$ terhadap nilai acuan normal $3$ sebelum memercayai hasil uji $\chi^2$ atau $F$ walau $n=500$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada populasi berdistribusi Eksponensial ($\kappa=9$), faktor distorsi varians adalah $(9-1)/2=4$; distribusi $S^2/\sigma^2$ empat kali lebih lebar dari dugaan $\chi^2$ walau $n$ amat besar. Latihan: hitung faktor distorsi untuk populasi Seragam ($\kappa=1{,}8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji mekanisme kurtosis; tidak membahas transformasi Box-Cox.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat peringatan Bab 12D dengan argumen asimtotik presisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa semua sebaran uji menjadi aman dari ketidaknormalan begitu $n>100$.</p>
  </details>
  <details>
  <summary><h3>E. Biaya marginal dan aturan berhenti praktis penambahan sampel</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi hukum hasil berkurang (diminishing returns) dari penyempitan lebar kritis $t$ dan $\chi^2$ saat $n$ naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel pengurangan lebar kritis per tambahan 10 pengamatan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju penyusutan galat baku proporsional dengan $1/\sqrt{n}$</li>
    <li>Mengapa menggandakan ketelitian memerlukan $4\times$ ukuran sampel</li>
    <li>Perbandingan efisiensi di zona $n\in[5,20]$ vs $n\in[50,200]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penyusutan lebar kritis antara $n_A$ dan $n_B$ kira-kira $\frac{t_{1-\alpha/2;\,n_B-1}}{t_{1-\alpha/2;\,n_A-1}}\sqrt{\frac{n_A}{n_B}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penghematan marjinal sebelum menyetujui biaya pengambilan data tambahan di lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan $n$ dari 5 ke 15 memangkas lebar selang $t_{0{,}975}/\sqrt{n}$ sebesar $56\%$, tetapi menaikkan dari 100 ke 110 hanya memangkas $4{,}7\%$. Latihan: hitung berapa $n$ diperlukan agar lebar selang turun setengah dari nilai pada $n=25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan analisis biaya moneter atau fungsi utilitas keputusan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teoretis sensitivitas ukuran sampel menuju dua bab kajian kasus akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka menggandakan ukuran sampel akan langsung membagi dua lebar selang kepercayaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Pembacaan Tabel dan Verifikasi Lintas Sebaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penyelesaian ujung-ke-ujung dua studi kasus nyata dari tahap identifikasi parameter, pembacaan tabel, hingga verifikasi silang antar perangkat lunak [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Kasus 1: kendali mutu kekasaran permukaan poros presisi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun skenario pabrik yang menuntut evaluasi rata-rata ($t$) dan batas toleransi varians ($\chi^2$) secara paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak statistik dari data mentah dan membandingkannya terhadap nilai kritis $t$ dan $\chi^2$ yang tepat [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data pengukuran kekasaran $R_a$ ($\mu$m) untuk $n=12$ poros</li>
    <li>Evaluasi rata-rata terhadap target spesifikasi memakai $t_{11}$</li>
    <li>Evaluasi varians terhadap batas maksimum proses memakai $\chi^2_{11}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik kasus 1: $t_{\text{hit}}=(\bar{x}-\mu_0)/(s/\sqrt{12})\sim t_{11}$ dan $V_{\text{hit}}=11s^2/\sigma_0^2\sim\chi^2_{11}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan perhitungan lokasi dan skala; baca nilai kritis dua tabel secara independen dengan derajat kebebasan $\nu=11$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lengkap: untuk $\bar{x}=1{,}63\,\mu\text{m}$, $s=0{,}18\,\mu\text{m}$, $\mu_0=1{,}50\,\mu\text{m}$, $\sigma_0=0{,}15\,\mu\text{m}$: $t_{\text{hit}}=2{,}502$ ($>t_{0{,}975;\,11}=2{,}201$); $V_{\text{hit}}=11(0{,}0324)/0{,}0225=15{,}84$ ($\lt \chi^2_{0{,}95;\,11}=19{,}675$). Latihan: ulangi evaluasi bila $\alpha$ diperketat menjadi $0{,}01$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tindakan korektif rekayasa mesin atau penerimaan lot ISO.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan keterampilan Bab 13D dan Bab 14B dalam satu skenario industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $\nu=12$ pada salah satu dari kedua statistik di atas.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 1 lanjutan: audit ketidakpastian batas tabel cetak dan interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pembulatan tabel cetak dan batas nilai-$p$ ditangani pada hasil Kasus 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengapit nilai-$p$ dari kolom tabel cetak serta membandingkannya terhadap hasil fungsi perangkat lunak [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapit $t_{\text{hit}}=2{,}502$ di antara kolom $0{,}025$ dan $0{,}01$ pada $\nu=11$</li>
    <li>Mengapit $V_{\text{hit}}=15{,}84$ pada tabel $\chi^2_{11}$</li>
    <li>Validasi terhadap perhitungan numerik Beta/Gamma tak lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $t_{11}$: $t_{0{,}975}=2{,}201\lt 2{,}502\lt t_{0{,}99}=2{,}718$, sehingga $0{,}01\lt p_{\text{satu-sisi}}\lt 0{,}025$ (atau $0{,}02\lt p_{\text{dua-sisi}}\lt 0{,}05$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan interpolasi harmonik atau linear pada skala $\ln p$ untuk taksiran cepat manual sebelum memvalidasi dengan perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: taksiran komputer memberi $p_{\text{dua-sisi}}(t)=0{,}0294$ dan $p_{\text{kanan}}(\chi^2)=0{,}1472$. Latihan: jelaskan mengapa kedua nilai tersebut konsisten dengan pengapitan tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji pelaporan numerik distribusi uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil Kasus 1A dengan prosedur Bab 10B–10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan $p\lt 0{,}025$ dua sisi padahal kolom $0{,}025$ merupakan luas satu ekor.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 2: perbandingan stabilitas dua sensor suhu laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menangani dua sampel independen dengan varians diduga berbeda melalui pasangan distribusi $F$ dan $t$ Welch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan urutan audit: rasio keragaman ($F$) terlebih dahulu, lalu pemilihan derajat kebebasan $t$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data sensor A ($n_1=8, s_1^2=0{,}64$) dan sensor B ($n_2=13, s_2^2=0{,}16$)</li>
    <li>Evaluasi $F_{\text{hit}}=s_1^2/s_2^2=4{,}00$ terhadap selang kritis $F_{7,12}$</li>
    <li>Penghitungan $\nu_{\text{WS}}$ bila perbedaan keragaman nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik kasus 2: $W=s_1^2/s_2^2\sim F_{7,12}$ (bila $\sigma_1=\sigma_2$). Jika $W$ melewati batas kritis dua sisi $[F_{0{,}025;\,7,12}, F_{0{,}975;\,7,12}]$, gunakan pendekatan Welch-Satterthwaite [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $F_{0{,}975;\,7,12}=3{,}607$ dan $F_{0{,}025;\,7,12}=1/F_{0{,}975;\,12,7}=1/4{,}762=0{,}210$. Karena $4{,}00>3{,}607$, keragaman berbeda tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lanjutkan ke Welch dengan $w_1=0{,}08$ dan $w_2=0{,}01231$: $\nu_{\text{WS}}=(0{,}09231)^2/(0{,}0064/7+0{,}0001515/12)=9{,}19\approx 9$ (jauh di bawah $\nu_{\text{pooled}}=19$). Latihan: hitung ulang seandainya $n_1=13$ dan $n_2=8$ (posisi indeks dibalik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Levene formal atau koreksi pra-pengujian tipe I ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan Bab 4D, Bab 8B, dan Bab 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai varians gabungan dengan $\nu=19$ meskipun nilai $F=4{,}00$ melampaui ambang kritis $3{,}607$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 2 lanjutan: pemeriksaan silang memakai sifat resiprokal F</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konsistensi kesimpulan Kasus 2 apabila urutan rasio dibalik menjadi $s_2^2/s_1^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pembalikan pembilang dan penyebut tidak boleh mengubah keputusan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $W'=s_2^2/s_1^2=0{,}250$ pada $(12,7)$</li>
    <li>Perbandingan $W'$ terhadap batas kiri $F_{0{,}025;\,12,7}=1/3{,}607=0{,}277$</li>
    <li>Verifikasi kesamaan nilai-$p$ dua sisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat invariansi urutan: $W>F_{1-\alpha/2;\,\nu_1,\nu_2} \iff W^{-1}\lt F_{\alpha/2;\,\nu_2,\nu_1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pembalikan rasio sebagai pemeriksaan silang wajib setiap kali melaporkan hasil perbandingan dua varians.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Kasus 2, $W=4{,}00>3{,}607$ di kanan, dan $W'=0{,}250\lt 0{,}277$ di kiri; keduanya sama-sama melampaui ambang $0{,}025$ pada ekor berlawanan. Latihan: tunjukkan $P(F_{7,12}\ge 4{,}00)=P(F_{12,7}\le 0{,}250)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila ambang batas kedua sisi menggunakan tingkat ekor $\alpha/2$ yang simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali sifat resiprokal Bab 8B pada situasi kerja riil.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung rasio terbesar dibagi terkecil lalu lupa menggandakan nilai-$p$ satu sisi menjadi dua sisi.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi verifikasi normalitas dan sensitivitas terhadap satu pencilan</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa besar satu angka salah ketik pada data Kasus 1 menggeser statistik $t$ dan $\chi^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendemonstrasikan kerapuhan lebih tinggi pada statistik varians $\chi^2$ dibandingkan statistik rata-rata $t$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi pergeseran satu titik data sebesar $+4\sigma$</li>
    <li>Perubahan persentase pada $\bar{x}$ dan $t_{\text{hit}}$</li>
    <li>Perubahan dramatis pada $s^2$ dan $V_{\text{hit}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik varians memuat kuadrat simpangan $(x_i-\bar{x})^2$, sehingga satu pencilan berjarak $d$ menambah kontribusi sebesar order $d^2$ terhadap $V_{\text{hit}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan analisis sensitivitas "hapus satu titik" (leave-one-out) ketika nilai $\chi^2$ atau $F$ tampak mengejutkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu poros pada Kasus 1 yang terukur salah menjadi $2{,}20\,\mu\text{m}$ alih-alih $1{,}60\,\mu\text{m}$ menggandakan $s^2$ lebih dari tiga kali lipat sehingga $V_{\text{hit}}$ melonjak melewati $50$. Latihan: hitung nilai baru $t_{\text{hit}}$ dan $V_{\text{hit}}$ dari satu perubahan angka tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator varians kokoh seperti MAD (median absolute deviation).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peringatan Bab 12D dan Bab 17D ke studi kasus konkret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan data mentah lalu langsung menyimpulkan kerusakan mesin hanya dari lonjakan nilai $\chi^2$.</p>
  </details>
  <details>
  <summary><h3>F. Penyusunan ringkasan audit tabel yang dapat direproduksi</h3></summary>
  <p><strong>Catatan:</strong> Membakukan format dokumentasi pelaporan agar setiap angka kritis dapat ditelusuri kembali oleh pihak lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis blok metadata lengkap (sebaran, parameter $\nu$, konvensi ekor, sumber/fungsi) [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan nama tabel/perangkat lunak beserta versinya</li>
    <li>Penulisan notasi eksplisit $t_{1-\alpha/2;\,\nu}$ vs $t_{\alpha/2;\,\nu}$</li>
    <li>Pemisahan nilai antara 4 desimal dari angka pelaporan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format pelaporan standar: `[Nama Sebaran](parameter) | Nilai hitung = ... | Kuantil kritis = ... (konvensi ekor) | Rentang/nilai-p = ... | Sumber/fungsi = ...` [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan semua lima komponen agar penelaah sejawat bisa memverifikasi hasil tanpa menebak-nebak asal angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `t(11) | t_hit = 2.502 | t_{0.975;11} = 2.201 (ekor kanan 0.025) | p_2sisi = 0.0294 | SciPy stats.t.sf`. Latihan: susun blok pelaporan serupa untuk kedua statistik Kasus 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan format manuskrip jurnal lengkap (seperti APA atau IEEE).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Kasus 1–2 ke praktik penulisan teknis yang tertelusuri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis "nilai tabel = 2,201" tanpa mencantumkan derajat kebebasan, jumlah ekor, maupun tingkat $\alpha$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Audit Ketepatan Hampiran Nilai Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini melakukan evaluasi galat sistematis dari berbagai rumus hampiran ($Z$ untuk $t$, normal/Wilson-Hilferty untuk $\chi^2$, dan limit $\chi^2$/Paulson untuk $F$) di seluruh wilayah praktis parameter [S1][S4].</p>
  <details>
  <summary><h3>A. Peta galat pendekatan normal terhadap sebaran t</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan galat kuantil absolut dan relatif dari $Z$ dan Cornish-Fisher orde 1–2 sepanjang $\nu\in[3,120]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ambang $\nu$ minimum sesuai tingkat toleransi galat yang ditetapkan [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel pembandingan galat $z_{0{,}975}$ pada $\nu=5, 10, 20, 30, 60, 120$</li>
    <li>Perbandingan terhadap Cornish-Fisher orde 1 ($O(\nu^{-1})$)</li>
    <li>Perbandingan terhadap Cornish-Fisher orde 2 ($O(\nu^{-2})$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi galat: $e_{\text{abs}}=q_{\text{hampiran}}-q_{\text{eksak}}$ dan $e_{\text{rel}}=e_{\text{abs}}/q_{\text{eksak}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi galat pada dua titik uji: $p=0{,}975$ (umum) dan $p=0{,}995$ (ekor ketat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu=15, p=0{,}975$ (eksak $2{,}1315$): $Z$ meleset $-0{,}1715$ ($-8{,}0\%$), CF-1 memberi $2{,}1182$ ($-0{,}6\%$), CF-2 memberi $2{,}1309$ ($-0{,}03\%$). Latihan: lengkapi baris yang sama untuk $\nu=30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengevaluasi kuantil ekor kanan ($p>0{,}5$); ekor kiri simetris tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ketepatan rumus Bab 16A secara kuantitatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa galat relatif pada $p=0{,}975$ otomatis berlaku pula untuk $p=0{,}999$.</p>
  </details>
  <details>
  <summary><h3>B. Peta galat hampiran klasik, Fisher, dan Wilson-Hilferty untuk khi-kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga pendekatan kuantil $\chi^2_{p;\,\nu}$ baik pada ekor kiri ($p=0{,}025$) maupun ekor kanan ($p=0{,}975$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keunggulan konsisten Wilson-Hilferty bahkan pada $\nu$ kecil dan ekor kiri [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $\nu=5, 10, 30, 100$ di $p=0{,}025$ dan $p=0{,}975$</li>
    <li>Pengamatan galat negatif berlebih pada hampiran klasik di ekor kiri</li>
    <li>Stabilitas numerik Wilson-Hilferty di bawah $0{,}5\%$ galat relatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran klasik $\nu+z_p\sqrt{2\nu}$ bahkan bisa bernilai **negatif** bila $z_p\lt -\sqrt{\nu/2}$ (misalnya $\nu=6, p=0{,}005$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel galat terpisah untuk $p=0{,}025$ dan $p=0{,}975$ karena sifat kecondongan kanan membuat perilaku galat tidak simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu=10, p=0{,}025$ (eksak $3{,}247$): klasik $=10-1{,}96\sqrt{20}=1{,}235$ (galat $-62\%$), Fisher $=3{,}008$ ($-7{,}4\%$), Wilson-Hilferty $=3{,}255$ ($+0{,}25\%$). Latihan: ulangi pada $\nu=10, p=0{,}975$ (eksak $20{,}483$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus fraksional $\nu\lt 1$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis teoritis Bab 6D–6E dan Bab 16B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran normal klasik untuk ekor kiri $\chi^2$ pada $\nu\lt 30$.</p>
  </details>
  <details>
  <summary><h3>C. Peta galat limit chi-kuadrat dan hampiran Paulson untuk F</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi seberapa cepat $\chi^2_{\nu_1}/\nu_1$ dan rumus Paulson mendekati nilai eksak $F_{\nu_1,\nu_2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan baris $\nu_2=\infty$ layak dipakai menggantikan nilai eksak $F_{\nu_1,\nu_2}$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $\chi^2_{0{,}95;\,5}/5=2{,}214$ terhadap $F_{0{,}95;\,5,\nu_2}$ pada $\nu_2=10,30,60,120$</li>
    <li>Mengapa galat selalu negatif (konservatif vs optimistis)</li>
    <li>Evaluasi presisi Paulson pada pasangan ekstrem $(2,10)$ dan $(10,10)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $p=0{,}95$, selalu berlaku $F_{0{,}95;\,\nu_1,\nu_2} > \chi^2_{0{,}95;\,\nu_1}/\nu_1$, sehingga memakai limit $\chi^2$ selalu sedikit **merendahkan** ambang kritis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung persentase kekurangan $\frac{\chi^2/\nu_1 - F}{F}$ untuk memeriksa apakah toleransi proyek memperbolehkan penggantian tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu_1=5$, memakai $2{,}214$ alih-alih $F_{0{,}95;\,5,\nu_2}$ memberi galat $-33{,}4\%$ ($\nu_2=10$), $-12{,}6\%$ ($\nu_2=30$), $-6{,}6\%$ ($\nu_2=60$), dan $-3{,}3\%$ ($\nu_2=120$). Latihan: uji galat Paulson untuk $(5,12)$ dan $(5,60)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus $F$ non-sentral.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 8D dan Bab 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\nu_2=30$ sudah cukup besar sehingga $\chi^2_{\nu_1}/\nu_1$ tepat sama dengan $F_{\nu_1,30}$.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh galat hampiran kuantil terhadap tingkat galat tipe I aktual</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan selisih angka kritis ($e_{\text{abs}}$) menjadi perubahan peluang penolakan palsu sebenarnya ($\alpha_{\text{aktual}}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa galat kecil pada kuantil di ekor tajam dapat memperbesar $\alpha_{\text{aktual}}$ secara berarti [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $\alpha_{\text{aktual}}=P(X>q_{\text{hampiran}})$ pada distribusi eksak</li>
    <li>Perbedaan sensitivitas di $\alpha=0{,}05$ vs $\alpha=0{,}01$</li>
    <li>Kriteria batas layak: $|\alpha_{\text{aktual}}-\alpha|/\alpha\le 5\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi linier: $\Delta\alpha\approx -f_X(q_{\text{eksak}})\cdot e_{\text{abs}}$, sehingga sensitivitas dikendalikan oleh tinggi densitas di titik kritis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria $\Delta\alpha$ (bukan hanya selisih angka $q$) karena skala sumbu mendatar berbeda jauh antara $t$, $\chi^2$, dan $F$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $t_9$, mengganti $t_{0{,}975}=2{,}262$ dengan $z_{0{,}975}=1{,}960$ menaikkan $\alpha$ dua sisi dari $0{,}05$ menjadi $0{,}0816$ ($+63\%$). Latihan: hitung $\alpha_{\text{aktual}}$ saat $\chi^2_{0{,}95;\,10}$ didekati dengan klasik $17{,}355$ alih-alih eksak $18{,}307$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengukur pergeseran peluang di bawah hipotesis nol (tidak membahas kurva daya).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani audit numerik Bab 19A–19C dengan dampak inferensi praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi selisih $0{,}3$ secara absolut sebagai "kecil" tanpa memeriksa dampaknya terhadap nilai $\alpha$.</p>
  </details>
  <details>
  <summary><h3>E. Panduan pemilihan metode: tabel, interpolasi, rumus hampiran, atau perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan matriks keputusan praktis memilih alat evaluasi kuantil yang paling seimbang antara kecepatan dan ketelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan situasi kerja (ujian tulis, analisis lapangan, riset publikasi) dengan metode evaluasi optimal [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujian/latihan kertas: tabel cetak dan interpolasi harmonik</li>
    <li>Cek cepat kalkulator: Cornish-Fisher atau Wilson-Hilferty</li>
    <li>Laporan riset dan perangkat lunak: evaluasi eksak Beta/Gamma tak lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkatan presisi operasional: Level 1 (estimasi kasar) $\to$ rumus cepat; Level 2 (audit manual) $\to$ tabel+interpolasi harmonik; Level 3 (produksi/publikasi) $\to$ inversi CDF eksak [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih level yang tepat sesuai konsekuensi keputusan; untuk setiap keputusan risiko tinggi atau dekat batas ambang, selalu naik ke Level 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika nilai $t_{\text{hit}}=2{,}225$ dan tabel hanya memuat $\nu=10$ ($2{,}228$), selisihnya hanya $0{,}003$; wajib verifikasi dengan perangkat lunak Level 3 sebelum memutuskan. Latihan: klasifikasikan empat skenario kerja ke Level 1, 2, atau 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan rekomendasi vendor perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian audit hampiran menuju bab penutup sintesis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi Level 1 untuk memutuskan kasus yang terletak persis di sekitar ambang batas keputusan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis, Penguasaan Konsep, dan Transisi ke Inferensi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh arsitektur buku ke dalam satu daftar periksa terpadu serta menyiapkan jembatan langsung menuju pengujian hipotesis, ANOVA, dan analisis tabel kontingensi [S1][S2][S4].</p>
  <details>
  <summary><h3>A. Peta ringkasan terpadu tiga sebaran uji dan sifat kuncinya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan berdampingan antara $\chi^2_\nu$, $t_\nu$, dan $F_{\nu_1,\nu_2}$ pada seluruh atribut inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi tabel perbandingan dukungan, PDF, rata-rata, varians, modus, dan limit tanpa melihat catatan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dukungan dan bentuk geometri (simetris vs miring kanan)</li>
    <li>Eksistensi dan rumus rata-rata serta varians</li>
    <li>Limit asimtotik utama masing-masing keluarga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan padat: $\chi^2_\nu$ (dukungan $(0,\infty)$, $E=\nu$, $\text{Var}=2\nu$); $t_\nu$ (dukungan $\mathbb{R}$, $E=0$ [$\nu>1$], $\text{Var}=\nu/(\nu-2)$ [$\nu>2$]); $F_{\nu_1,\nu_2}$ (dukungan $(0,\infty)$, $E=\nu_2/(\nu_2-2)$ [$\nu_2>2$]) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kolom "bentuk konstruksi dari $Z_i$" sebagai jangkar ingatan untuk menurunkan ulang seluruh sifat kapan pun dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji mandiri 5 menit—isi sel kosong untuk syarat eksistensi momen kedua bagi ketiga sebaran ($\chi^2$: semua $\nu>0$; $t$: $\nu>2$; $F$: $\nu_2>4$). Latihan: tambahkan satu kolom yang menyatakan fungsi Beta atau Gamma tak lengkap yang dipakai CDF-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup varian sentral; parameter non-sentral dibahas pada buku uji daya lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1 hingga Bab 9 sebagai referensi penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar syarat eksistensi varians antara $t$ ($\nu>2$) dan $F$ ($\nu_2>4$).</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa diagnostik sebelum memakai t, khi-kuadrat, atau F</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol lima butir wajib sebelum menarik kesimpulan dari statistik uji berbasis sampel normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit setiap langkah analisis distribusi uji secara sistematis dan berulang [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Butir 1: kesesuaian parameter target dan definisi statistik</li>
    <li>Butir 2: validitas asumsi i.i.d. dan normalitas (terutama untuk $\chi^2$ dan $F$)</li>
    <li>Butir 3–5: derajat kebebasan, arah ekor/resiprokal, dan verifikasi perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa 5-butir: `[Target?] -> [Asumsi?] -> [df?] -> [Ekor/Resiprokal?] -> [Verifikasi?]` [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan berurutan; kegagalan pada butir 2 (misalnya pencilan ekstrem pada rasio varians) mengharuskan evaluasi ulang sebelum melanjutkan ke butir 4 dan 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam review laporan rekan, butir 3 langsung mendeteksi pemakaian $\nu=2n-2$ pada uji sebelum-sesudah sehingga laporan diperbaiki sebelum terbit. Latihan: terapkan kelima butir pada satu contoh jurnal pendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit ketepatan sebaran uji, bukan validitas rancangan sampling acak di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 10, 12, 16, dan 18 ke dalam satu SOP singkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memeriksa angka nilai-$p$ di butir 5 tanpa pernah memverifikasi butir 1–4.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Buku 16: uji hipotesis dan selang kepercayaan rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara eksplisit bagian mana dari buku ini yang langsung menjadi mesin inferensi pada Buku 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan besaran pivotal $t$ dan $F$ pada buku ini dengan konstruksi daerah kritis dan selang kepercayaan rata-rata [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan pivotal $P(|(\bar{X}-\mu)/(S/\sqrt{n})|\le t_{1-\alpha/2;\,n-1})=1-\alpha$</li>
    <li>Peran $t_{n_1+n_2-2}$ dan Welch $t_{\nu_{\text{WS}}}$ untuk selisih dua rata-rata</li>
    <li>Peran $F$ sebagai uji pendahuluan kesamaan varians (dan batas bahayanya)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum selang kepercayaan rata-rata: $\bar{X}\pm t_{1-\alpha/2;\,n-1}\cdot\frac{S}{\sqrt{n}}$; seluruh keakuratan koefisien pengalinya berasal langsung dari sebaran $t$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai secara jelas batas buku: buku ini berhenti pada distribusi pivotal dan perhitungan kuantil, sedangkan pemilihan $H_0/H_1$, daya uji, dan interpretasi substantif berada di Buku 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=16, \bar{x}=100, s=8$, buku ini menyuplai $t_{0{,}975;\,15}=2{,}1315$ sehingga faktor setengah-lebar baku $=2{,}1315(8/4)=4{,}263$. Latihan: identifikasi tiga bab di buku ini yang paling sering dirujuk ulang saat mempelajari selang kepercayaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjelaskan teori Neyman-Pearson atau interpretasi filosofis selang kepercayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan eksplisit ke Buku 16 tanpa duplikasi materi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sebaran $t$ hanya digunakan untuk uji hipotesis dua arah tanpa menyadari perannya dalam selang kepercayaan.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 25 dan Buku 28: ANOVA dan tabel kontingensi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana statistik $F$ dan $\chi^2$ diperluas ke perbandingan banyak kelompok dan analisis frekuensi kategorik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa $F$ pada ANOVA dan $\chi^2$ pada tabel kontingensi merupakan perluasan alami dari bab-bab sebelumnya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kuadrat tengah $\text{MSR}/\text{MSE}\sim F_{k-1,N-k}$ pada ANOVA satu arah</li>
    <li>Statistik Pearson $\sum(O-E)^2/E\xrightarrow{d}\chi^2_{(r-1)(c-1)}$ secara asimtotik</li>
    <li>Perbedaan penting: ANOVA memakai $\chi^2$ eksak (normal), kontingensi memakai limit asimtotik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ANOVA, rasio memakai dua bentuk kuadrat bebas di bawah normalitas; pada tabel kontingensi, statistik Pearson mendekati $\chi^2$ melalui perluasan multinomial sampel besar [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat perbedaan status eksak vs asimtotik: untuk $F$ ANOVA, asumsi normalitas dan homoskedastisitas menentukan ketepatan eksak; untuk $\chi^2$ kontingensi, ukuran frekuensi harapan minimum ($E_{ij}\ge 5$) menentukan keabsahan hampiran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan 4 merek pupuk masing-masing 10 plot ($N=40$) menggunakan $F_{3,36}$ (bukan enam uji $t$ terpisah). Latihan: bandingkan cara memperoleh derajat kebebasan $N-k$ terhadap $n-1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tabel ANOVA maupun koreksi kontinuitas Yates (milik Buku 25 dan 28).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterkaitan ke depan sesuai Batas Cakupan di halaman awal buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap statistik $\chi^2$ Pearson pada tabel kontingensi berdistribusi $\chi^2$ secara eksak untuk sampel amat kecil.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi bacaan lanjutan dan peta pendalaman teori peluang</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan jalur referensi berjenjang menuju teori peluang berbasis ukuran dan statistika matematis pascasarjana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih buku teks primer yang tepat sesuai kebutuhan (derivasi formal, komputasi, atau sejarah) [S1][S2][S3][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bacaan teori ketat: Casella & Berger (2002) bab 5</li>
    <li>Bacaan keseimbangan komputasi-teori: Hogg, McKean, & Craig (2019) bab 3–4</li>
    <li>Bacaan historis dan aplikasi data: Student (1908) dan Rice (2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan kunci terverifikasi: `[S1]` Casella & Berger (2002); `[S2]` Hogg, McKean, & Craig (2019); `[S3]` Student [Gosset] (1908); `[S4]` Rice (2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari bagian sifat dan latihan di Rice (2007) untuk intuisi data, lanjutkan ke Hogg dkk. (2019) untuk MGF dan transformasi, lalu masuk ke Casella & Berger (2002) untuk bukti lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaca yang ingin memahami asal historis ukuran sampel kecil disarankan membaca halaman 1–8 dari naskah Biometrika 1908 milik Student `[S3]`. Latihan: cocokkan satu topik dari Bab 5 dan satu dari Bab 9 dengan bab terkait pada `[S1]`.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merekomendasikan sumber akademik terverifikasi yang digunakan sepanjang buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan alur 20 bab dan menghubungkan langsung ke Daftar Pustaka di bawah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke teori bentuk kuadrat multivariat tingkat lanjut tanpa menguasai transformasi Jacobian dasar Bab 2D dan 7C.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (2nd ed.). Duxbury/Thomson Learning. ISBN 0-534-24312-6.</li>
  <li><strong>[S2]</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson. ISBN 978-0-13-468699-8.</li>
  <li><strong>[S3]</strong> Student [Gosset, W. S.]. (1908). The Probable Error of a Mean. <em>Biometrika</em>, 6(1), 1&ndash;25.</li>
  <li><strong>[S4]</strong> Rice, J. A. (2007). <em>Mathematical Statistics and Data Analysis</em> (3rd ed.). Thomson/Brooks Cole. ISBN 978-0-495-11868-8.</li>
</ul>
