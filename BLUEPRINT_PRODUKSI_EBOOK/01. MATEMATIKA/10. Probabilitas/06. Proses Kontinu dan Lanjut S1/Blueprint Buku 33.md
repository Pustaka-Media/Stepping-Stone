<h1>Proses Stasioner: Autokorelasi dan Ergodik Tingkat Pengantar</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA | Cabang 10. Probabilitas | Rumpun 06. Proses Kontinu dan Lanjut S1 | Blueprint Buku 33</p>
<p><strong>Tingkat &amp; Pembaca Sasaran:</strong> Sarjana (S1) Matematika, Statistika, Teknik Elektro, dan Ilmu Data yang telah menempuh kalkulus, aljabar linear, dan teori probabilitas dasar.</p>
<p><strong>Tujuan Umum:</strong> Membangun fondasi rigor mengenai proses stokastik orde dua, stasioneritas kuat dan lemah, fungsi autokorelasi dan autokovariansi, kalkulus kuadrat rata-rata, kerapatan spektral daya (Teorema Wiener-Khinchin), respons sistem LTI, sifat ergodik rata-rata serta autokorelasi, estimasi spektral dasar, dan prediksi linear optimal Yule-Walker.</p>
<p><strong>Batas Cakupan:</strong> Buku ini berfokus pada teori probabilitas dan karakteristik analitik proses stasioner. Pembahasan tidak mengulang distribusi stasioner rantai Markov (Buku 24), proses Poisson kompaun dan superposisi (Buku 32), gerak Brown lanjut (Buku 28), maupun pemodelan deret waktu statistik empiris pada data observasi (Cabang 11. Statistika, Buku 34).</p>
<p><strong>Ringkasan Struktur:</strong> 20 bab, 104 subbab (variasi 5–6 subbab per bab).</p>
<ol>
<li>Bab 1: Proses Stokastik Orde Dua dan Ruang $L^2$</li>
<li>Bab 2: Fungsi Rata-Rata, Autokorelasi, dan Autokovariansi</li>
<li>Bab 3: Stasioneritas Kuat (Strict-Sense Stationary / SSS)</li>
<li>Bab 4: Stasioneritas Lemah (Wide-Sense Stationary / WSS)</li>
<li>Bab 5: Sifat Aljabar dan Geometris Fungsi Autokorelasi WSS</li>
<li>Bab 6: Katalog Model Proses Stasioner Diskret dan Kontinu</li>
<li>Bab 7: Proses Stasioner Gaussian dan Ornstein-Uhlenbeck</li>
<li>Bab 8: Siklostasioneritas dan Proses dengan Inkrement Stasioner</li>
<li>Bab 9: Kekontinuan Kuadrat Rata-Rata (Mean-Square Continuity)</li>
<li>Bab 10: Diferensiabilitas Kuadrat Rata-Rata (MS Differentiation)</li>
<li>Bab 11: Integrabilitas Kuadrat Rata-Rata (MS Integration)</li>
<li>Bab 12: Kerapatan Spektral Daya (PSD) dan Teorema Wiener-Khinchin</li>
<li>Bab 13: Kerapatan Spektral Silang dan Koherensi</li>
<li>Bab 14: Sistem LTI dengan Masukan Proses Stasioner</li>
<li>Bab 15: Konsep Dasar Ergodisitas: Rata-Rata Waktu vs Ansambel</li>
<li>Bab 16: Ergodisitas Rata-Rata (Mean-Ergodic Theorem)</li>
<li>Bab 17: Ergodisitas Autokorelasi dan Pengenalan Teorema Birkhoff</li>
<li>Bab 18: Estimasi Spektral Dasar dan Keterbatasan Periodogram</li>
<li>Bab 19: Prediksi Linear Optimal dan Persamaan Yule-Walker</li>
<li>Bab 20: Aplikasi Lintas Bidang dan Batas Model Stasioner</li>
</ol>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Papoulis, A., &amp; Pillai, S. U. (2002). <em>Probability, Random Variables, and Stochastic Processes</em> (4th ed.). McGraw-Hill. https://archive.org/details/probabilityrando0000unse_d0h8</li>
<li>Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press. https://www.semanticscholar.org/paper/Probability-and-random-processes-Grimmett-Stirzaker/2643a234e7bbe9e9a104a4e7f4dd9a13a68893c5</li>
<li>Ross, S. M. (2019). <em>Introduction to Probability Models</em> (12th ed.). Academic Press / Elsevier. https://www.sciencedirect.com/book/9780128143469/introduction-to-probability-models</li>
<li>Brockwell, P. J., &amp; Davis, R. A. (2016). <em>Introduction to Time Series and Forecasting</em> (3rd ed.). Springer. https://doi.org/10.1007/978-3-319-29854-2</li>
<li>Kay, S. M. (1988). <em>Modern Spectral Estimation: Theory and Application</em>. Prentice Hall (ISBN 0-13-598582-X). https://www.dsprelated.com/books/259.php</li>
<li>Resnick, S. I. (2005). <em>Adventures in Stochastic Processes</em> (4th printing). Birkhäuser. https://www.cmat.edu.uy/~mordecki/digital-library/Resnick%20-%202005%20-%20Adventures%20in%20Stochastic%20Processes%20-%20Birkhauser%20(4th%20Printing).pdf</li>
</ul>

<details>
<summary><h2>Bab 1: Proses Stokastik Orde Dua dan Ruang $L^2$</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 1 adalah Proses Stokastik Orde Dua dan Ruang $L^2$ — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Proses Stokastik dan Fungsi Realisasi</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Definisi Proses Stokastik dan Fungsi Realisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan proses stokastik sebagai keluarga peubah acak berindeks waktu atau parameter, serta membedakan objek probabilistiknya dari lintasan yang tampak setelah satu hasil percobaan terpilih.</p>
  <h4>Poin bahasan</h4><p>Bahas himpunan indeks $T$, ruang peluang $(\Omega,\mathcal{F},P)$, ruang keadaan, dan pemetaan bersama $X:T\times\Omega\to\mathbb{R}$. Untuk setiap $t$, irisan $X_t$ harus terukur pada $\mathcal{F}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses real bernilai $X=(X_t)_{t\in T}$ ialah keluarga peubah acak $X_t(\omega)=X(t,\omega)$. Dengan $\omega$ tetap, fungsi $t\mapsto X_t(\omega)$ disebut fungsi realisasi atau lintasan proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji definisi, tetapkan $t$ lalu periksa keterukuran $\omega\mapsto X(t,\omega)$. Lintasan diperoleh dengan menetapkan $\omega$; jangan menyamakan pemeriksaan ini dengan keterukuran pemetaan pada hasil kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $T=\mathbb{N}$ dan peubah acak $Y_n$; proses $X_n=Y_n$ memiliki lintasan $n\mapsto Y_n(\omega)$. Latihan: untuk $X_t(\omega)=\omega t$ pada ruang peluang terukur, periksa keterukuran tiap $X_t$. Pada $\Omega=\{0,1\}$ dengan seluruh himpunan bagian terukur, untuk $t=2$ nilai $X_2$ adalah $0$ dan $2$, sehingga $X_2$ terukur.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada definisi proses dan lintasannya, tanpa klasifikasi lintasan kontinu, hukum proses yang mendalam, atau dinamika rantai Markov stasioner yang dibahas pada buku lain.</p>
  <h4>Keterkaitan</h4><p>Notasi proses dan lintasan menjadi dasar pembentukan momen $E[X_t]$, korelasi antarwaktu, dan syarat stasioner orde dua; lintasan tunggal tidak dengan sendirinya menentukan besaran populasi tersebut.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut $t\mapsto X_t(\omega)$ sebagai peubah acak: setelah $\omega$ tetap, lintasan merupakan fungsi pada $T$. Sebaliknya, $X_t$ adalah peubah acak ketika indeks $t$ ditetapkan.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Ruang Hilbert $L^2(\Omega, \mathcal{F}, P)$ dan Hasil Kali Dalam</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Ruang Hilbert $L^2(\Omega, \mathcal{F}, P)$ dan Hasil Kali Dalam pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peubah acak berkuadrat-terintegralkan sebagai vektor dalam ruang Hilbert, sehingga jarak dan sudut antarpeubah acak dapat dinyatakan melalui norma dan hasil kali dalam.</p>
  <h4>Poin bahasan</h4><p>Bahas syarat $E[X^2]&lt;\infty$, hasil kali dalam $E[XY]$, norma $\|X\|_2$, serta identifikasi peubah yang sama hampir pasti. Ruang yang dihasilkan lengkap terhadap norma ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang $L^2(\Omega,\mathcal{F},P)$ terdiri atas kelas kesetaraan peubah acak terukur $X$ dengan $E[|X|^2]&lt;\infty$, dengan kesetaraan hampir pasti; hasil kali dalam realnya $\langle X,Y\rangle=E[XY]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Norma ialah $\|X\|_2=\sqrt{E[X^2]}$, dan jarak $d(X,Y)=\|X-Y\|_2$. Gunakan Cauchy–Schwarz, $|E[XY]|\leq\|X\|_2\|Y\|_2$, untuk memastikan hasil kali terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X$ bernilai $1$ dan $-1$ dengan peluang sama, maka $\|X\|_2=1$. Latihan: hitung $\langle X,1\rangle$ dan norma $X-E[X]$; tafsirkan hasil kali sebagai ukuran keterkaitan linear.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ruang real $L^2$ dan geometri dasarnya; tidak diperlukan teori ruang $L^p$ umum, integrasi vektor, ataupun konstruksi ruang Hilbert untuk proses stokastik bernilai fungsi.</p>
  <h4>Keterkaitan</h4><p>Setiap peubah proses dengan momen kedua hingga merupakan unsur $L^2$. Dengan demikian, jarak $\|X_t-X_s\|_2$ menyediakan bahasa untuk kekonvergenan kuadrat rata-rata dan kriteria Cauchy.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap $L^2$ berisi fungsi titik demi titik yang berbeda pada semua $\omega$: unsur-unsurnya kelas kesetaraan hampir pasti. Momen kedua hingga juga tidak berarti variansnya bernilai satu.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Momen Orde Satu dan Orde Dua Proses Acak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Momen Orde Satu dan Orde Dua Proses Acak dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai fungsi rata-rata dan momen silang proses yang diperlukan untuk mendeskripsikan perilaku orde dua, dengan memastikan ekspektasi yang digunakan ada dan tidak mencampur kovarians dengan korelasi.</p>
  <h4>Poin bahasan</h4><p>Tinjau mean $m_X(t)$, momen silang $R_X(s,t)$, kovarians $C_X(s,t)$, dan varians pada waktu tertentu. Momen silang hingga dijamin bila $X_s,X_t\in L^2$ melalui Cauchy–Schwarz.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $X_t\in L^2$, definisikan $m_X(t)=E[X_t]$, $R_X(s,t)=E[X_sX_t]$, dan $C_X(s,t)=E[(X_s-m_X(s))(X_t-m_X(t))]$. Maka $C_X=R_X-m_X(s)m_X(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dahulu $m_X(s)$ dan $m_X(t)$, lalu gunakan $C_X(s,t)=R_X(s,t)-m_X(s)m_X(t)$. Diagonalnya memberi $C_X(t,t)=\operatorname{Var}(X_t)$, bukan umumnya $R_X(t,t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X_t=A+t$ dengan $A\in L^2$, diperoleh $m_X(t)=E[A]+t$ dan $C_X(s,t)=\operatorname{Var}(A)$. Latihan: turunkan $R_X(s,t)$ dan cek rumus penghubungnya. Jika $A$ Bernoulli dengan parameter $1/2$, maka $R_X(1,2)=\mathbb{E}[(A+1)(A+2)]=4$, sesuai identitas penghubungnya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada momen satu dan dua yang terdefinisi. Tidak mencakup pencocokan model, estimasi empiris deret waktu, atau inferensi statistik lanjut.</p>
  <h4>Keterkaitan</h4><p>Fungsi $R_X$ dan $C_X$ menghubungkan nilai proses pada pasangan indeks. Pada bab stasioner orde dua, ketergantungan pada waktu absolut akan dibatasi, tetapi syarat momen hingga tetap mendasar.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan momen silang $R_X(s,t)$ dengan kovarians $C_X(s,t)$ kecuali mean terkait nol. Untuk $s=t$, momen silang adalah $E[X_t^2]$, sedangkan varians mengurangi $m_X(t)^2$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Kekonvergenan Kuadrat Rata-Rata (Mean-Square Convergence)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Kekonvergenan Kuadrat Rata-Rata (Mean-Square Convergence) untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konvergensi peubah acak dalam norma $L^2$ sebagai konvergensi kuadrat rata-rata, serta membedakannya dari konvergensi hampir pasti dan konvergensi dalam peluang.</p>
  <h4>Poin bahasan</h4><p>Bahas barisan $X_n$ dan calon limit $X$ di $L^2$, kriteria norma, implikasi menuju konvergensi dalam peluang, serta konsekuensi konvergensi mean. Konvergensi hampir pasti tidak otomatis setara.</p>
  <h4>Definisi &amp; notasi</h4><p>$X_n$ konvergen kuadrat rata-rata ke $X$, ditulis $X_n\to X$ dalam $L^2$, bila $E[|X_n-X|^2]\to0$. Syarat ini sekaligus menuntut selisih berada di $L^2$ untuk setiap $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji limit dengan menghitung $E[|X_n-X|^2]$ dan menunjukkan nilainya menuju nol. Ketaksamaan Markov memberi $P(|X_n-X|&gt;\varepsilon)\leq E[|X_n-X|^2]/\varepsilon^2$ untuk $\varepsilon&gt;0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X_n=X+1/n$ dan $X\in L^2$, maka $E[|X_n-X|^2]=1/n^2$. Latihan: ubah konstanta menjadi peubah $Y/n$ dengan $Y\in L^2$ dan tentukan limitnya. Untuk $Y$ peubah Rademacher, yakni $P(Y=\pm1)=1/2$, diperoleh $E[|Y/n|^2]=1/n^2\to0$, sehingga limit kuadrat rata-ratanya adalah nol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dan implikasi dasar konvergensi $L^2$; tidak membahas teorema limit fungsi, konvergensi lemah, atau metode estimasi deret waktu.</p>
  <h4>Keterkaitan</h4><p>Dengan $X_n\to X$ dalam $L^2$, ketaksamaan Cauchy–Schwarz memastikan $E[X_n]\to E[X]$. Gagasan yang sama diterapkan pada proses dengan indeks waktu yang berubah.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan konvergensi $L^2$ hanya dari konvergensi hampir pasti; diperlukan kendali momen yang memadai. Arah sebaliknya berlaku untuk konvergensi peluang, tetapi bukan otomatis hampir pasti.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Kriteria Cauchy dalam Ruang $L^2$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Kriteria Cauchy dalam Ruang $L^2$ sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kelengkapan $L^2$ untuk mengenali kapan barisan peubah acak memiliki limit kuadrat rata-rata, meskipun bentuk limitnya belum diketahui secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Bahas barisan Cauchy menurut norma $L^2$, ketaksamaan segitiga, dan kelengkapan ruang. Kriteria ini memberi cara memeriksa keberadaan limit melalui jarak antaranggotanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan $(X_n)$ di $L^2$ disebut Cauchy bila untuk setiap $\varepsilon&gt;0$ terdapat $N$ sehingga $m,n\geq N$ mengakibatkan $\|X_n-X_m\|_2&lt;\varepsilon$. Ruang $L^2$ lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa $E[|X_n-X_m|^2]\to0$ saat $m,n\to\infty$. Karena $L^2$ lengkap, syarat Cauchy menjamin ada $X\in L^2$ dengan $\|X_n-X\|_2\to0$; limitnya unik sebagai kelas hampir pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X_n=\sum_{k=1}^n Y_k$ dengan $Y_k$ saling ortogonal di $L^2$, kuadrat jarak $X_m-X_n$ adalah jumlah norma kuadrat suku antara. Latihan: rumuskan syarat agar jumlah ekornya menuju nol. Sebagai contoh, jika $Y_k=2^{-k}\varepsilon_k$ dengan $\varepsilon_k$ saling bebas dan bernilai $\pm1$ sama mungkin, kuadrat norma ekor mulai $n+1$ adalah $4^{-n}/3\to0$.</p>
  <h4>Batas Cakupan</h4><p>Kriteria diterapkan pada barisan dalam $L^2$; tidak mencakup pembuktian kelengkapan dari dasar atau kriteria untuk ruang fungsi lain dan proses bernilai vektor.</p>
  <h4>Keterkaitan</h4><p>Kriteria Cauchy mengubah persoalan menemukan limit menjadi pengendalian selisih. Ini berguna saat membangun limit proses atau deret acak sebelum momen dan korelasi limit dianalisis.</p>
  <h4>Kesalahan umum</h4><p>Jangan menguji Cauchy dengan selisih mean saja: syaratnya mengendalikan $E[|X_n-X_m|^2]$. Kelengkapan juga menjamin limit di $L^2$, bukan konvergensi setiap lintasan.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi Rata-Rata, Autokorelasi, dan Autokovariansi</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 2 adalah Fungsi Rata-Rata, Autokorelasi, dan Autokovariansi — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Fungsi Rata-Rata $\mu_X(t)$ dan Interpretasi Ansambel</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Fungsi Rata-Rata $\mu_X(t)$ dan Interpretasi Ansambel dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi rata-rata sebagai nilai harapan proses pada setiap waktu, serta membedakan rata-rata ansambel dari satu lintasan pengamatan. Fokusnya adalah makna probabilistik, bukan pendugaan statistik dari data.</p>
  <h4>Poin bahasan</h4><p>Uraikan bahwa rata-rata ansambel mengagregasi nilai proses pada waktu tetap di seluruh realisasi. Bahas ketergantungan nilai rata-rata pada waktu, keberadaan momen pertama, dan perbedaan konsepnya dari rata-rata waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real bernilai $X(t)$ pada indeks waktu $t\in T$, definisikan fungsi rata-rata $\mu_X(t)=\mathbb{E}[X(t)]$, dengan syarat $\mathbb{E}[|X(t)|]&lt;\infty$ untuk setiap $t$ yang dibahas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu waktu $t$ dan pastikan momen pertama ada; kemudian hitung harapan terhadap distribusi $X(t)$. Jika $X(t)$ diskret, gunakan jumlah nilai kali peluang; jika kontinu, integralkan terhadap densitasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $X(t)=A+Bt$ dengan $A,B$ peubah acak yang memiliki momen pertama. Turunkan $\mu_X(t)=\mathbb{E}[A]+t\mathbb{E}[B]$, lalu tentukan kapan fungsi rata-rata konstan terhadap waktu. Jika $\mathbb{E}[A]=1$ dan $\mathbb{E}[B]=2$, maka $\mu_X(t)=1+2t$, sehingga fungsi rata-rata tidak konstan karena kemiringannya $2$.</p>
  <h4>Batas Cakupan</h4><p>Bahas definisi dan interpretasi teoretis fungsi rata-rata, bukan konsistensi estimator atau inferensi dari deret waktu empiris. Jangan mengembangkan sifat stasioner rantai Markov maupun contoh proses Poisson kompaun.</p>
  <h4>Keterkaitan</h4><p>Fungsi rata-rata menjadi acuan untuk memusatkan proses sebelum mendefinisikan autokovariansi. Bersama autokorelasi, fungsi ini juga membantu membedakan stasioneritas orde dua dari sekadar kestabilan nilai harapan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan rata-rata ansambel pada waktu tetap dengan rata-rata sepanjang waktu dari satu lintasan. Nilai $\mu_X(t)$ juga tidak harus konstan kecuali asumsi atau sifat proses menjaminnya.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Fungsi Autokorelasi $R_X(t_1, t_2)$ dan Sifat Simetri</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Fungsi Autokorelasi $R_X(t_1, t_2)$ dan Sifat Simetri agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan autokorelasi sebagai momen hasil kali proses pada dua waktu dan menurunkan simetrinya. Pembahasan menekankan bahwa nilainya bergantung pada pasangan waktu, tanpa mensyaratkan proses stasioner.</p>
  <h4>Poin bahasan</h4><p>Bahas keberadaan momen hasil kali, pertukaran urutan waktu, serta hubungan autokorelasi dengan momen kedua. Tegaskan bahwa ketergantungan pada selisih waktu saja memerlukan asumsi tambahan, bukan definisi umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real dengan momen kedua hingga, definisikan $R_X(t_1,t_2)=\mathbb{E}[X(t_1)X(t_2)]$. Nilai ini adalah momen hasil kali tak terpusat; indeks $t_1,t_2$ berada pada domain waktu $T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi harapan hasil kali pada pasangan waktu yang ditentukan. Karena perkalian komutatif, $R_X(t_1,t_2)=R_X(t_2,t_1)$; pada diagonal, $R_X(t,t)=\mathbb{E}[X(t)^2]$ jika momen kedua ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=A$ bagi semua $t$, dengan $\mathbb{E}[A^2]&lt;\infty$, hitung $R_X(t_1,t_2)=\mathbb{E}[A^2]$. Verifikasi simetri, lalu bandingkan dengan proses yang berubah terhadap waktu. Untuk pembanding $X(t)=tA$ dengan $\mathbb{E}[A^2]=3$, diperoleh $R_X(1,2)=6=R_X(2,1)$, berbeda dari korelasi konstan proses $X(t)=A$.</p>
  <h4>Batas Cakupan</h4><p>Gunakan autokorelasi teoretis berbasis harapan, bukan korelasi sampel atau prosedur estimasi deret waktu. Jangan menyimpulkan bentuk fungsi hanya dari asumsi stasioneritas rantai Markov atau model Poisson kompaun.</p>
  <h4>Keterkaitan</h4><p>Autokorelasi terhubung dengan autokovariansi melalui $R_X(t_1,t_2)=C_X(t_1,t_2)+\mu_X(t_1)\mu_X(t_2)$. Diagonalnya memberikan momen kuadrat, yang membatasi korelasi melalui Cauchy–Schwarz.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut $R_X$ sebagai kovariansi tanpa memusatkan proses. Simetri berlaku untuk proses real, tetapi tidak berarti $R_X$ hanya bergantung pada $t_2-t_1$ atau bahwa nilainya selalu nonnegatif.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Fungsi Autokovariansi $C_X(t_1, t_2)$ dan Variansi Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Fungsi Autokovariansi $C_X(t_1, t_2)$ dan Variansi Sesaat menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan autokovariansi sebagai ukuran keterkaitan linear setelah masing-masing nilai proses dipusatkan. Hubungkan nilai diagonalnya dengan variansi sesaat dan bedakan dari momen autokorelasi.</p>
  <h4>Poin bahasan</h4><p>Uraikan pemusatan pada waktu yang berbeda, simetri untuk proses real, dan variansi pada waktu yang sama. Nyatakan syarat momen kedua agar kovariansi dan variansi terdefinisi hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $\mu_X(t)=\mathbb{E}[X(t)]$, definisikan $C_X(t_1,t_2)=\mathbb{E}[(X(t_1)-\mu_X(t_1))(X(t_2)-\mu_X(t_2))]$, untuk proses bermomen kedua pada $t_1,t_2\in T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas $C_X(t_1,t_2)=R_X(t_1,t_2)-\mu_X(t_1)\mu_X(t_2)$. Pada diagonal, $C_X(t,t)=\operatorname{Var}(X(t))\geq0$; hitung dengan mengurangkan kuadrat rata-rata dari momen kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X(t)=A+g(t)$ dengan $\mathbb{E}[A^2]&lt;\infty$ dan fungsi deterministik $g$, tunjukkan bahwa $C_X(t_1,t_2)=\operatorname{Var}(A)$. Periksa bahwa variansi sesaat sama pada setiap waktu. Jika $A$ Bernoulli dengan parameter $1/2$, maka untuk setiap $t_1,t_2$ berlaku $C_X(t_1,t_2)=1/4$, sehingga variansi sesaat selalu $1/4$.</p>
  <h4>Batas Cakupan</h4><p>Batasi pembahasan pada kovariansi teoretis dan variansi sesaat. Tidak mencakup estimasi empiris, pemodelan statistik deret waktu, ataupun klaim bahwa kovariansi harus positif untuk setiap pasangan waktu.</p>
  <h4>Keterkaitan</h4><p>Autokovariansi diperoleh dari autokorelasi setelah kontribusi rata-rata dihilangkan. Nilai diagonalnya menjadi variansi, sedangkan matriks yang dibentuk dari kovariansi pada sejumlah waktu bersifat definit non-negatif.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan pemusatan ketika menghitung kovariansi, terutama bila rata-rata tidak nol. Kovariansi silang waktu dapat negatif; yang selalu nonnegatif ialah variansi pada diagonal.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Korelasi Silang dan Kovariansi Silang Dua Proses</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Korelasi Silang dan Kovariansi Silang Dua Proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas konsep momen hasil kali dan kovariansi dari satu proses ke dua proses. Tegaskan bahwa urutan proses dan waktu patut diperhatikan agar notasi silang tidak tertukar.</p>
  <h4>Poin bahasan</h4><p>Bahas dua proses pada domain waktu yang sesuai, momen hasil kali silang, pemusatan dengan rata-rata masing-masing, dan hubungan pertukaran proses-waktu untuk proses real.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real $X(t)$ dan $Y(t)$, definisikan $R_{XY}(t_1,t_2)=\mathbb{E}[X(t_1)Y(t_2)]$ dan $C_{XY}(t_1,t_2)=\mathbb{E}[(X(t_1)-\mu_X(t_1))(Y(t_2)-\mu_Y(t_2))]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $C_{XY}(t_1,t_2)=R_{XY}(t_1,t_2)-\mu_X(t_1)\mu_Y(t_2)$. Untuk proses real, $R_{XY}(t_1,t_2)=R_{YX}(t_2,t_1)$ dan $C_{XY}(t_1,t_2)=C_{YX}(t_2,t_1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $Y(t)=X(t)+B$ dengan $B$ peubah acak bermomen kedua. Nyatakan $C_{XY}(t_1,t_2)$ melalui kovariansi antara $X(t_1)$ dan $X(t_2)+B$, lalu tentukan syarat agar suku tambahan lenyap. Karena $C_{XY}(t_1,t_2)=\operatorname{Cov}(X(t_1),X(t_2))+\operatorname{Cov}(X(t_1),B)$, suku tambahan lenyap jika kovariansi kedua nol; misalnya, nilainya $1$ jika kedua suku berturut-turut $1$ dan $0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi, simetri, dan hubungan aljabar proses silang. Jangan mengembangkan model multivariat empiris, estimasi silang deret waktu, atau penerapan pada proses Poisson kompaun.</p>
  <h4>Keterkaitan</h4><p>Kovariansi silang mengisi blok luar diagonal dalam matriks kovariansi gabungan sampel waktu dari $X$ dan $Y$. Sifat definit non-negatif matriks itu membatasi besar kovariansi silang.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar $t_1$ dan $t_2$ tanpa sekaligus menukar urutan proses. Kovariansi silang tidak harus simetris terhadap waktu saja, dan tidak memiliki sifat nonnegatif seperti variansi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Sifat Definit Non-Negatif Matriks Kovariansi</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Sifat Definit Non-Negatif Matriks Kovariansi pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kendala konsistensi yang dipenuhi kovariansi pada himpunan waktu berhingga. Sifat definit non-negatif memastikan matriks kovariansi selaras dengan variansi semua kombinasi linear nilai proses.</p>
  <h4>Poin bahasan</h4><p>Pilih sejumlah waktu, bentuk vektor nilai proses yang telah dipusatkan, dan hubungkan matriks kovariansi dengan harapan kuadrat kombinasi linear. Bedakan definit non-negatif dari definit positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk waktu $t_1,\ldots,t_n$, tetapkan $K_{ij}=C_X(t_i,t_j)$. Matriks kovariansi $K$ bersifat definit non-negatif bila $a^\mathsf{T}Ka\geq0$ untuk setiap vektor real $a\in\mathbb{R}^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $Z_i=X(t_i)-\mu_X(t_i)$, berlaku $a^\mathsf{T}Ka=\mathbb{E}[(\sum_i a_iZ_i)^2]\geq0$. Gunakan identitas ini untuk memeriksa syarat matriks; determinan minor utama juga tidak negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua waktu, matriksnya $\begin{pmatrix}v_1&amp;c\\c&amp;v_2\end{pmatrix}$, dengan $v_i=\operatorname{Var}(X(t_i))$. Turunkan syarat $v_1,v_2\geq0$ dan $c^2\leq v_1v_2$ dari definit non-negatif. Syarat definit non-negatif memberi $v_1,v_2\geq0$ dan $v_1v_2-c^2\geq0$; misalnya, $v_1=1$, $v_2=4$, dan $c=2$ menghasilkan determinan nol.</p>
  <h4>Batas Cakupan</h4><p>Bahas sifat matriks kovariansi dari proses bermomen kedua pada kumpulan waktu berhingga. Tidak membahas konstruksi proses dari kernel kovariansi atau metode estimasi matriks untuk data empiris.</p>
  <h4>Keterkaitan</h4><p>Sifat ini menggeneralisasi nonnegativitas variansi sesaat dan menghasilkan ketaksamaan Cauchy–Schwarz bagi kovariansi. Untuk autokorelasi, sifat sepadan berlaku pada matriks momen hasil kali.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap setiap entri matriks kovariansi harus nonnegatif; syaratnya berlaku pada bentuk kuadrat. Jangan pula menuntut definit positif, sebab kombinasi linear dapat memiliki variansi nol.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>F. Ketidaksamaan Cauchy-Schwarz untuk Autokorelasi</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Ketidaksamaan Cauchy-Schwarz untuk Autokorelasi dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas universal bagi besar autokorelasi dari momen kuadrat pada dua waktu. Ketaksamaan ini berlaku tanpa stasioneritas dan menjelaskan mengapa korelasi terstandardisasi tidak melebihi satu.</p>
  <h4>Poin bahasan</h4><p>Terapkan Cauchy–Schwarz pada peubah acak $X(t_1)$ dan $X(t_2)$. Bahas batas berdasarkan momen kuadrat serta versi terpusat berdasarkan variansi, termasuk kasus ketika penyebut nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real dengan momen kedua hingga, $R_X(t_1,t_2)=\mathbb{E}[X(t_1)X(t_2)]$. Ketaksamaan yang dicari membatasi nilai mutlak momen hasil kali oleh akar hasil kali momen kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cauchy–Schwarz memberi $|R_X(t_1,t_2)|\leq\sqrt{R_X(t_1,t_1)R_X(t_2,t_2)}$. Untuk proses terpusat, $|C_X(t_1,t_2)|\leq\sqrt{C_X(t_1,t_1)C_X(t_2,t_2)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\mathbb{E}[X(t_1)^2]=4$ dan $\mathbb{E}[X(t_2)^2]=9$, simpulkan $|R_X(t_1,t_2)|\leq6$. Tentukan syarat kesamaan melalui ketergantungan linear hampir pasti kedua peubah acak.</p>
  <h4>Batas Cakupan</h4><p>Gunakan ketaksamaan untuk proses real bermomen kedua, bukan sebagai prosedur estimasi korelasi sampel. Tidak diperlukan stasioneritas; jangan memperluasnya menjadi inferensi statistik atau model deret waktu empiris.</p>
  <h4>Keterkaitan</h4><p>Ketaksamaan merupakan konsekuensi Cauchy–Schwarz dan sejalan dengan syarat definit non-negatif matriks kovariansi dua waktu. Jika variansi positif, pembagian dengan simpangan baku memberi batas korelasi terstandardisasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti momen kuadrat dengan variansi pada batas autokorelasi tak terpusat. Batas korelasi terstandardisasi hanya bermakna bila kedua variansi positif; bila salah satunya nol, tangani kasus itu langsung.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Stasioneritas Kuat (Strict-Sense Stationary / SSS)</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 3 adalah Stasioneritas Kuat (Strict-Sense Stationary / SSS) — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Invariansi Distribusi Bersama terhadap Pergeseran Waktu</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Invariansi Distribusi Bersama terhadap Pergeseran Waktu untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa stasioneritas kuat menuntut hukum probabilitas seluruh vektor pengamatan tetap sama setelah semua waktu digeser, bukan sekadar nilai rata-rata atau kovarians yang tidak berubah.</p>
  <h4>Poin bahasan</h4><p>Bahas invariansi distribusi berdimensi hingga, peran pergeseran bersama pada indeks waktu, serta perbedaan antara kesamaan hukum satu waktu dan kesamaan hukum gabungan beberapa waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses $\{X_t:t\in T\}$, dengan $T=\mathbb Z$ atau $\mathbb R$, SSS berarti bagi setiap $k\ge1$, $t_1,\ldots,t_k\in T$, dan $h$ yang mempertahankan indeks, vektor $(X_{t_1},\ldots,X_{t_k})$ dan $(X_{t_1+h},\ldots,X_{t_k+h})$ berdistribusi sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan syarat sebagai $F_{t_1,\ldots,t_k}(x_1,\ldots,x_k)=F_{t_1+h,\ldots,t_k+h}(x_1,\ldots,x_k)$ untuk semua titik kontinuitas yang sesuai; uji setiap dimensi $k$, bukan hanya $k=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk proses $X_t=Z$ bagi semua $t$, dengan $Z$ peubah acak tetap, periksa bahwa setiap vektor berdimensi $k$ bernilai $(Z,\ldots,Z)$ dan hukumnya tidak berubah oleh pergeseran waktu. Jika $Z\sim\operatorname{Bernoulli}(0,5)$, peluang setiap vektor bernilai $(1,\ldots,1)$ adalah $0,5$, tetap sama setelah pergeseran waktu.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi distribusional dan indeks waktu yang dapat digeser; pembahasan tidak mencakup pengujian empiris SSS, estimasi parameter, atau prosedur statistik deret waktu.</p>
  <h4>Keterkaitan</h4><p>Invariansi ini menjadi dasar sifat marginal pada Subbab C dan kriteria proses Gaussian pada Subbab D; syaratnya lebih kuat daripada stasioneritas lemah yang hanya mengendalikan momen orde satu dan dua.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan invariansi distribusi bersama dengan kestasioneran fungsi distribusi marginal saja; kesamaan hukum setiap $X_t$ tidak menjamin hukum pasangan atau vektor tetap terhadap pergeseran.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Keterkaitan Stasioneritas Orde $n$ dan Orde Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Keterkaitan Stasioneritas Orde $n$ dan Orde Rendah sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa kestasioneran hingga orde tertentu hanya membatasi distribusi gabungan dengan dimensi terbatas, serta bahwa syarat pada orde lebih tinggi mengakibatkan syarat pada semua orde yang lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Uraikan kestasioneran orde $n$, penurunan distribusi berdimensi lebih rendah melalui marginalisasi, dan fakta bahwa kestasioneran pada satu orde tidak otomatis berlaku pada orde yang lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses stasioner orde $n$ jika untuk setiap $1\le k\le n$, waktu $t_1,\ldots,t_k$, dan pergeseran sah $h$, hukum $(X_{t_1},\ldots,X_{t_k})$ sama dengan hukum vektor yang waktunya digeser sebesar $h$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil $k&lt;n$ dan proyeksikan hukum vektor berdimensi $n$ pada $k$ koordinat; invariansi hukum berdimensi $n$ memberi invariansi hukum marginal. Tidak ada implikasi balik ke dimensi $n+1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa stasioner orde tiga mengakibatkan stasioner orde dua dengan mengintegralkan koordinat ketiga dari fungsi distribusi bersama; jelaskan mengapa argumen itu tidak membuktikan stasioner orde empat. Untuk koordinat Bernoulli independen berparameter $0,5$, peluang dua koordinat bernilai satu adalah $0,25$; hasil orde tiga tidak menetapkan hukum orde empat.</p>
  <h4>Batas Cakupan</h4><p>Bahas hanya hierarki distribusi berdimensi hingga; tidak diperlukan syarat momen, keberadaan fungsi kerapatan, atau teorema yang merekonstruksi hukum proses dari sejumlah momen terbatas.</p>
  <h4>Keterkaitan</h4><p>Hierarki ini memperjelas mengapa pemeriksaan mean dan kovarians saja belum membuktikan SSS; hubungan tersebut menjadi penting saat membandingkan proses Gaussian dan non-Gaussian.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut proses stasioner orde $n$ sebagai SSS tanpa memastikan invariansi untuk setiap dimensi hingga; kestasioneran orde rendah tidak mengendalikan ketergantungan orde yang lebih tinggi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Sifat Distribusi Marginal dan Kemerdekaan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Sifat Distribusi Marginal dan Kemerdekaan Waktu dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan konsekuensi SSS bagi distribusi marginal dan membedakannya dari kemerdekaan antarwaktu, yang merupakan sifat hubungan gabungan dan tidak tersirat hanya oleh kestabilan hukum marginal.</p>
  <h4>Poin bahasan</h4><p>Bahas kesamaan hukum $X_t$ untuk seluruh waktu, peran marginalisasi dari distribusi bersama, serta perbedaan antara distribusi marginal yang tetap dan faktor konvolusi hukum gabungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum marginal waktu $t$ ditulis $\mathcal L(X_t)$; SSS mengharuskan $\mathcal L(X_t)=\mathcal L(X_{t+h})$ untuk semua $t,h$ yang sah, tetapi tidak mensyaratkan $X_s$ dan $X_t$ saling bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari invariansi hukum bersama, marginalkan koordinat lain untuk memperoleh $F_{X_t}(x)=F_{X_{t+h}}(x)$. Kemerdekaan memerlukan faktorisasi hukum bersama, misalnya $P(X_s\in A,X_t\in B)=P(X_s\in A)P(X_t\in B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X_t=Z$ bagi semua $t$, semua marginal sama, tetapi pengamatan pada dua waktu identik dan umumnya tidak bebas; periksa kegagalan faktorisasi saat $Z$ tidak konstan. Jika $Z\sim\operatorname{Bernoulli}(0,5)$, maka $P(X_s=1,X_t=1)=0,5$, sedangkan hasil kali marginalnya $0,25$, sehingga kedua pengamatan tidak bebas.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada hukum marginal dan kemerdekaan waktu; tidak mengembangkan ukuran ketergantungan, pencampuran, atau inferensi statistik dari sampel deret waktu.</p>
  <h4>Keterkaitan</h4><p>Sifat marginal merupakan konsekuensi langsung Subbab A, sedangkan contoh proses i.i.d. pada Subbab D memperlihatkan kondisi lebih kuat daripada SSS karena kemerdekaan ditambahkan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan pengamatan bebas hanya karena setiap waktu mempunyai distribusi yang sama; sebaliknya, kemerdekaan tanpa kesamaan distribusi marginal juga belum menjamin SSS.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Proses i.i.d. dan Proses Gaussian Stasioner</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Proses i.i.d. dan Proses Gaussian Stasioner agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali proses i.i.d. sebagai contoh SSS dan memahami bahwa, untuk proses Gaussian, kestasioneran lemah setara dengan SSS karena hukum Gaussian berdimensi hingga ditentukan oleh mean dan kovarians.</p>
  <h4>Poin bahasan</h4><p>Bandingkan invariansi hukum pada barisan i.i.d. dengan kriteria proses Gaussian: mean konstan dan kovarians bergantung hanya pada selisih waktu, dengan syarat seluruh matriks kovarians sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses i.i.d. memiliki peubah $X_t$ yang saling bebas dan berdistribusi sama. Proses Gaussian berarti setiap vektor berdimensi hingga berdistribusi Gaussian, mungkin degenerat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proses Gaussian, SSS berlaku jika $E[X_t]=\mu$ dan $\operatorname{Cov}(X_s,X_t)=C(t-s)$ untuk semua waktu; parameter tersebut menentukan setiap hukum vektor Gaussian.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X_t$ i.i.d. dengan hukum Bernoulli berparameter $p$ tetap, buktikan bahwa hukum setiap vektor adalah hasil kali hukum marginal dan tak berubah oleh pergeseran waktu. Untuk $p=0,5$, peluang vektor tiga komponen semuanya satu ialah $0,125$, dan peluang tersebut tetap sama setelah pergeseran waktu.</p>
  <h4>Batas Cakupan</h4><p>Bahas hanya implikasi distribusional untuk proses i.i.d. dan Gaussian; tidak mencakup estimasi parameter, simulasi numerik, atau analisis spektral proses.</p>
  <h4>Keterkaitan</h4><p>Contoh i.i.d. menggabungkan kesamaan marginal dan kemerdekaan sebagaimana Subbab C; kriteria Gaussian menjelaskan kapan informasi orde dua cukup untuk memperoleh SSS.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan kesetaraan mean-konstan dan kovarians bergantung lag pada proses non-Gaussian; di luar keluarga Gaussian, momen orde dua umumnya tidak menentukan hukum bersama.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Contoh Tandingan Proses Non-SSS yang Tampak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Contoh Tandingan Proses Non-SSS yang Tampak Seimbang menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kecukupan pemeriksaan marginal dengan contoh yang setiap waktu mempunyai hukum sama, tetapi hukum pasangan berubah saat waktu digeser sehingga proses tersebut tidak SSS.</p>
  <h4>Poin bahasan</h4><p>Bangun proses dengan struktur ketergantungan yang bergantung pada paritas waktu; bandingkan hukum berurutan pada pasangan genap-ganjil dan ganjil-genap, meskipun marginalnya seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil pasangan peubah acak $(Z,W)$ dengan marginal sama tetapi hukum gabungannya tidak invariant terhadap pertukaran koordinat; tetapkan $X_{2m}=Z$ dan $X_{2m+1}=W$ untuk $m\in\mathbb Z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap $t$, $\mathcal L(X_t)$ sama dengan marginal $Z$ dan $W$; namun hukum $(X_0,X_1)=\mathcal L(Z,W)$ berbeda dari $(X_1,X_2)=\mathcal L(W,Z)$, sehingga syarat SSS gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih $(Z,W)$ pada $\{0,1,2\}^2$ bermarginal seragam $1/3$ namun tak simetris: $P(Z=0,W=1)=P(Z=1,W=2)=P(Z=2,W=0)=1/3$ (selainnya $0$), sehingga $P(X_0=0,X_1=1)=1/3 \neq P(X_1=0,X_2=1)=0$.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya menunjukkan kegagalan SSS meskipun marginal konstan; tidak dimaksudkan sebagai model empiris, proses Gaussian, atau pembahasan estimasi ketergantungan.</p>
  <h4>Keterkaitan</h4><p>Konstruksi tersebut menegaskan Subbab A dan C: invariansi marginal perlu tetapi tidak cukup, sebab pergeseran waktu juga harus mempertahankan seluruh hukum gabungan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap marginal yang sama pada semua waktu sebagai bukti SSS; periksa pula pasangan dan vektor berdimensi lebih tinggi, serta hindari mengasumsikan hukum gabungan simetris.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Stasioneritas Lemah (Wide-Sense Stationary / WSS)</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 4 adalah Stasioneritas Lemah (Wide-Sense Stationary / WSS) — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi WSS: Rata-Rata Konstan dan Autokorelasi Bergantung Lag</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Definisi WSS: Rata-Rata Konstan dan Autokorelasi Bergantung Lag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria orde dua yang membuat struktur rata-rata dan ketergantungan linear proses tidak berubah terhadap pergeseran waktu, serta membedakan stasioneritas lemah dari asumsi distribusi penuh.</p>
  <h4>Poin bahasan</h4><p>Untuk proses riil berindeks waktu kontinu atau diskret, WSS mensyaratkan momen kedua hingga, rata-rata konstan, dan autokorelasi hanya bergantung pada selisih waktu; lag dapat bernilai negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $X(t)$ dengan $E[X(t)^2]&lt;\infty$, definisikan $m_X(t)=E[X(t)]$ dan $R_X(t,s)=E[X(t)X(s)]$. Proses WSS bila $m_X(t)=\mu$ dan $R_X(t,s)=r_X(t-s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $m_X(t)$ dan $R_X(t,s)$; uji apakah yang pertama konstan dan apakah yang kedua dapat ditulis sebagai fungsi lag. Lalu gunakan $C_X(t,s)=r_X(t-s)-\mu^2$ untuk autokovarians.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=A\cos(\omega t)+B\sin(\omega t)$, dengan $E[A]=E[B]=0$, $E[A^2]=E[B^2]=\sigma^2$ dan $E[AB]=0$, periksa bahwa $m_X(t)=0$ dan $R_X(t,s)=\sigma^2\cos(\omega(t-s))$. Dengan $σ^2=1$, $ω=2$, dan $t-s=\pi/4$, diperoleh $m_X(t)=0$ dan $R_X(t,s)=\sqrt{2}/2$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kriteria momen orde dua dan proses riil dengan waktu kontinu atau diskret. Estimasi empiris, spektrum, serta pemodelan dan inferensi deret waktu tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Autokovarians diperoleh dari autokorelasi dengan mengurangi kuadrat rata-rata. Ketergantungan pada lag menjadi dasar pengenalan struktur WSS bersama, tetapi tidak menyatakan bahwa distribusi proses invarian.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan $R_X(t,s)$ dengan kovarians jika rata-rata bukan nol: $C_X(t,s)=R_X(t,s)-\mu^2$. WSS juga tidak mensyaratkan autokorelasi konstan, melainkan hanya bergantung pada lag.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Hubungan Implisit SSS terhadap WSS dan Syarat Momen Kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Hubungan Implisit SSS terhadap WSS dan Syarat Momen Kedua pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan implikasi stasioneritas ketat terhadap WSS dengan menelusuri syarat integrabilitas yang diperlukan; invariansi distribusi saja tidak menjamin momen yang dipakai dalam definisi WSS tersedia.</p>
  <h4>Poin bahasan</h4><p>SSS berarti distribusi semua vektor $(X(t_1),\ldots,X(t_n))$ invarian terhadap pergeseran waktu. Jika $E[X(t)^2]&lt;\infty$, invariansi ini memberi rata-rata dan momen kedua yang tidak bergantung pada waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>SSS mensyaratkan $(X(t_1+h),\ldots,X(t_n+h))\overset{d}{=}(X(t_1),\ldots,X(t_n))$ untuk semua $n,t_i,h$. WSS memerlukan $E[X(t)^2]&lt;\infty$, $m_X(t)=\mu$, dan $R_X(t,s)=r_X(t-s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari SSS, kesamaan distribusi memberi $E[X(t)]=\mu$ dan $E[X(t)^2]&lt;\infty$ jika momen kedua pada satu waktu hingga. Invariansi distribusi pasangan lalu memberi $R_X(t,s)=r_X(t-s)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $X(t)$ adalah SSS dengan $E[X(0)^2]&lt;\infty$. Tunjukkan bahwa $E[X(t)^2]=E[X(0)^2]$ untuk semua $t$, lalu simpulkan bahwa proses memenuhi syarat momen kedua WSS. Jika $E[X(0)^2]=1$, maka $E[X(t)^2]=1$ untuk setiap $t$; SSS juga menjadikan rata-rata konstan dan autokorelasi bergantung hanya pada lag.</p>
  <h4>Batas Cakupan</h4><p>Implikasi yang dibahas hanya SSS menuju WSS di bawah momen kedua hingga. Kebalikan umumnya tidak berlaku; pembuktian dan karakterisasi proses melalui fungsi karakteristik dibatasi pada pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Hasil ini melengkapi definisi WSS: SSS memberi invariansi distribusi yang lebih kuat, sedangkan WSS hanya mengendalikan rata-rata serta struktur orde dua. Kasus Gaussian menyediakan kebalikan bersyarat.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan WSS dari SSS tanpa memeriksa momen kedua. Distribusi yang stasioner dapat memiliki varians tak hingga, sehingga autokorelasi dalam pengertian momen tidak terdefinisi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Kasus Khusus Proses Gaussian: Ekuivalensi WSS dan SSS</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Kasus Khusus Proses Gaussian: Ekuivalensi WSS dan SSS dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan alasan WSS cukup untuk menyimpulkan SSS pada proses Gaussian, dengan syarat seluruh vektor hingga proses memang Gaussian; kesimpulan ini tidak berlaku bagi proses umum.</p>
  <h4>Poin bahasan</h4><p>Distribusi vektor Gaussian ditentukan sepenuhnya oleh vektor rata-rata dan matriks kovarians. Pada proses Gaussian WSS, keduanya invarian terhadap pergeseran waktu, sehingga distribusi hingga-dimensional juga invarian.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses $X(t)$ Gaussian bila setiap vektor $(X(t_1),\ldots,X(t_n))$ berdistribusi Gaussian. Untuk proses Gaussian dengan momen kedua hingga, WSS dan SSS ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk waktu $t_1,\ldots,t_n$, WSS memberi rata-rata $\mu\mathbf{1}$ dan entri kovarians $C_X(t_i,t_j)=c_X(t_i-t_j)$. Pergeseran semua waktu mempertahankan parameter itu; hukum Gaussian vektornya tetap sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil proses Gaussian dengan $m_X(t)=0$ dan $C_X(t,s)=e^{-|t-s|}$. Tunjukkan parameter setiap vektor tidak berubah saat semua waktu digeser; simpulkan SSS tanpa mengasumsikan independensi. Pada waktu $0$ dan $\log 2$, vektor memiliki rata-rata $(0,0)$ dan matriks kovarians $\begin{pmatrix}1&0,5\\0,5&1\end{pmatrix}$, yang tidak berubah oleh pergeseran bersama.</p>
  <h4>Batas Cakupan</h4><p>Ekuivalensi berlaku bagi proses Gaussian yang seluruh vektor hingga-dimensionalnya Gaussian dan memiliki momen kedua hingga. Proses dengan marginal Gaussian saja belum tentu merupakan proses Gaussian.</p>
  <h4>Keterkaitan</h4><p>Hasil ini memberi kondisi khusus ketika informasi orde dua menentukan hukum hingga-dimensional. Berbeda dari proses umum, pada proses Gaussian WSS tidak kehilangan informasi distribusi yang diperlukan untuk SSS.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap marginal Gaussian cukup untuk menyimpulkan ekuivalensi. Harus Gaussian bersama pada setiap kumpulan waktu; jangan pula menyamakan kovarians yang sama dengan independensi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Contoh Tandingan Proses WSS yang Tidak SSS</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Contoh Tandingan Proses WSS yang Tidak SSS untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun contoh tandingan eksplisit agar terlihat bahwa rata-rata dan autokorelasi yang stasioner tidak mengendalikan bentuk distribusi marginal maupun distribusi hingga-dimensional.</p>
  <h4>Poin bahasan</h4><p>Pada waktu bulat, pilih peubah bebas dengan rata-rata nol dan varians satu, tetapi hukum berbeda menurut paritas waktu. Kovarians antarkomponen tetap nol, sementara distribusi marginal berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n\in\mathbb Z$, ambil peubah bebas $X_n$: jika $n$ genap, $P(X_n=\pm1)=1/2$; jika ganjil, $P(X_n=0)=1/2$ dan $P(X_n=\pm\sqrt2)=1/4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedua hukum memberi $E[X_n]=0$ dan $E[X_n^2]=1$. Kebebasan memberi $R_X(n,m)=0$ untuk $n\ne m$, sedangkan $R_X(n,n)=1$; jadi $R_X(n,m)=\mathbf{1}_{\{n=m\}}$ bergantung hanya pada lag.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi bahwa $P(X_0=0)=0$, tetapi $P(X_1=0)=1/2$. Karena distribusi satu waktu berubah oleh pergeseran satu langkah, proses tidak SSS meskipun memenuhi kedua syarat WSS.</p>
  <h4>Batas Cakupan</h4><p>Contoh memakai indeks $\mathbb Z$ dan peubah bebas; kesimpulan hanya menegaskan WSS tidak mengimplikasikan SSS. Tidak diperlukan model transisi Markov atau analisis empiris.</p>
  <h4>Keterkaitan</h4><p>Contoh ini melengkapi implikasi SSS menuju WSS dengan menunjukkan bahwa arah balik gagal pada proses non-Gaussian. Perbedaan muncul pada distribusi, bukan pada rata-rata atau kovarians.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut proses ini tidak WSS hanya karena hukum marginal berganti. WSS memeriksa momen orde dua, sedangkan perubahan peluang $P(X_n=0)$ membuktikan kegagalan SSS.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Stasioneritas Lemah Bersama (Jointly WSS) Dua Proses</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Stasioneritas Lemah Bersama (Jointly WSS) Dua Proses sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas kriteria orde dua dari satu proses ke pasangan proses, dengan memperhitungkan kovarians silang yang mengukur hubungan linear antarproses pada berbagai jeda waktu.</p>
  <h4>Poin bahasan</h4><p>Dua proses WSS secara terpisah belum tentu jointly WSS. Selain rata-rata dan autokorelasi masing-masing, kovarians silang harus bergantung hanya pada selisih waktu dengan urutan proses yang ditetapkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses $X(t),Y(t)$ jointly WSS bila keduanya bermomen kedua hingga, rata-ratanya konstan, fungsi $R_{XX},R_{YY}$ bergantung pada lag, dan $R_{XY}(t,s)=E[X(t)Y(s)]=r_{XY}(t-s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji $m_X,m_Y$ konstan, lalu periksa $R_{XX}(t,s)$, $R_{YY}(t,s)$, dan $R_{XY}(t,s)$ sebagai fungsi $t-s$. Kovarians silang memenuhi $C_{XY}(t,s)=r_{XY}(t-s)-\mu_X\mu_Y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $Y(t)=X(t-a)$ untuk konstanta $a$ dan $X$ WSS, hitung $R_{XY}(t,s)=R_X(t-a-s)$. Periksa bahwa ekspresi hanya bergantung pada $t-s$, sehingga pasangan itu jointly WSS. Ambil $X(t)=A\cos t+B\sin t$, dengan $A,B$ independen, bermedia nol dan bervarians satu, serta $a=1$; pada $t-s=0$, $R_{XY}=\tfrac12\cos 1$.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada dua proses dan syarat momen orde dua bersama. Spektrum silang, estimasi korelasi sampel, serta inferensi hubungan empiris antarseri tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Joint WSS menjadi landasan untuk mempelajari kombinasi linear proses dan kovarians silang. Sifat ini lebih kuat daripada WSS masing-masing karena mengendalikan hubungan antarkomponen.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan joint WSS hanya dari WSS setiap proses: kovarians silang masih dapat bergantung pada waktu absolut. Pastikan urutan dalam $R_{XY}(t,s)$ konsisten saat menentukan lag.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sifat Aljabar dan Geometris Fungsi Autokorelasi WSS</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 5 adalah Sifat Aljabar dan Geometris Fungsi Autokorelasi WSS — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Sifat Simetri Genap $R_X(-\tau) = R_X(\tau)$</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Sifat Simetri Genap $R_X(-\tau) = R_X(\tau)$ dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan simetri genap autokorelasi proses WSS bernilai real, sehingga nilai korelasi pada lag positif dan negatif sama; sifat ini menjadi pemeriksaan dasar bagi rumus dan grafik autokorelasi.</p>
  <h4>Poin bahasan</h4><p>Tinjau pertukaran urutan waktu pada hasil kali dua peubah acak, lalu gunakan keseragaman momen terhadap pergeseran waktu. Bedakan kasus real dari proses kompleks yang memenuhi simetri konjugat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real dengan momen kedua hingga, definisikan $R_X(\tau)=\mathbb{E}[X(t)X(t+\tau)]$; pada WSS, nilai tersebut tidak bergantung pada $t$, dan $\tau\in\mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan komutativitas perkalian dan invariansi pergeseran, $R_X(-\tau)=\mathbb{E}[X(t)X(t-\tau)]=\mathbb{E}[X(t+\tau)X(t)]=R_X(\tau)$; langkah ini memerlukan proses real.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X(\tau)=e^{-a|\tau|}$ dengan $a&gt;0$, verifikasi kesamaan pada $\tau$ dan $-\tau$. Latihan: uji paritas $R_X(\tau)=\cos(\omega_0\tau)$ dan jelaskan peran nilai real. Untuk $a=2$ dan $\tau=\log 2$, diperoleh $R_X(\tau)=R_X(-\tau)=e^{-2\log 2}=0,25$.</p>
  <h4>Batas Cakupan</h4><p>Bahasan terbatas pada autokorelasi proses WSS bermomen kedua hingga; tidak membahas estimasi autokorelasi dari data, proses Markov stasioner, atau model deret waktu empiris.</p>
  <h4>Keterkaitan</h4><p>Simetri genap membantu menentukan bentuk spektrum real melalui transformasi Fourier dan melengkapi batas lag nol serta sifat definit non-negatif yang dibahas pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan simetri genap untuk proses kompleks tanpa konjugasi: bentuk umumnya $R_X(-\tau)=\overline{R_X(\tau)}$. Jangan pula menganggap simetri saja cukup menjamin fungsi menjadi autokorelasi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Batas Maksimum pada Lag Nol $R_X(0) \ge |R_X(\tau)|$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Batas Maksimum pada Lag Nol $R_X(0) \ge |R_X(\tau)|$ agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan batas bahwa besar autokorelasi tidak melampaui nilai pada lag nol untuk proses WSS bermomen kedua hingga; hasil ini memberi batas universal bagi korelasi pada setiap jeda waktu.</p>
  <h4>Poin bahasan</h4><p>Gunakan ketaksamaan Cauchy–Schwarz pada pasangan $X(t)$ dan $X(t+\tau)$, lalu manfaatkan kesamaan momen kedua akibat WSS. Jelaskan kondisi khusus ketika batas dicapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real WSS, $R_X(\tau)=\mathbb{E}[X(t)X(t+\tau)]$ dan $R_X(0)=\mathbb{E}[X(t)^2]\ge 0$; asumsi momen kedua hingga berlaku pada setiap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cauchy–Schwarz memberi $|R_X(\tau)|\le\sqrt{\mathbb{E}[X(t)^2]\mathbb{E}[X(t+\tau)^2]}=R_X(0)$, untuk setiap $\tau\in\mathbb{R}$; bila $R_X(0)=0$, semua nilai $R_X$ nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X(\tau)=\sigma^2e^{-a|\tau|}$, dengan $a&gt;0$ dan $\sigma^2\ge0$, periksa bahwa $|R_X(\tau)|\le R_X(0)=\sigma^2$. Latihan: tentukan lag saat kesamaan terjadi. Kesamaan terjadi pada $\tau=0$ jika $\sigma^2>0$, sebab $e^{-a|\tau|}=1$ hanya saat itu; jika $\sigma^2=0$, kesamaan berlaku untuk semua lag.</p>
  <h4>Batas Cakupan</h4><p>Ketaksamaan berlaku bagi autokorelasi WSS dengan momen kedua berhingga; subbab ini tidak menaksir batas dari sampel dan tidak menyatakan bahwa setiap fungsi yang memenuhi batas adalah autokorelasi.</p>
  <h4>Keterkaitan</h4><p>Batas lag nol sejalan dengan varians atau daya rata-rata proses, serta konsisten dengan sifat definit non-negatif. Untuk proses bermean tak nol, $R_X(0)$ mencakup kontribusi kuadrat rata-rata.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis $R_X(\tau)\le R_X(0)$ sebagai satu-satunya batas untuk proses yang dapat berkorelasi negatif; bentuk yang tepat ialah $|R_X(\tau)|\le R_X(0)$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Sifat Definit Non-Negatif Fungsi $R_X(\tau)$</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Sifat Definit Non-Negatif Fungsi $R_X(\tau)$ menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa matriks yang dibentuk dari nilai autokorelasi pada sejumlah waktu selalu definit non-negatif; syarat ini membatasi bentuk fungsi yang mungkin menjadi autokorelasi WSS.</p>
  <h4>Poin bahasan</h4><p>Susun kombinasi linear peubah proses, hitung ekspektasi kuadrat modulusnya, dan nyatakan hasil sebagai bentuk kuadratik matriks. Perhatikan pilihan waktu dan koefisien yang bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $R_X$ disebut definit non-negatif bila untuk setiap $n$, waktu $t_1,\ldots,t_n$ dan koefisien kompleks $c_1,\ldots,c_n$, berlaku ketaksamaan bentuk kuadratik autokorelasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proses real WSS, $\sum_{j,k=1}^n c_j\overline{c_k}R_X(t_j-t_k)=\mathbb{E}|\sum_j c_jX(t_j)|^2\ge0$. Identitas ini langsung membuktikan syarat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil dua waktu dengan selisih $\tau$ dan koefisien $1,-1$; diperoleh $2[R_X(0)-R_X(\tau)]\ge0$. Latihan: bentuk matriks untuk tiga waktu dan uji vektor koefisien. Untuk tiga waktu berjarak sama, matriksnya ialah $\begin{pmatrix}R_X(0)&R_X(\tau)&R_X(2\tau)\\R_X(\tau)&R_X(0)&R_X(\tau)\\R_X(2\tau)&R_X(\tau)&R_X(0)\end{pmatrix}$; jika semua entri bernilai $1$, koefisien $(1,-1,0)$ memberi hasil kuadrat $0$.</p>
  <h4>Batas Cakupan</h4><p>Syarat ini adalah syarat perlu bagi autokorelasi WSS; pembahasan tidak mencakup teorema representasi spektral atau prosedur lengkap untuk membangun proses dari fungsi yang diberikan.</p>
  <h4>Keterkaitan</h4><p>Kasus dua waktu menghasilkan batas lag nol, sedangkan pilihan waktu berjarak sama memberi matriks Toeplitz. Sifat ini juga mendasari keterkaitan autokorelasi dengan spektrum non-negatif.</p>
  <h4>Kesalahan umum</h4><p>Jangan menguji hanya $R_X(\tau)\ge0$ untuk setiap lag; autokorelasi dapat bernilai negatif. Yang harus non-negatif ialah setiap bentuk kuadratik pada kumpulan waktu dan koefisien.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi Autokorelasi: Komponen Rata-Rata dan Kovariansi</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Dekomposisi Autokorelasi: Komponen Rata-Rata dan Kovariansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kontribusi rata-rata tetap dan kovariansi pada autokorelasi proses WSS, agar nilai pada lag nol serta hubungan dengan fluktuasi terhadap rata-rata ditafsirkan secara tepat.</p>
  <h4>Poin bahasan</h4><p>Tuliskan $X(t)=m_X+[X(t)-m_X]$, uraikan hasil kali dan gunakan bahwa komponen terpusat bermakna nol. Bedakan autokorelasi dari kovariansi, terutama saat rata-rata tidak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses WSS real, $m_X=\mathbb{E}[X(t)]$ konstan dan $C_X(\tau)=\mathbb{E}[(X(t)-m_X)(X(t+\tau)-m_X)]$; keduanya terdefinisi bila momen kedua berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi hasil kali memberi $R_X(\tau)=m_X^2+C_X(\tau)$; khususnya $R_X(0)=m_X^2+C_X(0)=m_X^2+\operatorname{Var}(X(t))$. Untuk rata-rata nol, $R_X=C_X$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $m_X=2$ dan $C_X(\tau)=3e^{-a|\tau|}$, maka $R_X(\tau)=4+3e^{-a|\tau|}$ dan $R_X(0)=7$. Latihan: hitung autokorelasi saat lag menuju tak hingga.</p>
  <h4>Batas Cakupan</h4><p>Dekomposisi ini berlaku bagi proses WSS dengan rata-rata konstan; tidak membahas estimasi rata-rata dan kovariansi dari data atau asumsi ergodik yang diperlukan untuk mengganti ekspektasi dengan rata-rata waktu.</p>
  <h4>Keterkaitan</h4><p>Komponen konstan $m_X^2$ memengaruhi lag nol dan perilaku autokorelasi, sedangkan kovariansi mengukur ketergantungan fluktuasi. Pembedaan ini penting saat membahas periodisitas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan $R_X(0)$ dengan varians kecuali $m_X=0$; secara umum $R_X(0)=\operatorname{Var}(X(t))+m_X^2$. Kovariansi dan autokorelasi berbeda sebesar $m_X^2$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Konvolusi dan Transformasi Linear terhadap $R_X(\tau)$</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Konvolusi dan Transformasi Linear terhadap $R_X(\tau)$ pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penyaringan linear mengubah autokorelasi melalui konvolusi, dengan syarat yang menjamin pertukaran integral dan ekspektasi; hasilnya menghubungkan operasi pada proses dengan fungsi korelasinya.</p>
  <h4>Poin bahasan</h4><p>Untuk masukan WSS dan respons impuls deterministik, ekspansikan hasil kali keluaran sebagai integral ganda. Gunakan invariansi waktu masukan untuk memperoleh rumus konvolusi, termasuk konvensi lag.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $Y(t)=\int h(u)X(t-u)\,du$ dan $R_X(\tau)=\mathbb{E}[X(t)X(t+\tau)]$. Ambil $h$ terintegralkan dan asumsi integrabilitas yang membolehkan pertukaran integral serta ekspektasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proses real WSS, $R_Y(\tau)=\iint h(u)h(v)R_X(\tau+u-v)\,du\,dv$. Rumus ini mengikuti langsung dari definisi; bentuknya dapat ditulis sebagai konvolusi dengan respons dan cerminnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $Y(t)=X(t)+aX(t-\Delta)$, perluas definisi memperoleh $R_Y(\tau)=(1+a^2)R_X(\tau)+a[R_X(\tau+\Delta)+R_X(\tau-\Delta)]$. Latihan: periksa simetri hasilnya. Dengan $a=1$, $\Delta=\ln 2$, dan $R_X(\tau)=e^{-|\tau|}$, diperoleh $R_Y(0)=2+2e^{-\ln 2}=3$, sedangkan simetri $R_Y(\tau)=R_Y(-\tau)$ mengikuti langsung dari rumus.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup penyaringan linear tak berubah waktu pada proses WSS di bawah syarat integrabilitas; tidak mencakup desain filter, analisis spektrum rinci, atau estimasi empiris respons sistem.</p>
  <h4>Keterkaitan</h4><p>Konvolusi mempertahankan WSS untuk keluaran apabila integral terdefinisi, dan sifat definit non-negatif keluaran tetap berlaku. Di ranah frekuensi, hubungan ini berkaitan dengan pengalian spektrum oleh kuadrat respons.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan salah satu integral atau mengganti $R_X(\tau+u-v)$ dengan argumen yang tidak konsisten terhadap definisi $Y(t)$. Periksa konvensi lag sebelum menulis rumus konvolusi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>F. Periodisitas Autokorelasi dan Proses Mean-Square Periodik</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Periodisitas Autokorelasi dan Proses Mean-Square Periodik dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan periodisitas autokorelasi dengan proses mean-square periodik, serta membedakan periodisitas fungsi korelasi dari periodisitas lintasan yang terjadi hampir pasti.</p>
  <h4>Poin bahasan</h4><p>Definisikan periodisitas dalam norma kuadrat rata-rata, lalu turunkan periodisitas autokorelasi dari kesamaan peubah pada waktu yang berselisih satu periode. Tegaskan batas implikasi arah sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses mean-square periodik dengan periode $T&gt;0$ memenuhi $\mathbb{E}|X(t+T)-X(t)|^2=0$ untuk setiap $t$. Untuk proses WSS real, autokorelasi didefinisikan sebagai $R_X(\tau)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesamaan mean-square memberi $X(t+T)=X(t)$ dalam ruang $L^2$, sehingga $R_X(\tau+T)=R_X(\tau)$ untuk semua $\tau$. Periodisitas $R_X$ saja tidak menjamin proses periodik mean-square.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=A\cos(\omega_0t)+B\sin(\omega_0t)$, dengan koefisien acak bermomen kedua, periode $T=2\pi/\omega_0$ berlaku pada lintasan dan karenanya dalam mean square. Periksa kasus $\omega_0&gt;0$. Untuk $\omega_0=1$, periode lintasan dan mean-square ialah $T=2\pi$; nilai ini positif dan memenuhi $\omega_0>0$.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan berfokus pada periodisitas mean-square dan autokorelasi; tidak mengkaji periodisitas hampir pasti secara umum, proses siklostasioner, atau estimasi periodisitas dari data deret waktu.</p>
  <h4>Keterkaitan</h4><p>Periodisitas autokorelasi berhubungan dengan struktur spektral garis pada contoh harmonik, sedangkan dekomposisi rata-rata dan kovariansi membantu mengenali kontribusi komponen deterministik dan acak.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan periodisitas $R_X$ dengan periodisitas lintasan atau periodisitas mean-square proses. Implikasi dari proses ke autokorelasi berlaku, tetapi arah balik memerlukan asumsi tambahan.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 9–10; Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Katalog Model Proses Stasioner Diskret dan Kontinu</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 6 adalah Katalog Model Proses Stasioner Diskret dan Kontinu — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Derau Putih Diskret (White Noise) dan Sifat Delta Kronecker</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Derau Putih Diskret (White Noise) dan Sifat Delta Kronecker untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan derau putih diskret dari derau berdistribusi tertentu, serta menurunkan fungsi autokovariansnya melalui sifat delta Kronecker tanpa mengasumsikan independensi jika yang diketahui hanya ketakberkorelasian.</p>
  <h4>Poin bahasan</h4><p>Bahas rerata konstan, varians hingga, dan kovarians nol pada lag taknol; bedakan derau putih lemah dari derau putih Gaussian, yang komponennya independen. Tegaskan bahwa putih merujuk pada struktur kovarians, bukan bentuk distribusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Derau putih lemah \(\{W_n\}\) memenuhi \(\mathbb E W_n=0\) dan \(\operatorname{Cov}(W_n,W_m)=\sigma^2\delta_{nm}\), dengan \(\sigma^2&lt;\infty\). Delta Kronecker \(\delta_{nm}\) bernilai satu jika \(n=m\), dan nol selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari definisi, fungsi autokovariansnya ialah \(\gamma_W(k)=\sigma^2\delta_{k0}\). Untuk kombinasi linear berhingga \(Y_n=\sum_j a_jW_{n-j}\), gunakan kovarians pasangan dan delta untuk memperoleh \(\operatorname{Var}(Y_n)=\sigma^2\sum_j a_j^2\).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil \(W_n\) saling independen dengan distribusi Bernoulli terpusat dan varians \(\sigma^2\); tunjukkan bahwa prosesnya putih tetapi tidak Gaussian. Latihan: hitung varians \(W_n+2W_{n-1}\) dan autokovariansnya pada lag satu. Karena $W_n$ bernilai $\pm\sigma$ dengan peluang sama, varians $W_n+2W_{n-1}$ adalah $5\sigma^2$, sedangkan autokovariansnya pada lag satu ialah $2\sigma^2$.</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada derau putih diskret dalam pengertian momen orde dua dan transformasi linear berhingga. Tidak dibahas pembangkitan derau, inferensi spektral empiris, atau estimasi parameter dari data deret waktu.</p>
  <h4>Keterkaitan</h4><p>Delta Kronecker menjadi alat dasar untuk menghitung kovarians keluaran MA(q) dan solusi AR(1) yang digerakkan inovasi putih. Konsep ini juga menyiapkan perbandingan dengan korelasi yang meluruh pada proses kontinu.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa komponen derau putih selalu independen: ketakberkorelasian saja tidak cukup, kecuali dengan asumsi tambahan seperti Gaussian bersama. Jangan pula menyamakan autokovarians nol pada lag taknol dengan varians nol.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>B. Proses Rata-Rata Bergerak MA(q) Orde Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Proses Rata-Rata Bergerak MA(q) Orde Berhingga sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendefinisikan MA(q) sebagai kombinasi linear berhingga derau putih, membuktikan kestasioneran orde dua, dan menghitung fungsi autokovarians dengan memperhitungkan indeks koefisien yang benar.</p>
  <h4>Poin bahasan</h4><p>Uraikan peran koefisien hingga, inovasi ber-mean nol dan varians hingga, serta dukungan autokovarians yang terbatas pada lag \(|k|\le q\). Bedakan representasi MA(q) dari klaim bahwa prosesnya Gaussian.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk koefisien real \(b_0,\ldots,b_q\), definisikan \(X_n=\mu+\sum_{j=0}^q b_jW_{n-j}\), dengan \(W_n\) derau putih ber-mean nol dan varians \(\sigma^2\). Orde \(q\) ialah lag terbesar yang koefisiennya tidak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kovarians pada lag \(k\ge0\) ialah \(\gamma_X(k)=\sigma^2\sum_{j=0}^{q-k}b_jb_{j+k}\) untuk \(k\le q\), dan nol untuk \(k&gt;q\); gunakan \(\gamma_X(-k)=\gamma_X(k)\). Varians adalah \(\sigma^2\sum_{j=0}^q b_j^2\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(X_n=W_n+\theta W_{n-1}\), peroleh \(\gamma_X(0)=\sigma^2(1+\theta^2)\), \(\gamma_X(1)=\theta\sigma^2\), dan nol untuk \(|k|&gt;1\). Latihan: ulangi perhitungan untuk MA(2) dengan koefisien umum. Sebagai contoh MA(2), ambil $\sigma^2=1$ dan $(b_0,b_1,b_2)=(1,2,1)$; maka $\gamma_X(0)=6$, $\gamma_X(1)=4$, $\gamma_X(2)=1$, dan $\gamma_X(k)=0$ untuk $|k|>2$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup MA berhingga sebagai model probabilistik teoretis dan autokovarians analitisnya. Tidak mencakup pencocokan model pada data, pemilihan orde, ataupun estimasi deret waktu statistik empiris lanjut.</p>
  <h4>Keterkaitan</h4><p>MA(q) memperlihatkan bagaimana delta Kronecker pada kovarians inovasi menghasilkan autokovarians keluaran yang hanya memiliki dukungan berhingga. Model ini menjadi pembanding langsung bagi autokovarians AR(1) yang meluruh.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan suku koefisien yang tumpang tindih saat mengalikan dua penjumlahan; itulah asal batas \(q-k\). Jangan menyatakan kovarians nol untuk semua lag selain nol, karena MA(q) umumnya berkorelasi hingga lag \(q\).</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>C. Proses Autoregresif AR(1) dan Syarat Kestasioneran $|\phi| &lt; 1$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Proses Autoregresif AR(1) dan Syarat Kestasioneran $|\phi| &lt; 1$ dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa \(|\phi|&lt;1\) menghasilkan solusi stasioner AR(1), serta menurunkan rerata, varians, dan autokovariansnya dengan asumsi inovasi yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Bahas persamaan rekursif, representasi kausal sebagai deret inovasi, dan peluruhan autokorelasi geometrik. Bedakan syarat stasioneritas solusi kausal dari kasus batas atau nilai \(|\phi|&gt;1\).</p>
  <h4>Definisi &amp; notasi</h4><p>Model AR(1) ialah \(X_n-c=\phi(X_{n-1}-c)+W_n\), dengan \(W_n\) derau putih ber-mean nol dan varians \(\sigma^2\). Parameter \(c\) menjadi rerata stasioner bila solusi stasioner ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk \(|\phi|&lt;1\), tulis \(X_n-c=\sum_{j=0}^{\infty}\phi^jW_{n-j}\). Maka \(\operatorname{Var}(X_n)=\sigma^2/(1-\phi^2)\) dan \(\gamma(k)=\sigma^2\phi^{|k|}/(1-\phi^2)\); syarat konvergensi deret ialah \(|\phi|&lt;1\).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(\phi=1/2\) dan \(\sigma^2=4\), varians stasioner adalah \(16/3\) dan \(\gamma(2)=4/3\). Latihan: tentukan autokorelasi pada lag \(k\), lalu jelaskan perubahan tanda saat \(\phi&lt;0\).</p>
  <h4>Batas Cakupan</h4><p>Kajian dibatasi pada AR(1) dengan inovasi putih dan kestasioneran orde dua; distribusi Gaussian hanya diperlukan bila dibahas kestasioneran ketat melalui asumsi tambahan. Tidak dibahas estimasi, diagnostik, atau model AR berorde lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Representasi AR(1) sebagai jumlah takhingga inovasi menghubungkan derau putih dengan proses berkorelasi. Peluruhan geometriknya kontras dengan autokovarians MA(q) yang tepat nol setelah lag berhingga.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut \(\phi=1\) stasioner karena persamaan memiliki rerata tetap; varians solusi akumulatif tidak hingga. Jangan pula memakai rumus varians \(\sigma^2/(1-\phi^2)\) ketika \(|\phi|\ge1\).</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>D. Sinyal Kosinus dengan Fase Acak Seragam</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Sinyal Kosinus dengan Fase Acak Seragam agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa kosinus beramplitudo tetap dengan fase seragam acak merupakan proses stasioner, serta menghitung autokovariansnya dan mengenali perbedaan domain waktu diskret dan kontinu.</p>
  <h4>Poin bahasan</h4><p>Tekankan bahwa pengacakan fase, bukan amplitudo, membuat distribusi tidak berubah oleh pergeseran waktu. Bahas rerata nol, kovarians osilatori, dan kondisi frekuensi bila waktu diskret dipandang modulo periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil \(X(t)=A\cos(\omega t+\Theta)\), dengan \(A\) tetap dan \(\Theta\sim\operatorname{Unif}[0,2\pi)\). Untuk waktu diskret, ganti \(t\) dengan \(n\in\mathbb Z\); fase tetap seragam pada lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi terhadap fase seragam memberi \(\mathbb E X(t)=0\) dan \(\mathbb E[X(t)X(s)]=(A^2/2)\cos(\omega(t-s))\). Jadi \(\gamma(\tau)=(A^2/2)\cos(\omega\tau)\) dan variansnya \(A^2/2\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(A=3\), variansnya \(9/2\); jika \(\omega\tau=\pi/3\), autokovariansnya \(9/4\). Latihan: tunjukkan bahwa fase yang digeser sebesar \(\omega h\) tetap seragam setelah pergeseran waktu \(h\).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memakai fase seragam dan amplitudo deterministik, serta menilai stasioneritas melalui distribusi bersama atau momen orde dua. Tidak mencakup spektrum empiris, modulasi acak, atau inferensi parameter sinyal.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menunjukkan bahwa autokovarians dapat berosilasi dan tidak harus meluruh agar proses stasioner. Dibandingkan MA(q), korelasinya tidak terpotong; dibandingkan AR(1), nilainya tidak meluruh geometrik.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kosinus dengan fase tetap stasioner: reratanya umumnya berubah terhadap waktu. Jangan pula menyebut fase seragam sebagai fase Gaussian; keseragaman pada lingkaranlah yang menjamin invariansi terhadap pergeseran fase.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>E. Proses Telegraf Acak (Random Telegraph Signal)</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Proses Telegraf Acak (Random Telegraph Signal) menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memodelkan sinyal telegraf acak simetris sebagai proses dua-keadaan yang berganti tanda, lalu menentukan rerata, varians, dan autokovariansnya berdasarkan laju pembalikan.</p>
  <h4>Poin bahasan</h4><p>Bahas amplitudo tetap, keadaan awal seimbang, dan pembalikan tanda pada waktu acak dengan laju \(\lambda\). Hubungkan korelasi dengan paritas jumlah pembalikan, tanpa mengembangkan teori rantai Markov stasioner.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk \(t\in\mathbb R\), definisikan \(X(t)=A S(t)\), dengan \(S(t)\in\{-1,1\}\). Tanda awal dipilih sama peluang dan pembalikan terjadi menurut proses Poisson berintensitas \(\lambda&gt;0\), independen dari tanda awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah pembalikan pada selang panjang \(|\tau|\) berdistribusi Poisson berparameter \(\lambda|\tau|\). Karena produk tanda bernilai \((-1)^N\), diperoleh \(\gamma(\tau)=A^2\mathbb E[(-1)^N]=A^2e^{-2\lambda|\tau|}\), dengan rerata nol dan varians \(A^2\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(A=2\) dan \(\lambda=1\), variansnya \(4\), sedangkan \(\gamma(\tau)=4e^{-2|\tau|}\). Latihan: tentukan autokorelasi pada jeda \(\tau=\ln 2/2\) dan jelaskan pengaruh kenaikan laju pembalikan.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada sinyal simetris dengan amplitudo tetap dan pembalikan berintensitas konstan, termasuk momen dan autokovariansnya. Tidak membahas proses Poisson kompaun, rantai Markov stasioner, atau inferensi statistik dari rekaman.</p>
  <h4>Keterkaitan</h4><p>Autokovarians eksponensialnya menghubungkan peristiwa pembalikan diskret dengan proses kontinu berwaktu. Bentuk peluruhan menyerupai AR(1), tetapi di sini waktu kontinu dan nilai proses hanya \(\pm A\).</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai \(e^{-\lambda|\tau|}\): korelasi bergantung pada paritas jumlah pembalikan dan menghasilkan faktor \(2\lambda\). Tanpa peluang tanda awal yang seimbang, rerata nol dan bentuk stasioner yang dinyatakan tidak berlaku.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Ross (2019), Bab 5 (proses Poisson dan telegraf acak); Resnick (2005), Bab 4.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Proses Stasioner Gaussian dan Ornstein-Uhlenbeck</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 7 adalah Proses Stasioner Gaussian dan Ornstein-Uhlenbeck — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Struktur Kovariansi Proses Gaussian Stasioner</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Struktur Kovariansi Proses Gaussian Stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa hukum proses Gaussian stasioner ditentukan oleh momen orde satu dan dua, serta menghubungkan kovariansi yang hanya bergantung pada selisih waktu dengan stasioneritas ketat.</p>
  <h4>Poin bahasan</h4><p>Bahas rataan konstan, kovariansi sebagai fungsi jeda, simetri dan definit non-negatif, serta implikasi khusus Gaussian: stasioner orde dua mengakibatkan stasioner ketat melalui kesamaan distribusi berdimensi hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses real $X(t)$ Gaussian bila setiap vektor $(X(t_1),\ldots,X(t_n))$ berdistribusi normal multivariat. Stasioner orde dua berarti $E[X(t)]=\mu$ dan $\operatorname{Cov}(X(t),X(s))=C(t-s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $C(\tau)=\operatorname{Cov}(X(t+\tau),X(t))$, berlaku $C(-\tau)=C(\tau)$ dan $C(0)\geq0$. Periksa definit non-negatif: $\sum_{i,j}a_i a_j C(t_i-t_j)\geq0$ untuk setiap pilihan hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $C(\tau)=\sigma^2e^{-\alpha|\tau|}$ dengan $\alpha&gt;0$, tunjukkan kesimetrian dan definit non-negatif, lalu tentukan distribusi $(X(t_1),X(t_2))$ dari rataan bersama dan matriks kovariansnya. Ambil rataan nol, $\sigma^2=\alpha=1$, serta $t_1=0$ dan $t_2=\log 2$; maka $(X(t_1),X(t_2))\sim N_2\!\left((0,0),\begin{pmatrix}1&0,5\\0,5&1\end{pmatrix}\right)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada karakterisasi teoritis proses Gaussian stasioner dan kovariansinya; tidak membahas pembuktian konstruksi lintasan, inferensi parameter dari data, atau stasioneritas rantai Markov.</p>
  <h4>Keterkaitan</h4><p>Struktur ini menjadi landasan untuk model Ornstein–Uhlenbeck dan distribusi bersyarat Gaussian. Konsep kovariansi sebagai fungsi jeda juga menghubungkan bab ini dengan autokorelasi proses stasioner sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan stasioneritas orde dua dengan stasioneritas ketat untuk proses umum; kesetaraan itu memerlukan asumsi Gaussian. Fungsi simetris saja juga belum cukup menjadi kovariansi: definit non-negatif tetap wajib.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>B. Proses Ornstein-Uhlenbeck sebagai Solusi Stasioner</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Proses Ornstein-Uhlenbeck sebagai Solusi Stasioner pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan solusi Ornstein–Uhlenbeck yang stasioner dari persamaan diferensial stokastik, dengan menegaskan syarat parameter dan distribusi awal yang menghasilkan kestabilan distribusi sepanjang waktu.</p>
  <h4>Poin bahasan</h4><p>Uraikan gaya pemulih menuju rataan, pengaruh derau Brownian, solusi faktor pengintegrasi, serta peran distribusi awal normal stasioner yang independen dari kenaikan Brownian sesudah waktu awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\alpha&gt;0$, proses memenuhi $dX_t=-\alpha(X_t-\mu)dt+\sqrt{2\alpha\sigma^2}\,dW_t$. Solusi stasioner memiliki $X_t\sim N(\mu,\sigma^2)$ dan lintasan kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi dari waktu $s$ ialah $X_t=\mu+e^{-\alpha(t-s)}(X_s-\mu)+\sqrt{2\alpha\sigma^2}\int_s^t e^{-\alpha(t-u)}dW_u$, untuk $t\geq s$; varians integral menyeimbangkan peluruhan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $X_0\sim N(\mu,\sigma^2)$ independen dari $W$. Hitung $E[X_t]$ dan $\operatorname{Var}(X_t)$ dari solusi, lalu verifikasi keduanya tetap $\mu$ dan $\sigma^2$ untuk setiap $t\geq0$. Sebagai contoh, ambil $\mu=1$, $\sigma^2=4$, dan $\alpha=2$; untuk setiap $t\geq0$, hasilnya tetap $E[X_t]=1$ dan $\operatorname{Var}(X_t)=4$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup solusi linear dan hukum stasionernya, bukan teori umum persamaan diferensial stokastik, pembuktian keberadaan kuat untuk koefisien umum, atau pemodelan data finansial.</p>
  <h4>Keterkaitan</h4><p>Solusi integral menghasilkan kovariansi eksponensial dan transisi Gaussian, sehingga menghubungkan persamaan stokastik dengan subbab autokorelasi serta prediksi bersyarat pada proses Ornstein–Uhlenbeck.</p>
  <h4>Kesalahan umum</h4><p>Jika $\alpha\leq0$, argumen kestabilan dan distribusi stasioner tersebut tidak berlaku. Jangan menganggap sembarang nilai awal menghasilkan proses stasioner; nilai awal harus berdistribusi $N(\mu,\sigma^2)$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>C. Fungsi Autokorelasi Eksponensial $R_X(\tau) = \sigma^2 e^{-\alpha|\tau|}$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Fungsi Autokorelasi Eksponensial $R_X(\tau) = \sigma^2 e^{-\alpha|\tau|}$ dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bentuk eksponensial autokovariansi Ornstein–Uhlenbeck, menafsirkan parameter laju peluruhan, dan membedakan kovariansi dari fungsi korelasi yang telah dinormalisasi.</p>
  <h4>Poin bahasan</h4><p>Bahas nilai pada jeda nol, simetri terhadap jeda, peluruhan saat besar jeda meningkat, skala waktu korelasi, serta kaitan rumus dengan parameter difusi dan laju pemulihan proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses bermean nol, tulis $R_X(\tau)=E[X(t+\tau)X(t)]=\sigma^2e^{-\alpha|\tau|}$, dengan $\sigma^2&gt;0$, $\alpha&gt;0$, dan $\tau\in\mathbb R$; korelasi ternormalisasi ialah $R_X(\tau)/\sigma^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari solusi OU, untuk $h\geq0$ diperoleh $X_{t+h}-\mu=e^{-\alpha h}(X_t-\mu)+$ derau bebas dari $X_t$, sehingga $C(h)=\sigma^2e^{-\alpha h}$; perluas ke semua jeda dengan simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\sigma^2=4$ dan $\alpha=2$, hitung kovariansi pada $\tau=0$ dan $\tau=\log(2)/2$, serta korelasi ternormalisasinya; hasilnya menguji pembacaan skala peluruhan secara langsung. Hasilnya: $R_X(0)=4$, $R_X(\log(2)/2)=4e^{-2\cdot\log(2)/2}=2$, dan korelasi ternormalisasinya $\rho_X(\log(2)/2)=2/4=0,5$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada autokovariansi dan autokorelasi OU dalam waktu kontinu; tidak mengembangkan spektrum daya, estimasi empiris, atau prosedur pencocokan model deret waktu.</p>
  <h4>Keterkaitan</h4><p>Rumus ini mengikuti solusi stasioner OU dan menentukan seluruh distribusi berdimensi hingga dalam kasus Gaussian. Nilai $1/\alpha$ memberi skala waktu peluruhan yang berguna untuk prediksi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut $R_X(\tau)$ sebagai korelasi ternormalisasi bila nilainya pada nol adalah $\sigma^2$, bukan $1$. Untuk proses bermean $\mu\ne0$, gunakan kovariansi terpusat atau pisahkan suku $\mu^2$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>D. Distribusi Bersyarat dan Prediksi Linear Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Distribusi Bersyarat dan Prediksi Linear Gaussian untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan struktur Gaussian dan kovariansi OU untuk memperoleh hukum bersyarat pada waktu mendatang serta menjelaskan prediksi linear sebagai nilai harapan bersyarat.</p>
  <h4>Poin bahasan</h4><p>Bahas pasangan waktu dengan jarak $h\geq0$, rata-rata bersyarat, varians galat, sifat Markov OU secara terbatas sebagai konsekuensi transisi, dan kesetaraan prediksi optimal kuadrat dengan ekspektasi bersyarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan proses OU stasioner berparameter $\mu,\sigma^2,\alpha$, dan $X_s=x$. Untuk $t\geq s$, notasi $h=t-s$ menyatakan jeda; $N(m,v)$ berarti normal dengan rataan $m$ dan varians $v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari kovariansi Gaussian, $X_t\mid X_s=x\sim N\!\left(\mu+e^{-\alpha h}(x-\mu),\,\sigma^2(1-e^{-2\alpha h})\right)$. Rataan bersyarat merupakan prediktor kuadrat-terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\mu=0$, $\sigma^2=1$, $\alpha=1$, $X_s=2$, dan $h=\log 2$, tentukan rataan serta varians bersyarat; periksa bahwa koefisien keadaan kini menjadi $1/2$. Hasilnya: karena $e^{-\alpha h}=e^{-\log 2}=0,5$, rataan bersyaratnya $\mathbb{E}[X_{s+h}\mid X_s=2]=0+0,5(2-0)=1$ dan varians bersyaratnya $\mathrm{Var}(X_{s+h}\mid X_s=2)=1(1-0,25)=0,75$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada satu pengamatan kini dan prediksi OU Gaussian. Tidak mencakup penyaringan dengan banyak observasi bising, estimasi parameter, atau teori prediksi deret waktu empiris.</p>
  <h4>Keterkaitan</h4><p>Distribusi bersyarat diperoleh dari matriks kovariansi Gaussian dan hukum transisi yang tersirat dalam solusi OU; hasilnya menerapkan autokorelasi eksponensial untuk meramalkan keadaan mendatang.</p>
  <h4>Kesalahan umum</h4><p>Varians bersyarat harus nol saat $h=0$ dan mendekati $\sigma^2$ ketika $h\to\infty$. Jangan memakai $1-e^{-\alpha h}$ sebagai pengganti $1-e^{-2\alpha h}$ pada varians.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ornstein-Uhlenbeck dengan Gerak Brown</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Perbandingan Ornstein-Uhlenbeck dengan Gerak Brown sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Ornstein–Uhlenbeck dari gerak Brown berdasarkan stasioneritas, perilaku varians, dan mekanisme dinamika, tanpa mengaburkan hubungan keduanya melalui komponen difusi yang sama.</p>
  <h4>Poin bahasan</h4><p>Bandingkan kenaikan Brown yang bebas dan variansnya tumbuh terhadap jeda dengan gaya pemulih OU, distribusi stasioner bervarians terbatas, serta perilaku OU pada jeda kecil dan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerak Brown standar $W_t$ memiliki $W_0=0$ dan $W_t-W_s\sim N(0,t-s)$ untuk $t\geq s$. OU memenuhi $dX_t=-\alpha(X_t-\mu)dt+\sqrt{2\alpha\sigma^2}\,dW_t$ dengan $\alpha&gt;0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Brown, $\operatorname{Var}(W_t)=t$ dan distribusi bergantung pada waktu asal. Untuk OU stasioner, $\operatorname{Var}(X_t)=\sigma^2$ serta $\operatorname{Cov}(X_t,X_s)=\sigma^2e^{-\alpha|t-s|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan varians perubahan selama jeda $h$: Brown memiliki $\operatorname{Var}(W_{t+h}-W_t)=h$, sedangkan OU stasioner memiliki $2\sigma^2(1-e^{-\alpha h})$; tinjau limit $h\downarrow0$ dan $h\to\infty$. Ambil $\sigma^2=2$, $\alpha=1$, dan $h=\log 2$; varians perubahan Brown adalah $\log 2$, sedangkan OU bernilai $2$, dengan limit masing-masing $0$ dan $4$ saat $h\to\infty$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada Brown standar dan OU stasioner satu dimensi. Tidak membahas gerak Brown geometrik, waktu henti, refleksi, atau aplikasi finansial dan fisika terapan.</p>
  <h4>Keterkaitan</h4><p>OU dibangun dengan penggerak Brown, tetapi suku pemulih mengubah perilaku jangka panjang dan menghasilkan kovariansi stasioner. Perbandingan ini memperjelas peran dinamika, bukan sekadar sumber derau.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa OU memiliki kenaikan bebas hanya karena digerakkan oleh Brown. Sebaliknya, gerak Brown bukan proses stasioner: distribusi $W_t$ berubah terhadap $t$, walaupun kenaikannya stasioner.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Siklostasioneritas dan Proses dengan Inkrement Stasioner</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 8 adalah Siklostasioneritas dan Proses dengan Inkrement Stasioner — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Proses Siklostasioner Orde Luas (WSCS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Definisi Proses Siklostasioner Orde Luas (WSCS) dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membangun pengertian stasioneritas orde luas periodik dan membedakannya dari stasioneritas orde luas biasa, dengan menekankan syarat momen hingga serta pengulangan struktur statistik pada pergeseran waktu tertentu.</p>
  <h4>Poin bahasan</h4><p>Bahas parameter waktu kontinu $t\in\mathbb R$, periode $T&gt;0$, momen orde dua yang hingga, serta periodisitas rerata dan autokorelasi saat kedua argumen waktunya digeser serentak sebesar $T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses kompleks $X(t)$ disebut WSCS berperiode $T$ jika $E|X(t)|^2&lt;\infty$, $m_X(t+T)=m_X(t)$, dan $R_X(t+T,s+T)=R_X(t,s)$ untuk semua $s,t\in\mathbb R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $R_X(t,s)=E[X(t)X^*(s)]$ dan periksa invariansi terhadap pergeseran serentak: $R_X(t+T,s+T)=R_X(t,s)$. Periode fundamental, bila ada, adalah periode positif terkecil yang memenuhi syarat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=A\cos(\omega t+\Phi)$ dengan $E[A^2]&lt;\infty$ dan fase tetap, tentukan periode momen keduanya. Periksa langsung bahwa rerata dan $R_X(t,s)$ berulang ketika $t,s$ digeser sebesar $2\pi/\omega$. Ambil $A=2$ dan $\omega=2$ dengan fase tetap; momen kedua berperiode fundamental $\pi$, sebab pergeseran serentak sebesar $\pi$ mempertahankan rerata dan $R_X(t,s)$ secara tepat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada sifat orde luas, bukan periodisitas seluruh distribusi berdimensi hingga. Tidak dikembangkan analisis spektral siklostasioner, deteksi empiris, atau model stasioner rantai Markov.</p>
  <h4>Keterkaitan</h4><p>Definisi ini memperluas WSS dengan mengizinkan momen bergantung pada fase waktu modulo $T$. Subbab B menuliskan ketergantungan tersebut melalui lag dan waktu acuan, sedangkan subbab C merata-ratakan fasenya.</p>
  <h4>Kesalahan umum</h4><p>Jangan mensyaratkan $R_X(t,s)$ periodik jika hanya satu argumen digeser; syaratnya adalah pergeseran serentak. Periodisitas momen orde dua juga tidak dengan sendirinya menjadikan proses stasioner dalam arti distribusi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>B. Rata-Rata dan Autokorelasi Periodik terhadap Waktu</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Rata-Rata dan Autokorelasi Periodik terhadap Waktu agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini menguraikan cara membaca rerata dan autokorelasi sebagai fungsi periodik fase waktu, sehingga perubahan statistik dalam satu siklus dapat dibedakan dari ketergantungan pada selang waktu atau lag.</p>
  <h4>Poin bahasan</h4><p>Perkenalkan waktu acuan $t$ dan lag $\tau$, lalu hubungkan $R_X(t,t+\tau)$ dengan fungsi dua variabel. Jelaskan periodisitas terhadap $t$ untuk setiap lag tetap, tanpa menganggap autokorelasi hanya fungsi lag.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuliskan $m_X(t)=E[X(t)]$ dan $R_X(t,\tau)=E[X(t)X^*(t+\tau)]$. Untuk WSCS berperiode $T$, berlaku $m_X(t+T)=m_X(t)$ dan $R_X(t+T,\tau)=R_X(t,\tau)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap $\tau$ tetap, evaluasi $R_X(t,\tau)$ pada fase $t$ dan $t+T$; kesamaan keduanya menyatakan periodisitas. Kovariansi diperoleh dari $C_X(t,\tau)=R_X(t,\tau)-m_X(t)m_X^*(t+\tau)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $X(t)=A\cos(\omega t+\Phi)$ dengan $A$ dan $\Phi$ tetap. Hitung $m_X(t)$ serta $R_X(t,\tau)=A^2\cos(\omega t+\Phi)\cos(\omega(t+\tau)+\Phi)$, lalu tentukan periode waktunya. Dengan $A=2$, $\omega=1$, $\Phi=0$, diperoleh $m_X(t)=2\cos t$ dan, untuk $\tau=\pi/3$, $R_X(t,\tau)=2+2\cos(2t+\pi/3)$; periode bersama terkecilnya $2\pi$.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah representasi periodik dalam domain waktu dan identitas momen orde dua. Deret Fourier siklostasioner, kerapatan spektral siklik, serta prosedur estimasi dari data tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Notasi $(t,\tau)$ membuat syarat WSCS pada subbab A lebih mudah diperiksa: pergeseran kedua waktu bersama menjadi pergeseran $t$ saja. Rerata fase pada subbab C menghilangkan ketergantungan periodik itu.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan autokorelasi periodik terhadap $t$ dengan fungsi yang konstan terhadap $t$. Pada WSCS, nilai dapat berubah sepanjang siklus; yang diwajibkan ialah pengulangan setelah satu periode.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>C. Teknik Pengacakan Fase untuk Stasionerisasi</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Teknik Pengacakan Fase untuk Stasionerisasi menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini menunjukkan bahwa pengacakan fase siklus dapat menghasilkan proses WSS pada tingkat orde luas, serta menjelaskan asumsi fase seragam yang diperlukan dan batas kesimpulan yang dapat ditarik.</p>
  <h4>Poin bahasan</h4><p>Ambil pergeseran acak $U$ yang seragam pada satu periode dan independen dari proses asal. Tinjau proses tergeser, lalu integralkan momen kondisional atas fase untuk memperoleh rerata konstan dan autokorelasi yang hanya bergantung pada lag.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $U\sim\mathrm{Unif}[0,T)$ independen dari $X$, dan definisikan $Y(t)=X(t+U)$. Jika $X$ WSCS berperiode $T$, maka pengacakan fase merata-ratakan posisi dalam siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan momen hingga, $E[Y(t)]=T^{-1}\int_0^T m_X(t+u)\,du$ konstan terhadap $t$. Di samping itu, $R_Y(t,t+\tau)=T^{-1}\int_0^T R_X(t+u,t+u+\tau)\,du$, yang tidak bergantung pada $t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=\cos(\omega t)$ dan $T=2\pi/\omega$, ambil $U$ seragam pada $[0,T)$. Tunjukkan bahwa $E[Y(t)]=0$ dan $R_Y(t,t+\tau)=\tfrac12\cos(\omega\tau)$, sehingga $Y$ WSS. Ambil $\omega=1$ dan $\tau=\pi/3$; maka $E[Y(t)]=0$ dan $R_Y(t,t+\tau)=1/4$, sedangkan variansnya $1/2$, sehingga $Y$ WSS.</p>
  <h4>Batas Cakupan</h4><p>Hasilnya menyangkut stasioneritas orde luas setelah fase acak ditambahkan; tidak menyatakan bahwa proses asal telah WSS atau bahwa proses hasilnya stasioner ketat. Fase harus seragam dan independen.</p>
  <h4>Keterkaitan</h4><p>Teknik ini memanfaatkan periodisitas rerata dan autokorelasi pada subbab B. Hasil WSS yang diperoleh menjadi pembanding bagi proses berinkremen stasioner, yang tidak harus mempunyai momen absolut konstan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap pergeseran deterministik menghapus siklostasioneritas; ia hanya mengubah fase. Penghapusan ketergantungan fase terjadi melalui perataan acak seragam, bukan dengan memilih satu nilai $U$ tetap.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>D. Proses dengan Inkrement Stasioner dan Contoh Dasar</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Proses dengan Inkrement Stasioner dan Contoh Dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini memperkenalkan proses dengan inkremen stasioner melalui distribusi perubahan nilai pada selang waktu, kemudian menggunakan gerak Brown sebagai contoh dasar yang menunjukkan ketergantungan pada durasi, bukan lokasi selang.</p>
  <h4>Poin bahasan</h4><p>Bedakan satu inkremen $X(t+h)-X(t)$ dari vektor beberapa inkremen. Stasioneritas inkremen mensyaratkan distribusi bersama tidak berubah saat semua ujung selang digeser bersama, untuk pilihan lag yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses $X(t)$ memiliki inkremen stasioner jika, untuk setiap $n$ dan $h_1,\ldots,h_n$, distribusi bersama $(X(t+h_j)-X(t))_{j=1}^n$ tidak bergantung pada $t$, dengan waktu yang terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gerak Brown standar $B(t)$, $t\ge0$, berlaku $B(t+h)-B(t)\sim N(0,h)$ bagi $h\ge0$. Inkremen pada selang saling lepas juga bebas; simpulkan invariansi hukum terhadap pemindahan selang.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa bahwa $X(t)=B(t)$ memiliki inkremen stasioner, tetapi $B(t)\sim N(0,t)$ sehingga hukum $B(t)$ berubah terhadap $t$. Bandingkan inkremen sepanjang $h$ yang dimulai pada dua waktu berbeda. Misalnya, inkremen sepanjang $h=2$ pada waktu awal $1$ maupun $4$ sama-sama berdistribusi $N(0,2)$, sedangkan $B(1)\sim N(0,1)$ dan $B(4)\sim N(0,4)$.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada definisi dan sifat dasar gerak Brown. Konstruksi proses Lévy, proses Poisson kompaun, teorema limit, dan inferensi dari lintasan teramati berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Inkrement stasioner memusatkan perhatian pada selisih nilai, sedangkan stasioneritas biasa menuntut invariansi hukum nilai proses. Perbedaan sasaran ini menjadi pokok perbandingan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa inkremen stasioner berarti nilai $X(t)$ berdistribusi sama untuk semua $t$. Syarat tersebut berlaku pada perubahan selama selang yang dipindahkan, bukan pada nilai absolut di ujung selang.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
  <details>
  <summary><h3>E. Pembedaan Proses Stasioner dengan Inkrement Stasioner</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Pembedaan Proses Stasioner dengan Inkrement Stasioner pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini memantapkan pembedaan konseptual antara proses stasioner dan proses berinkremen stasioner, dengan mengidentifikasi objek yang invariansi waktunya diuji serta menguji perbedaan itu melalui gerak Brown.</p>
  <h4>Poin bahasan</h4><p>Bandingkan hukum bersama $(X(t_1),\ldots,X(t_n))$ setelah pergeseran waktu dengan hukum bersama selisih $(X(t_j+h)-X(t_j))$. Jelaskan bahwa kondisi pertama mengatur nilai, sedangkan kondisi kedua mengatur perubahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Stasioner ketat berarti $(X(t_1+c),\ldots,X(t_n+c))\overset d=(X(t_1),\ldots,X(t_n))$ untuk semua pergeseran sah $c$. Inkrement stasioner menerapkan kesamaan hukum pada vektor selisih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kedua sifat secara terpisah. Untuk $B(t)$, $t\ge0$, variansnya $\operatorname{Var}B(t)=t$ menolak WSS, sedangkan $B(t+h)-B(t)\sim N(0,h)$ menunjukkan hukum inkremen tunggal bebas dari waktu awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan gerak Brown standar untuk menentukan apakah prosesnya WSS dan apakah inkremen tunggalnya stasioner. Jelaskan hasil dengan membandingkan $\operatorname{Var}B(t)$ terhadap distribusi $B(t+h)-B(t)$. Pada $t=1$ dan $t=2$, varians Brown masing-masing $1$ dan $2$, sehingga proses bukan WSS; inkremen sepanjang $h=1$ pada waktu awal mana pun berdistribusi $N(0,1)$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini tidak membahas syarat tambahan agar inkremen stasioner menjamin sifat stasioner lain, ataupun klasifikasi proses berdasarkan hukum lintasan. Kesimpulan dibatasi pada definisi dan contoh yang diberikan.</p>
  <h4>Keterkaitan</h4><p>Subbab A–C membahas invariansi momen absolut atau penghilangan fase pada proses periodik; subbab D membahas invariansi perubahan. Pembedaan ini mencegah penyamaan WSS siklik dengan stasioneritas inkremen.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan kedua konsep setara atau menganggap salah satunya otomatis mengakibatkan yang lain. Periksa objek invariansi, domain waktu, dan tingkat distribusi yang digunakan sebelum membuat kesimpulan.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10.1–10.3; Brockwell &amp; Davis (2016), Bab 2–3 (AR, MA, proses stasioner).</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kekontinuan Kuadrat Rata-Rata (Mean-Square Continuity)</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 9 adalah Kekontinuan Kuadrat Rata-Rata (Mean-Square Continuity) — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Kekontinuan Mean-Square di Titik $t$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Definisi Kekontinuan Mean-Square di Titik $t$ dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kekontinuan mean-square pada titik melalui limit galat kuadrat rata-rata, sehingga perubahan waktu kecil dinilai dalam norma $L^2$, bukan dengan menuntut setiap lintasan sampel kontinu.</p>
  <h4>Poin bahasan</h4><p>Untuk proses $X(t)$ dengan momen kedua hingga, bandingkan $X(t+h)$ dan $X(t)$ saat $h\to0$. Kekontinuan di titik $t$ menyatakan bahwa selisih keduanya konvergen ke nol dalam mean-square.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses kontinu mean-square di $t$ bila $\lim_{h\to0}\mathbb{E}[|X(t+h)-X(t)|^2]=0$. Limit diambil atas pergeseran real $h$; nilai harapan dan momen kuadrat harus terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kembangkan kuadrat: $\mathbb{E}|X(t+h)-X(t)|^2=\mathbb{E}|X(t+h)|^2+\mathbb{E}|X(t)|^2-2\operatorname{Re}\mathbb{E}[X(t+h)\overline{X(t)}]$. Uji limit ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=Zt$ dengan $\mathbb{E}|Z|^2&lt;\infty$, galatnya $|h|^2\mathbb{E}|Z|^2$, sehingga proses kontinu mean-square di setiap $t$. Hitung pula galat untuk proses konstan acak. Untuk proses konstan acak $X(t)=C$ dengan $\mathbb E|C|^2<\infty$, galat kuadrat rata-ratanya ialah $\mathbb E|C-C|^2=0$ untuk setiap $h$.</p>
  <h4>Batas Cakupan</h4><p>Bahas hanya limit norma kuadrat rata-rata bagi waktu kontinu dan momen kedua. Jangan menyimpulkan keteraturan lintasan sampel dari definisi ini atau masuk ke teorema keberadaan modifikasi kontinu.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi dasar kriteria WSS melalui autokorelasi pada lag nol. Ia juga menghubungkan konvergensi dalam $L^2$ dengan konvergensi dalam peluang, tetapi bukan dengan kontinuitas lintasan.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti nilai harapan kuadrat dengan kuadrat nilai harapan; keduanya berbeda. Pastikan limit berlaku untuk semua $h\to0$, bukan hanya suatu barisan, dan gunakan modulus untuk proses kompleks.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Teorema Kekontinuan WSS melalui $R_X(\tau)$ di $\tau = 0$</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Teorema Kekontinuan WSS melalui $R_X(\tau)$ di $\tau = 0$ untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan kriteria praktis bagi proses WSS: kekontinuan mean-square di setiap waktu setara dengan kekontinuan fungsi autokorelasi di lag nol, dengan asumsi momen kedua hingga dan definisi WSS yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Pada proses WSS, momen kuadrat konstan dan autokorelasi hanya bergantung pada lag. Karena itu, galat mean-square antara waktu $t+h$ dan $t$ dapat dinyatakan sepenuhnya melalui $R_X(h)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $R_X(\tau)=\mathbb{E}[X(t+\tau)\overline{X(t)}]$, konstan terhadap $t$, dan $R_X(0)=\mathbb{E}|X(t)|^2&lt;\infty$. Untuk proses real, konjugasi dapat dihilangkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitasnya $\mathbb{E}|X(t+h)-X(t)|^2=2R_X(0)-2\operatorname{Re}R_X(h)$. Jadi kontinuitas mean-square ekuivalen dengan $R_X(h)\to R_X(0)$ saat $h\to0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X(\tau)=\sigma^2e^{-a|\tau|}$, dengan $a&gt;0$, galatnya $2\sigma^2(1-e^{-a|h|})\to0$. Periksa kriteria yang sama bagi fungsi autokorelasi yang diberikan. Sebagai contoh, jika $\sigma^2=2$, $a=1$, dan $h=\ln 2$, galatnya tepat $2$, yang menuju nol ketika $h\to0$.</p>
  <h4>Batas Cakupan</h4><p>Kriteria berlaku bagi proses WSS bermomen kedua; jangan menggunakannya untuk proses yang hanya stasioner dalam arti distribusi tanpa momen kedua. Tidak dibahas penaksiran empiris autokorelasi.</p>
  <h4>Keterkaitan</h4><p>Hasil ini mengubah pemeriksaan limit proses menjadi pemeriksaan satu fungsi deterministik di nol. Bersama batas Cauchy–Schwarz, kontinuitas di nol juga menghasilkan kontinuitas seragam autokorelasi.</p>
  <h4>Kesalahan umum</h4><p>Untuk proses kompleks, jangan menulis $2[R_X(0)-R_X(h)]$ tanpa bagian real; autokorelasi dapat kompleks. Pada proses real, gunakan simetri autokorelasi dan pastikan lag nol bernilai hingga.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Kekontinuan Seragam Fungsi Autokorelasi di Seluruh $\mathbb{R}$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Kekontinuan Seragam Fungsi Autokorelasi di Seluruh $\mathbb{R}$ sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa autokorelasi proses WSS kontinu mean-square di satu titik, khususnya lag nol, kontinu seragam pada seluruh garis real melalui ketaksamaan Cauchy–Schwarz.</p>
  <h4>Poin bahasan</h4><p>Bandingkan $R_X(\tau+h)$ dengan $R_X(\tau)$ menggunakan selisih dua variabel proses yang berjarak $h$. Batas yang diperoleh tidak bergantung pada $\tau$, sehingga mengendalikan seluruh domain sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontinuitas seragam berarti untuk setiap $\varepsilon&gt;0$ ada $\delta&gt;0$ sehingga $|h|&lt;\delta$ mengakibatkan $|R_X(\tau+h)-R_X(\tau)|&lt;\varepsilon$ untuk semua $\tau\in\mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cauchy–Schwarz memberi $|R_X(\tau+h)-R_X(\tau)|\le\sqrt{R_X(0)}\sqrt{2[R_X(0)-\operatorname{Re}R_X(h)]}$. Jika $R_X$ kontinu di nol, batas menuju nol seragam terhadap $\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X(\tau)=\sigma^2e^{-a|\tau|}$, kontinuitas di nol memberi kontinuitas seragam menurut batas tersebut. Turunkan batas untuk $\sigma^2=R_X(0)$ dan nilai $a&gt;0$. Dengan demikian, batasnya adalah $\sigma^2\sqrt{2(1-e^{-a|h|})}$, yang menuju $0$ saat $h\to0$, seragam terhadap setiap $\tau$.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan memerlukan proses WSS bermomen kedua dan kontinuitas autokorelasi di nol, atau syarat ekuivalen kontinuitas mean-square. WSS saja tidak menjamin autokorelasi kontinu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan kriteria pada lag nol dan ketaksamaan Cauchy–Schwarz untuk memperluas kendali lokal menjadi kendali global. Ini bukan pernyataan bahwa lintasan sampel kontinu seragam.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan syarat kontinuitas di nol: fungsi autokorelasi WSS dapat tidak kontinu. Jangan pula membiarkan batas bergantung pada $\tau$, sebab itu belum membuktikan kontinuitas seragam.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Hubungan dengan Kekontinuan Sampel dan Kontinuitas Peluang</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Hubungan dengan Kekontinuan Sampel dan Kontinuitas Peluang dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kekontinuan mean-square, kekontinuan dalam peluang, dan kekontinuan lintasan sampel, serta menjelaskan implikasi yang berlaku tanpa menganggap ketiga konsep tersebut setara.</p>
  <h4>Poin bahasan</h4><p>Konvergensi mean-square mengimplikasikan konvergensi dalam peluang melalui ketaksamaan Markov. Kekontinuan lintasan hampir pasti memberi kontinuitas dalam peluang, sedangkan arah balik umumnya memerlukan syarat tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekontinuan dalam peluang di $t$ berarti $\Pr(|X(t+h)-X(t)|&gt;\varepsilon)\to0$ untuk setiap $\varepsilon&gt;0$. Kekontinuan lintasan hampir pasti merujuk pada fungsi $t\mapsto X(t,\omega)$ untuk hampir semua $\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan ketaksamaan Markov, $\Pr(|X(t+h)-X(t)|&gt;\varepsilon)\le\mathbb{E}|X(t+h)-X(t)|^2/\varepsilon^2$. Jadi kekontinuan mean-square mengimplikasikan kekontinuan dalam peluang.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan barisan peubah acak $X_n=n$ dengan peluang $1/n^2$ dan nol selainnya: $X_n\to0$ dalam peluang, tetapi $\mathbb{E}|X_n|^2=1$. Contoh ini menunjukkan konvergensi peluang tak mengharuskan konvergensi $L^2$. Untuk setiap $\varepsilon>0$, jika $n>1/\varepsilon$, maka $\Pr(|X_n|>\varepsilon)=1/n^2\to0$, sementara $\mathbb{E}|X_n|^2=1$ untuk semua $n$.</p>
  <h4>Batas Cakupan</h4><p>Bahas hanya implikasi dasar antarjenis kekontinuan. Teorema modifikasi kontinu, kriteria lintasan seperti Kolmogorov, dan pembuktian kesetaraan dengan syarat tambahan berada di luar subbab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Implikasi mean-square ke peluang melengkapi definisi pada subbab A. Pada proses WSS, kriteria autokorelasi subbab B menyediakan cara memeriksa kekontinuan mean-square tanpa menganalisis lintasan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa kekontinuan dalam peluang otomatis memberi kekontinuan mean-square; contoh dengan momen kuadrat tak terkendali menggagalkan arah itu. Bedakan pula kontinuitas setiap lintasan dari kontinuitas hampir pasti.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Contoh Proses WSS yang Tidak Kontinu Mean-Square</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Contoh Proses WSS yang Tidak Kontinu Mean-Square agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan proses WSS bermomen kedua yang gagal kontinu mean-square, sehingga menegaskan bahwa stasioneritas orde dua saja tidak menjamin keteraturan terhadap perubahan waktu.</p>
  <h4>Poin bahasan</h4><p>Proses derau putih kontinu berindeks real dengan peubah acak independen pada waktu berbeda memiliki autokorelasi yang terpusat di lag nol. Diskontinuitas fungsi tersebut mencerminkan kegagalan limit mean-square.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil keluarga $X(t)$, $t\in\mathbb{R}$, peubah acak independen dengan distribusi sama, nilai harapan nol, dan varians $\sigma^2&gt;0$. Maka $R_X(\tau)=\sigma^2$ saat $\tau=0$ dan nol selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $h\ne0$, independensi dan rataan nol memberi $\mathbb{E}|X(t+h)-X(t)|^2=2\sigma^2$, sedangkan pada $h=0$ nilainya nol. Limit saat $h\to0$ bukan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi bahwa $R_X(\tau)$ hanya bergantung pada lag, lalu hitung galat untuk setiap $h\ne0$. Jelaskan mengapa $R_X$ diskontinu di nol dan proses tidak kontinu mean-square di titik mana pun. Ambil $\sigma^2=1$; maka $R_X(0)=1$, $R_X(\tau)=0$ untuk $\tau\ne0$, dan galat kuadrat rata-rata setiap $h\ne0$ tepat $2$.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini adalah proses kontinu dalam parameter dengan waktu real, bukan proses Poisson kompaun atau rantai Markov. Perlakukan sebagai contoh teoretis bermomen kedua, bukan model lintasan fisik yang kontinu.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menguji kriteria WSS subbab B: autokorelasi tidak kontinu di nol, sehingga kekontinuan mean-square gagal. Ia juga menunjukkan bahwa WSS tidak dengan sendirinya memberi kekontinuan seragam autokorelasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan derau putih kontinu dengan fungsi delta Dirac sebagai autokorelasi biasa; untuk keluarga peubah acak tersebut, autokorelasi bernilai fungsi indikator lag nol. Pastikan varians positif agar kegagalan nyata.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Diferensiabilitas Kuadrat Rata-Rata (MS Differentiation)</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 10 adalah Diferensiabilitas Kuadrat Rata-Rata (MS Differentiation) — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Turunan Mean-Square Proses Stokastik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Definisi Turunan Mean-Square Proses Stokastik menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan arti turunan proses dalam ruang kuadrat-terintegralkan, bukan sebagai turunan lintasan. Tekankan bahwa konvergensi yang digunakan adalah konvergensi dalam norma $L^2$, sehingga syarat momen dan domain waktu perlu dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Bahas hasil bagi beda, kekonvergenan kuadrat rata-rata, keunikan limit hingga kesetaraan hampir pasti, dan pembedaan antara keterdiferensialan proses serta keterdiferensialan lintasan. Kerangka dasar: proses real dengan momen kedua hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $t$ interior domain, $X'(t)$ adalah variabel acak dengan $E|X'(t)|^2&lt;\infty$ yang memenuhi $E|[X(t+h)-X(t)]/h-X'(t)|^2\to0$ saat $h\to0$. Limit diambil untuk $h$ yang menjaga $t+h$ dalam domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kandidat $Y(t)$ melalui $E|[X(t+h)-X(t)]/h-Y(t)|^2\to0$; ekspansi kuadrat memakai momen silang. Jika berhasil, $E|X'(t)|^2$ berhingga dan limit unik dalam $L^2$, yakni hingga kesetaraan hampir pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=A+Bt$ dengan $E(A^2+B^2)&lt;\infty$, verifikasi langsung bahwa hasil bagi beda sama dengan $B$, sehingga $X'(t)=B$. Latihan: hitung galat kuadrat rata-rata bagi proses $X(t)=A+t^2B$. Untuk $X(t)=A+t^2B$, pilih kandidat $2tB$; galat kuadrat rata-ratanya ialah $h^2\mathbb{E}[B^2]$, sehingga limitnya $0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dan konsekuensi elementer turunan kuadrat rata-rata. Jangan menyamakan hasilnya dengan turunan lintasan atau membahas teorema regularitas lintasan, distribusi turunan lemah, maupun estimasi turunan dari data deret waktu.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi landasan kriteria melalui kelengkungan autokorelasi, identitas kovarians silang, dan autokorelasi proses turunan. Notasi $L^2$ juga menegaskan mengapa hasil bergantung pada momen hingga, bukan pada kehalusan setiap realisasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap turunan setiap lintasan otomatis merupakan turunan kuadrat rata-rata, atau mengabaikan pembatasan $t+h$ pada domain. Konvergensi dalam probabilitas saja juga tidak menggantikan konvergensi norma $L^2$ yang disyaratkan.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Kriteria Turunan Kedua Autokorelasi $R_X''(0)$</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Kriteria Turunan Kedua Autokorelasi $R_X''(0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perilaku $R_X$ dekat lag nol dengan keberadaan turunan kuadrat rata-rata bagi proses stasioner orde dua. Nyatakan syarat secara lokal dan bedakan keberadaan limit hingga dari sekadar keberadaan nilai $R_X''(0)$ formal.</p>
  <h4>Poin bahasan</h4><p>Untuk proses real stasioner orde dua, gunakan kovarians $R_X(h)=E[X(t)X(t+h)]$ atau autokorelasi bila rerata tetap. Bahas simetri $R_X(h)=R_X(-h)$ dan kelengkungan di nol sebagai varians turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan konvensi $R_X(h)=E[X(t)X(t+h)]$, syarat lokal yang relevan ialah limit $2[R_X(0)-R_X(h)]/h^2$ berhingga saat $h\to0$. Jika $R_X''(0)$ ada dalam arti biasa, nilainya adalah negatif limit tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Varians hasil bagi beda ialah $2[R_X(0)-R_X(h)]/h^2$. Jika limitnya $L&lt;\infty$, kriteria kovarians stasioner memberi turunan kuadrat rata-rata dengan $E|X'(t)|^2=L=-R_X''(0)$; periksa konvensi lag sebelum memakai tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $R_X(h)=\sigma^2e^{-h^2/(2\ell^2)}$. Ekspansi di nol memberi $2[R_X(0)-R_X(h)]/h^2\to\sigma^2/\ell^2$, sehingga varians turunan ialah $\sigma^2/\ell^2$. Latihan: uji kovarians berekor eksponensial. Untuk kovarians berekor eksponensial $R_X(h)=e^{-|h|}$, hasil bagi beda menuju $+\infty$, sehingga $R_X''(0)$ tidak berhingga dan turunan mean-square tidak ada.</p>
  <h4>Batas Cakupan</h4><p>Kriteria dibatasi pada proses real stasioner orde dua dengan momen kedua hingga dan limit lokal yang dinyatakan. Jangan menarik kesimpulan dari nilai turunan formal tanpa syarat limit, atau masuk ke spektrum dan teorema regularitas umum.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini memasok prasyarat untuk menghitung $R_{X'}$ dan menjelaskan kegagalan diferensiabilitas kuadrat rata-rata pada OU. Ia melengkapi definisi limit hasil bagi beda, bukan mengganti definisi untuk proses tak stasioner.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor $2$ pada hasil bagi beda, salah tanda sehingga varians turunan tampak negatif, atau menganggap simetri saja cukup. Simetri membuat $R_X$ genap, tetapi kelengkungan hingga tetap harus diperiksa.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Autokorelasi Silang antara $X(t)$ dan $X'(t)$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Autokorelasi Silang antara $X(t)$ dan $X'(t)$ pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kovarians silang antara nilai proses dan turunannya dengan konvensi lag yang eksplisit. Subbab ini melatih pembaca membedakan turunan terhadap argumen kedua dari turunan terhadap argumen pertama.</p>
  <h4>Poin bahasan</h4><p>Untuk proses real stasioner dan terdiferensialkan dalam kuadrat rata-rata, hubungkan $E[X(t)X'(t+\tau)]$ dengan turunan autokorelasi terhadap lag. Jelaskan bahwa konvensi urutan variabel menentukan tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Tetapkan $R_X(\tau)=E[X(t)X(t+\tau)]$ dan $C_{X,X'}(\tau)=E[X(t)X'(t+\tau)]$. Untuk rerata konstan, rumus yang sama berlaku bagi kovarians terpusat; proses dan turunan berhingga momen kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi tersebut, diferensiasi kuadrat rata-rata terhadap argumen kedua memberi $C_{X,X'}(\tau)=R_X'(\tau)$. Jika urutan variabel dibalik, gunakan stasioneritas dan simetri untuk memperoleh $E[X'(t)X(t+\tau)]=-R_X'(\tau)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X(\tau)=\sigma^2e^{-\tau^2/(2\ell^2)}$, diperoleh $C_{X,X'}(\tau)=-\sigma^2\tau\ell^{-2}e^{-\tau^2/(2\ell^2)}$. Latihan: balik urutan variabel dan verifikasi perubahan tanda. Dengan $\sigma^2=\ell=\tau=1$, urutan terbalik menghasilkan $\mathbb{E}[X'(t)X(t+1)]=e^{-1}$, berlawanan tanda dengan $C_{X,X'}(1)=-e^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Batasi pembahasan pada proses real stasioner orde dua dengan turunan kuadrat rata-rata. Jangan mencampuradukkan autokorelasi dengan kovarians bila rerata tidak nol, atau menggeneralisasi tanda ke proses kompleks tanpa konjugasi.</p>
  <h4>Keterkaitan</h4><p>Identitas ini merupakan langkah menuju $R_{X'}(\tau)=-R_X''(\tau)$ dan ortogonalitas pada lag nol. Bentuknya bergantung pada definisi lag; karena itu, nyatakan konvensi sebelum melakukan diferensiasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R_X'(-\tau)$ tanpa menelusuri urutan variabel, atau menganggap kedua kovarians silang sama. Untuk proses real, pertukaran urutan dan pembalikan lag berkaitan, tetapi tanda pada lag umum dapat berbeda.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Autokorelasi Proses Turunan $R_{X'}(\tau) = -R_X''(\tau)$</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Autokorelasi Proses Turunan $R_{X'}(\tau) = -R_X''(\tau)$ dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendapatkan autokorelasi proses turunan langsung dari autokorelasi proses asal. Tegaskan asumsi diferensiabilitas kuadrat rata-rata dan tanda negatif yang muncul ketika kedua argumen waktu diturunkan.</p>
  <h4>Poin bahasan</h4><p>Bahas $X'(t)$ sebagai proses orde dua stasioner, lalu diferensiasikan kovarians terhadap masing-masing argumen. Hubungkan hasil dengan sifat genap autokorelasi real dan syarat agar turunan kedua bermakna.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $R_{X'}(\tau)=E[X'(t)X'(t+\tau)]$ dan $R_X(\tau)=E[X(t)X(t+\tau)]$ untuk proses real stasioner. Asumsikan turunan kuadrat rata-rata ada dan turunan kovarians yang diperlukan berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $E[X'(t)X(t+\tau)]=-R_X'(\tau)$, diferensiasi terhadap argumen kedua menghasilkan $R_{X'}(\tau)=-R_X''(\tau)$. Periksa konsistensi di nol: $R_{X'}(0)=-R_X''(0)=E|X'(t)|^2\ge0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X(\tau)=\sigma^2e^{-\tau^2/(2\ell^2)}$, diperoleh $R_{X'}(\tau)=\sigma^2(\ell^{-2}-\tau^2\ell^{-4})e^{-\tau^2/(2\ell^2)}$. Latihan: nilai di nol dan periksa variansnya. Dengan $\sigma^2=\ell=1$ dan $\tau=0$, diperoleh $R_{X'}(0)=1$; nilai ini sama dengan varians turunan dan tidak negatif.</p>
  <h4>Batas Cakupan</h4><p>Identitas hanya digunakan saat turunan kuadrat rata-rata dan diferensiasi kovarians sah; ia bukan lisensi menurunkan fungsi autokorelasi yang memiliki cusp. Tidak membahas estimasi empiris autokorelasi turunan.</p>
  <h4>Keterkaitan</h4><p>Rumus ini menggabungkan kriteria kelengkungan di nol dengan identitas kovarians silang. Nilai $R_{X'}(0)$ sama dengan varians turunan jika rerata turunannya nol, sebagaimana berlaku bagi proses stasioner dengan rerata konstan.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif, atau menyimpulkan $R_{X'}(0)&lt;0$ akibat salah membaca konvensi lag. Kesalahan lain ialah menerapkan turunan kedua pada OU meskipun autokorelasinya tidak terdiferensialkan di nol.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Ortogonalitas $X(t)$ dan $X'(t)$ pada Titik Waktu Sama</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Ortogonalitas $X(t)$ dan $X'(t)$ pada Titik Waktu Sama untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ortogonalitas nilai proses dan turunannya pada waktu yang sama bagi proses real stasioner yang terdiferensialkan dalam kuadrat rata-rata. Bedakan ortogonalitas dari independensi.</p>
  <h4>Poin bahasan</h4><p>Gunakan sifat genap autokorelasi stasioner real sehingga turunannya di nol, bila ada, bernilai nol. Hubungkan hasil itu dengan kovarians silang dan jelaskan pengaruh rerata konstan terhadap momen tak terpusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $R_X(\tau)=E[X(t)X(t+\tau)]$, ortogonalitas pada waktu sama berarti $E[X(t)X'(t)]=0$. Untuk kovarians terpusat, tulis $\operatorname{Cov}(X(t),X'(t))=0$; asumsi: stasioner orde dua dan turunan kuadrat rata-rata ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas silang memberi $E[X(t)X'(t)]=R_X'(0)$. Karena $R_X$ genap dan terdiferensialkan di nol, $R_X'(0)=0$. Dengan rerata konstan $m$, $E[X']=0$, sehingga kovarians dan momen silang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk autokorelasi Gaussian halus $R_X(\tau)=\sigma^2e^{-\tau^2/(2\ell^2)}$, turunan di nol nol, maka $X(t)$ dan $X'(t)$ ortogonal. Latihan: jelaskan mengapa hasil itu tidak langsung menyatakan independensi. Untuk $\sigma^2=\ell=1$, hasilnya $\mathbb{E}[X(t)X'(t)]=0$; ortogonalitas saja tidak menjamin independensi tanpa asumsi tambahan, seperti ke-Gaussian-an bersama.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan ditujukan bagi proses real stasioner dengan kondisi diferensiabilitas yang dinyatakan. Jangan menggeneralisasikannya ke proses tak stasioner, turunan yang tidak ada, atau proses kompleks tanpa penyesuaian definisi ortogonalitas.</p>
  <h4>Keterkaitan</h4><p>Ortogonalitas mengikuti identitas kovarians silang pada lag nol dan sifat genap autokorelasi. Bersama $R_{X'}(0)=-R_X''(0)$, hasil ini memberi gambaran kovarians lokal nilai, kemiringan, dan besar fluktuasi turunan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ortogonalitas dengan independensi tanpa asumsi tambahan, seperti Gaussianitas bersama. Kekeliruan lain ialah memakai $R_X'(0)=0$ untuk kovarians yang tidak simetris atau tidak terdiferensialkan di nol.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>F. Penerapan pada Proses Ornstein-Uhlenbeck versus Gaussian Halus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Penerapan pada Proses Ornstein-Uhlenbeck versus Gaussian Halus sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan OU dengan proses Gaussian bercovarians halus untuk memperlihatkan bahwa stasioneritas dan Gaussianitas tidak menjamin diferensiabilitas kuadrat rata-rata. Perbandingan berpusat pada perilaku autokorelasi di nol.</p>
  <h4>Poin bahasan</h4><p>Untuk OU stasioner, $R_X(\tau)=\sigma^2e^{-\lambda|\tau|}$ dengan $\lambda&gt;0$ memiliki cusp di nol. Bandingkan dengan kovarians Gaussian halus, lalu nilai limit varians hasil bagi beda dan keberadaan turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan OU dengan varians stasioner $\sigma^2$ serta $\lambda&gt;0$, dan model pembanding $R_X(\tau)=\sigma^2e^{-\tau^2/(2\ell^2)}$ dengan $\ell&gt;0$. Keduanya real, bermean konstan, dan stasioner orde dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada OU, $2[R_X(0)-R_X(h)]/h^2\sim2\sigma^2\lambda/|h|\to\infty$, jadi turunan kuadrat rata-rata tidak ada. Kovarians Gaussian halus memberi limit $\sigma^2/\ell^2$ dan varians turunan itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung kedua limit hasil bagi beda untuk parameter positif, lalu tentukan apakah $R_X''(0)$ berhingga. Latihan: jelaskan mengapa kovarians OU yang mulus untuk $\tau\ne0$ tetap gagal memenuhi kriteria di lag nol. Untuk OU dengan $\sigma^2=\lambda=1$, limitnya $+\infty$ dan $R_X''(0)$ tidak berhingga; untuk Gaussian halus dengan $\sigma^2=\ell=1$, limitnya $1$.</p>
  <h4>Batas Cakupan</h4><p>Gunakan OU hanya sebagai contoh tandingan dan kovarians halus sebagai pembanding. Jangan membahas konstruksi atau persamaan diferensial OU, rantai Markov, maupun inferensi parameter dan penghalusan data.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan kriteria kelengkungan autokorelasi, rumus varians turunan, serta konsekuensi ortogonalitas yang hanya berlaku bila turunan ada. Ia menutup subbab dengan membedakan kekasaran lokal dari kelancaran kovarians.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua proses Gaussian memiliki lintasan halus atau menyimpulkan OU terdiferensialkan karena $R_X$ kontinu. Kontinuitas tidak cukup: cusp di nol membuat varians hasil bagi beda divergen.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Integrabilitas Kuadrat Rata-Rata (MS Integration)</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 11 adalah Integrabilitas Kuadrat Rata-Rata (MS Integration) — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Integral Riemann Kuadrat Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Definisi Integral Riemann Kuadrat Rata-Rata dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan integral proses sebagai limit jumlah Riemann dalam ruang acak kuadrat-terintegralkan, sehingga konvergensi diukur oleh galat kuadrat rata-rata, bukan oleh lintasan individual.</p>
  <h4>Poin bahasan</h4><p>Bahas interval kompak $[a,b]$, partisi dengan norma menuju nol, titik contoh, dan kekonvergenan jumlah bertanda di $L^2(\Omega)$. Integral yang diperoleh adalah peubah acak, unik hingga kesamaan hampir pasti.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $X(t)\in L^2(\Omega)$, tulis $S(P,\xi)=\sum_i X(\xi_i)(t_i-t_{i-1})$. Integral MS ada bila $S(P,\xi)$ konvergen di $L^2$ ke $I$, yakni $\mathbb E|S-I|^2\to0$ saat $|P|\to0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jarak jumlah melalui $\|S(P,\xi)-S(Q,\eta)\|_2^2=\mathbb E|S(P,\xi)-S(Q,\eta)|^2$. Tunjukkan sifat Cauchy seragam atas pilihan titik contoh; kelengkapan $L^2$ memberi limit integral.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=Zt$ pada $[0,T]$, dengan $Z\in L^2$, jumlah Riemann menuju $Z T^2/2$ di $L^2$. Latihan: hitung galat kuadrat rata-rata bagi partisi seragam dan verifikasi limitnya. Untuk $Z=1$, $T=1$, dan jumlah Riemann titik ujung kanan pada $n$ subinterval seragam, galat kuadratnya tepat $1/(4n^2)$, sehingga menuju nol.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada integral waktu MS di interval terbatas dan peubah acak berkuadrat-terintegralkan. Tidak diperlukan keberadaan integral lintasan demi lintasan atau teori integral stokastik terhadap gerak Brown.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi dasar kriteria kernel autokorelasi pada subbab B dan pertukaran ekspektasi pada subbab C. Integral proses WSS serta akumulator kemudian diturunkan sebagai kasus khusus.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan konvergensi dalam $L^2$ dengan konvergensi hampir pasti atau lintasan. Keberadaan $X(t)\in L^2$ untuk setiap $t$ saja juga belum menjamin jumlah Riemann konvergen.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Kriteria Eksistensi Integral melalui Integral Ganda $R_X$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Kriteria Eksistensi Integral melalui Integral Ganda $R_X$ agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi kriteria praktis bagi keberadaan integral MS melalui kernel $R_X(s,t)=\mathbb E[X(s)X(t)]$, dengan menautkan kuadrat norma jumlah Riemann pada jumlah ganda yang mendekati integral atas persegi waktu.</p>
  <h4>Poin bahasan</h4><p>Pada $[a,b]$, periksa keterintegralan Riemann $R_X$ di $[a,b]^2$ dan keteraturan mean bila diperlukan. Keterusan $R_X$ merupakan syarat cukup yang mudah; kriteria tersebut mengendalikan hasil kali dalam jumlah Riemann.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil $X(t)\in L^2$ dan $R_X(s,t)=\mathbb E[X(s)X(t)]$. Untuk jumlah bertanda $S_P$, berlaku $\mathbb E[S_P^2]=\sum_{i,j}R_X(\xi_i,\xi_j)\Delta t_i\Delta t_j$; analog berlaku bagi dua jumlah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $R_X$ Riemann-terintegralkan pada persegi, jumlah ganda bertanda menuju $\int_a^b\int_a^bR_X(s,t)\,ds\,dt$. Terapkan rumus pada $\mathbb E|S_P-S_Q|^2$; limit silang yang sama menjadikan jumlah Cauchy di $L^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R_X$ kontinu pada $[a,b]^2$, integral MS ada dan $\mathbb E[I^2]=\int_a^b\int_a^bR_X(s,t)\,ds\,dt$. Latihan: cek syarat ini untuk $R_X(s,t)=e^{-|s-t|}$ pada interval terbatas. Pada $[0,1]$, fungsi tersebut kontinu, sehingga $\mathbb E[I^2]=\int_0^1\int_0^1e^{-|s-t|}\,ds\,dt=2/e\approx0,736$.</p>
  <h4>Batas Cakupan</h4><p>Keterintegralan Riemann kernel dipakai sebagai kriteria cukup, bukan klaim perlu tanpa syarat tambahan. Tidak dibahas karakterisasi kernel positif-definit maupun konstruksi proses dari kernel yang ditentukan.</p>
  <h4>Keterkaitan</h4><p>Nilai integral ganda kernel menentukan momen kedua integral pada subbab D. Kriteria ini melengkapi definisi limit jumlah pada subbab A dan mendukung penggunaan Fubini $L^2$ pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan ekspektasi hasil kali: $R_X$ bukan kovariansi kecuali proses bermean nol. Pastikan domain integrasi berupa persegi $[a,b]^2$ dan integral ganda benar-benar ada.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Pertukaran Operator Ekspektasi dan Integral (Teorema Fubini $L^2$)</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Pertukaran Operator Ekspektasi dan Integral (Teorema Fubini $L^2$) menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kondisi yang membolehkan ekspektasi dipertukarkan dengan integral MS, agar mean integral dapat dihitung dengan mengintegralkan fungsi mean tanpa mengubah makna limit dalam ruang $L^2$.</p>
  <h4>Poin bahasan</h4><p>Untuk interval terbatas, gunakan keterukuran dan keterintegralan kuadrat proses, misalnya $\int_a^b\mathbb E|X(t)|^2dt&lt;\infty$. Ketaksamaan Cauchy–Schwarz memberi integrabilitas $\int\mathbb E|X(t)|dt$ dan pertukaran yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuliskan $m_X(t)=\mathbb E[X(t)]$ dan $I=\int_a^bX(t)dt$ dalam pengertian MS. Dengan asumsi Fubini yang memadai, berlaku $\mathbb E[I]=\int_a^b m_X(t)dt$; integral ruas kanan adalah integral Lebesgue atau Riemann sesuai keteraturannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\int_a^b\mathbb E|X(t)|^2dt&lt;\infty$, maka $\int_a^b\mathbb E|X(t)|dt&lt;\infty$ untuk $b-a&lt;\infty$. Terapkan Fubini pada jumlah atau integral: $\mathbb E[\int X]=\int\mathbb E[X]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=m(t)+Zg(t)$, dengan $Z\in L^2$ dan fungsi deterministik terintegralkan, diperoleh $\mathbb E\int_a^bX(t)dt=\int_a^bm(t)dt+\mathbb E[Z]\int_a^bg(t)dt$. Latihan: verifikasi syarat Fubini. Ambil $[a,b]=[0,1]$, $m(t)=1$, $g(t)=t$, dan $\mathbb E[Z]=2$; hasilnya $\mathbb E\int_0^1X(t)\,dt=2$.</p>
  <h4>Batas Cakupan</h4><p>Hasil dibatasi pada integral waktu dan ekspektasi dengan syarat integrabilitas yang dinyatakan. Tidak membahas pertukaran limit umum, integral stokastik, atau teorema Fubini untuk ruang parameter tak terbatas.</p>
  <h4>Keterkaitan</h4><p>Identitas ini menentukan mean integral pada subbab D dan mean keluaran akumulator maupun rata-rata bergerak pada subbab E. Keberadaan integral tetap harus dibenarkan melalui A atau kriteria B.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar ekspektasi dan integral hanya karena $X(t)$ terdefinisi untuk setiap $t$. Nyatakan syarat integrabilitas, serta bedakan integral MS dari integral lintasan yang belum tentu ada.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Rata-Rata dan Variansi Integral Waktu Proses WSS</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Rata-Rata dan Variansi Integral Waktu Proses WSS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan mean dan variansi integral waktu untuk proses WSS orde dua, dengan mengubah momen integral menjadi integral fungsi autokovariansi yang bergantung pada selisih waktu.</p>
  <h4>Poin bahasan</h4><p>Untuk proses real WSS dengan mean konstan $\mu$ dan autokovariansi $C_X(\tau)$, integral pada interval panjang $T$ memiliki mean $\mu T$. Variansinya merupakan integral ganda kovariansi atas persegi interval.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $I_T=\int_a^{a+T}X(t)dt$, $C_X(\tau)=\mathbb E[(X(t+\tau)-\mu)(X(t)-\mu)]$, dan $T&gt;0$. WSS orde dua memastikan momen tidak bergantung pada $a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan Fubini $L^2$, $\mathbb E[I_T]=\mu T$ dan $\operatorname{Var}(I_T)=\int_a^{a+T}\int_a^{a+T}C_X(t-s)\,ds\,dt=2\int_0^T(T-u)C_X(u)\,du$ untuk proses real.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $C_X(u)=\sigma^2e^{-\alpha|u|}$, $\alpha&gt;0$, maka $\operatorname{Var}(I_T)=2\sigma^2[T/\alpha-(1-e^{-\alpha T})/\alpha^2]$. Latihan: periksa limit variansi saat $T\downarrow0$. Untuk $\sigma^2=4$, $\alpha=2$, dan $T=1$, diperoleh $\operatorname{Var}(I_T)=2+2e^{-2}\approx2,271$.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan proses WSS orde dua real dan integral pada interval terbatas ada dalam MS. Tidak dibahas inferensi spektral, estimasi empiris autokovariansi, atau perilaku asimtotik deret waktu.</p>
  <h4>Keterkaitan</h4><p>Rumus ini menerapkan pertukaran ekspektasi-integral subbab C dan kriteria kernel subbab B. Pada subbab E, rumus yang sama menghasilkan variansi akumulator dan keluaran rata-rata bergerak.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai autokorelasi sebagai autokovariansi tanpa mengurangi $\mu^2$. Faktor dua pada bentuk satu integral memerlukan kovariansi real yang genap; batas waktu harus menghasilkan panjang $T$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Aplikasi pada Akumulator dan Filter Rata-Rata Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Aplikasi pada Akumulator dan Filter Rata-Rata Bergerak pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hasil integral MS pada dua sistem waktu sederhana, yaitu akumulator dan rata-rata bergerak, dengan menentukan mean serta variansi keluarannya dari parameter WSS masukan.</p>
  <h4>Poin bahasan</h4><p>Definisikan akumulator $A(t)=\int_0^tX(s)ds$ untuk $t\ge0$ dan rata-rata bergerak $M_T(t)=T^{-1}\int_{t-T}^tX(s)ds$ untuk $T&gt;0$. Keduanya merupakan peubah acak terdefinisi melalui integral MS.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk masukan real WSS bermean $\mu$ dan berkovariansi $C_X(\tau)$, tulis $A(t)$ dan $M_T(t)$ seperti di atas. Anggap integral pada interval terbatas ada dalam MS; $C_X$ genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diperoleh $\mathbb E[A(t)]=\mu t$ dan $\operatorname{Var}A(t)=2\int_0^t(t-u)C_X(u)du$. Selanjutnya $\mathbb E[M_T(t)]=\mu$ dan $\operatorname{Var}M_T(t)=\frac{2}{T^2}\int_0^T(T-u)C_X(u)du$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk masukan dengan $C_X(u)=\sigma^2e^{-\alpha|u|}$, variansi akumulator mengikuti rumus subbab D dengan $T=t$; variansi $M_T(t)$ adalah variansi itu dibagi $T^2$. Latihan: kaji saat $T$ membesar. Untuk $\sigma^2=\alpha=T=1$, diperoleh $\operatorname{Var}A(1)=2/e\approx0,736$ dan $\operatorname{Var}M_1(t)=2/e\approx0,736$.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi terbatas pada integral waktu berbobot konstan dengan batas hingga dan masukan WSS orde dua. Tidak membahas rancangan filter, respons frekuensi, penyaringan optimal, atau estimasi statistik keluaran.</p>
  <h4>Keterkaitan</h4><p>Akumulator menggunakan integral dari titik awal tetap, sedangkan jendela rata-rata bergerak memiliki panjang tetap. Mean dan variansi keduanya merupakan penerapan langsung Fubini $L^2$ serta rumus WSS subbab D.</p>
  <h4>Kesalahan umum</h4><p>Jangan membagi variansi akumulator dengan $T$ saat membentuk rata-rata: skala integral adalah $1/T$, sehingga variansi dikalikan $1/T^2$. Untuk akumulator, panjang interval ialah $t$, bukan waktu absolut keluaran.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Mean-Square Calculus); Grimmett &amp; Stirzaker (2020), Bab 7 &amp; 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kerapatan Spektral Daya (PSD) dan Teorema Wiener-Khinchin</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 12 adalah Kerapatan Spektral Daya (PSD) dan Teorema Wiener-Khinchin — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Kerapatan Spektral Daya $S_X(\omega)$ melalui Transformasi Fourier</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Definisi Kerapatan Spektral Daya $S_X(\omega)$ melalui Transformasi Fourier dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan definisi spektrum sebagai transformasi Fourier kovarians untuk proses stasioner orde dua, dengan konvensi frekuensi sudut yang konsisten agar pasangan transformasi dan satuannya dapat ditafsirkan dengan benar.</p>
  <h4>Poin bahasan</h4><p>Bahas kovarians sebagai fungsi jeda, syarat integrabilitas untuk transformasi biasa, frekuensi sudut kontinu, serta faktor $2\pi$ pada transformasi balik; bedakan spektrum kovarians dari transformasi rerata proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real stasioner orde dua dengan rerata konstan, tulis $R_X(\tau)=\operatorname{Cov}(X(t+\tau),X(t))$; jika kovarians integrabel pada $\mathbb{R}$, definisikan $S_X(\omega)=\int_{-\infty}^{\infty}R_X(\tau)e^{-i\omega\tau}\,d\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan $S_X(\omega)=\int_{\mathbb{R}}R_X(\tau)e^{-i\omega\tau}\,d\tau$ dan $R_X(\tau)=\frac{1}{2\pi}\int_{\mathbb{R}}S_X(\omega)e^{i\omega\tau}\,d\omega$, bila syarat inversi Fourier berlaku; tetapkan konvensi sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X(\tau)=\sigma^2e^{-a|\tau|}$, dengan $a&gt;0$, hitung integral Fourier dan periksa hasil $S_X(\omega)=2a\sigma^2/(a^2+\omega^2)$; latihan dapat meminta verifikasi transformasi balik pada $\tau=0$. Dengan $a=\sigma^2=1$, diperoleh $S_X(\omega)=2/(1+\omega^2)$ dan transformasi balik pada $\tau=0$ menghasilkan $R_X(0)=1$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memakai transformasi Fourier fungsi kovarians integrabel; spektrum sebagai ukuran untuk kovarians yang tidak memiliki transformasi biasa tidak dikembangkan. Jangan mengalihkannya ke estimasi spektrum dari data empiris deret waktu.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi dasar teorema Wiener–Khinchin dan perhitungan daya pada subbab berikutnya; faktor $1/(2\pi)$ pada transformasi balik menentukan hubungan tepat antara nilai kovarians dan integral spektrum.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah menghilangkan faktor $1/(2\pi)$ pada invers, menukar tanda eksponen tanpa menyesuaikan pasangan transformasi, atau memakai transformasi rerata sebagai pengganti transformasi kovarians.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Teorema Wiener-Khinchin untuk Proses Waktu Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Teorema Wiener-Khinchin untuk Proses Waktu Kontinu untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa untuk proses stasioner orde dua, kovarians dan kerapatan spektral daya membentuk pasangan Fourier di bawah syarat yang sesuai, sehingga struktur ketergantungan menurut jeda dapat dikaji pada frekuensi.</p>
  <h4>Poin bahasan</h4><p>Nyatakan syarat kovarians integrabel bagi bentuk fungsi biasa, rumus transformasi maju dan balik, serta peran stasioneritas orde dua. Tekankan bahwa teorema menghubungkan kovarians, bukan langsung lintasan sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil $R_X(\tau)=\operatorname{Cov}(X(t+\tau),X(t))$ untuk proses real stasioner orde dua. Dengan konvensi $e^{-i\omega\tau}$ dan kovarians integrabel, $S_X$ ialah transformasi Fourier $R_X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema memberi $S_X(\omega)=\int_{\mathbb{R}}R_X(\tau)e^{-i\omega\tau}\,d\tau$ dan $R_X(\tau)=\frac{1}{2\pi}\int_{\mathbb{R}}S_X(\omega)e^{i\omega\tau}\,d\omega$; gunakan rumus balik saat syarat inversi terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kovarians eksponensial $R_X(\tau)=\sigma^2e^{-a|\tau|}$, $a&gt;0$, terapkan transformasi Fourier dan dapatkan $S_X(\omega)=2a\sigma^2/(a^2+\omega^2)$; substitusi balik menguji faktor normalisasi. Untuk $a=\sigma^2=1$, diperoleh $S_X(\omega)=2/(1+\omega^2)$; substitusi balik pada $\tau=0$ memberikan $R_X(0)=1$.</p>
  <h4>Batas Cakupan</h4><p>Bentuk integral sebagai kerapatan memerlukan asumsi regularitas seperti integrabilitas kovarians. Kasus spektrum singular atau teorema untuk proses nonstasioner berada di luar uraian pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Teorema ini memberi landasan bagi simetri dan non-negativitas spektrum serta identitas daya rata-rata; pada subbab diskret, integral kontinu diganti dengan deret Fourier yang periodik.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan teorema hanya dari transformasi formal tanpa menyebut syaratnya, mencampur kovarians dengan autokorelasi tak terpusat, atau mengabaikan normalisasi $1/(2\pi)$ pada hubungan balik.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Sifat Non-Negatif, Simetri Genap, dan Real dari $S_X(\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Sifat Non-Negatif, Simetri Genap, dan Real dari $S_X(\omega)$ sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan menafsirkan sifat dasar spektrum proses real stasioner: nilainya real, genap, dan tidak negatif, dengan mengaitkannya pada simetri kovarians serta varians kombinasi linear.</p>
  <h4>Poin bahasan</h4><p>Gunakan $R_X(-\tau)=R_X(\tau)$ untuk proses real stasioner dan positif-semidefinit kovarians. Bedakan realitas dan genap dari non-negativitas; ketiganya bukan sekadar konsekuensi bentuk grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $X(t)$ real dan stasioner orde dua, kovarians memenuhi $R_X(-\tau)=R_X(\tau)$. Jika $S_X$ didefinisikan sebagai transformasi Fourier kovarians integrabel, sifat tersebut memberi spektrum real dan genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari simetri, $S_X(\omega)=\int R_X(\tau)\cos(\omega\tau)\,d\tau$ sehingga real dan genap. Positif-semidefinit kovarians mengimplikasikan $S_X(\omega)\geq0$ hampir di mana-mana dalam kerangka kerapatan biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa $S_X(\omega)=2a\sigma^2/(a^2+\omega^2)$ untuk $a,\sigma^2&gt;0$: nilainya real, genap, dan positif. Latihan dapat meminta mengidentifikasi sifat yang gagal pada fungsi kandidat. Untuk $a=2$ dan $\sigma^2=3$, diperoleh $S_X(\omega)=12/(4+\omega^2)$, sehingga $S_X(0)=3$ dan nilainya real, genap, serta positif.</p>
  <h4>Batas Cakupan</h4><p>Sifat ini dinyatakan untuk proses real dan spektrum kerapatan biasa di bawah asumsi teorema. Untuk proses kompleks, simetri umumnya menjadi konjugat, bukan kegenapan; spektrum ukuran tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Simetri kovarians yang diperoleh dari stasioneritas menghasilkan realitas dan kegenapan, sedangkan sifat varians kovarians menghasilkan non-negativitas; ketiganya mendukung pemeriksaan hasil transformasi pada subbab A–B.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap setiap fungsi real-genap otomatis merupakan spektrum yang sah: non-negativitas juga diperlukan. Untuk proses kompleks, jangan mengeklaim $S_X$ genap tanpa syarat tambahan.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Kerapatan Spektral Daya Proses Waktu Diskret (DTFT)</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Kerapatan Spektral Daya Proses Waktu Diskret (DTFT) dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan spektrum proses waktu diskret melalui transformasi Fourier diskret waktu kovarians, dengan memperhatikan frekuensi ternormalisasi, periodisitas $2\pi$, serta pasangan deret dan integral invers.</p>
  <h4>Poin bahasan</h4><p>Uraikan kovarians pada jeda bilangan bulat, konvensi DTFT, periodisitas spektrum, dan syarat konvergensi deret. Bedakan frekuensi ternormalisasi dari frekuensi sudut kontinu yang berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real stasioner diskret, definisikan $R_X[k]=\operatorname{Cov}(X[n+k],X[n])$. Jika deret kovarians absolut konvergen, kerapatan spektralnya ialah DTFT $S_X(\omega)=\sum_{k\in\mathbb{Z}}R_X[k]e^{-i\omega k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan DTFT ialah $S_X(\omega)=\sum_{k\in\mathbb{Z}}R_X[k]e^{-i\omega k}$ dan $R_X[k]=\frac{1}{2\pi}\int_{-\pi}^{\pi}S_X(\omega)e^{i\omega k}\,d\omega$; berlaku periodisitas $S_X(\omega+2\pi)=S_X(\omega)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_X[k]=\sigma^2\rho^{|k|}$ dengan $|\rho|&lt;1$, gunakan deret geometri untuk memperoleh $S_X(\omega)=\sigma^2(1-\rho^2)/(1-2\rho\cos\omega+\rho^2)$; periksa periodisitas dan non-negativitasnya. Sebagai contoh, untuk $\sigma^2=4$ dan $\rho=0,5$, diperoleh $S_X(0)=12$ serta $S_X(\pi)=\frac{4}{3}$, dan keduanya tidak negatif.</p>
  <h4>Batas Cakupan</h4><p>Uraian membahas DTFT kovarians teoretis, bukan periodogram atau prosedur estimasi dari sampel. Analisis deret waktu statistik empiris lanjut serta model rantai Markov tidak termasuk dalam subbab ini.</p>
  <h4>Keterkaitan</h4><p>DTFT adalah analog diskret transformasi Fourier kontinu pada subbab A–B; rentang fundamental $[-\pi,\pi]$ dan periodisitasnya menentukan bentuk rumus Parseval untuk daya rata-rata.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai batas frekuensi $\mathbb{R}$ untuk integral invers DTFT, menghilangkan periodisitas $2\pi$, atau mencampur indeks jeda bulat $k$ dengan jeda kontinu $\tau$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Teorema Parseval dan Total Daya Rata-Rata $R_X(0)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Teorema Parseval dan Total Daya Rata-Rata $R_X(0)$ agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan nilai kovarians pada jeda nol dengan integral kerapatan spektral, sehingga total daya rata-rata terpusat dapat dihitung dari spektrum pada kasus kontinu maupun diskret.</p>
  <h4>Poin bahasan</h4><p>Jelaskan Parseval sebagai konsekuensi pasangan Fourier, bedakan kovarians nol-jeda dari momen kuadrat tak terpusat, dan nyatakan domain integral sesuai waktu kontinu atau diskret serta normalisasinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real stasioner orde dua, $R_X(0)=\operatorname{Var}(X(t))$ bila $R_X$ adalah kovarians. Jika spektrum didefinisikan sebagai transformasi Fourier kovarians, integral spektrum merepresentasikan daya rata-rata terpusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam waktu kontinu, $R_X(0)=\frac{1}{2\pi}\int_{-\infty}^{\infty}S_X(\omega)\,d\omega$; dalam waktu diskret, $R_X[0]=\frac{1}{2\pi}\int_{-\pi}^{\pi}S_X(\omega)\,d\omega$, jika pasangan Fourier berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $S_X(\omega)=2a\sigma^2/(a^2+\omega^2)$, $a&gt;0$, integrasi pada $\mathbb{R}$ dengan faktor $1/(2\pi)$ menghasilkan $R_X(0)=\sigma^2$; latihan dapat menguji normalisasi yang sama pada DTFT. Pada waktu diskret, jika $S_X(\omega)=1+\cos\omega$, maka integrasi pada $[-\pi,\pi]$ memberikan daya rata-rata $R_X[0]=1$.</p>
  <h4>Batas Cakupan</h4><p>Identitas ini menyatakan daya varians jika spektrum dibentuk dari kovarians. Daya total yang memasukkan rerata tak nol memerlukan komponen rerata tersendiri; pengukuran daya empiris dan estimasinya tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Parseval menutup hubungan antara representasi jeda dan frekuensi yang dibangun oleh Wiener–Khinchin; sifat spektrum non-negatif memastikan integral daya tidak negatif pada kedua domain waktu.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menghapus faktor $1/(2\pi)$, mengintegralkan spektrum diskret di seluruh $\mathbb{R}$, atau menyamakan varians dengan $\mathbb{E}[X(t)^2]$ ketika rerata proses tidak nol.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kerapatan Spektral Silang dan Koherensi</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 13 adalah Kerapatan Spektral Silang dan Koherensi — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Cross-Spectral Density $S_{XY}(\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Definisi Cross-Spectral Density $S_{XY}(\omega)$ menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kerapatan spektral silang sebagai representasi frekuensi kovarians silang dua proses yang stasioner bersama, sehingga hubungan linear pada tiap frekuensi dapat dikaji tanpa mengubahnya menjadi klaim sebab-akibat.</p>
  <h4>Poin bahasan</h4><p>Bahas kovarians silang terhadap selisih waktu, transformasi Fourier, dan syarat keberadaan spektrum sebagai fungsi. Bedakan kerapatan spektral silang dari spektrum daya tunggal serta nyatakan konvensi tanda dan faktor normalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses riil $X,Y$ yang stasioner bersama, tetapkan $R_{XY}(\tau)=\operatorname{Cov}(X(t+\tau),Y(t))$. Jika $R_{XY}$ terintegralkan, definisikan $S_{XY}(\omega)=\int_{\mathbb R}R_{XY}(\tau)e^{-i\omega\tau}\,d\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi Fourier tersebut, inversi ialah $R_{XY}(\tau)=(2\pi)^{-1}\int_{\mathbb R}S_{XY}(\omega)e^{i\omega\tau}\,d\omega$. Periksa dahulu stasioneritas bersama dan integrabilitas kovarians; jangan mencampur frekuensi sudut dengan frekuensi siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $Y=X$ untuk memperoleh $S_{XX}(\omega)$, yang bernilai riil dan taknegatif. Latihan: dari kovarians silang eksponensial yang terintegralkan, hitung transformasi Fourier-nya dan verifikasi bahwa inversi mengembalikan $R_{XY}(\tau)$. Sebagai contoh, jika $R_{XY}(\tau)=e^{-|\tau|}$, maka $S_{XY}(\omega)=\frac{2}{1+\omega^2}$ dan inversinya pada $\tau=0$ menghasilkan $R_{XY}(0)=1$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi teoretis untuk proses stasioner bersama dan spektrum sebagai transformasi kovarians. Tidak mencakup estimasi spektrum dari data, pemilihan jendela, uji signifikansi, atau metode deret waktu empiris tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi dasar simetri konjugat, batas Cauchy–Schwarz, dan koherensi pada subbab berikutnya. Spektrum silang kompleks memuat informasi amplitudo dan fasa yang tidak terdapat pada spektrum daya masing-masing proses.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah membalik urutan $X,Y$ tanpa membalik lag, menghilangkan tanda eksponensial yang telah disepakati, atau menganggap $S_{XY}$ selalu riil dan taknegatif seperti spektrum daya tunggal.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Sifat Simetri Konjugat $S_{XY}(\omega) = S_{YX}^*(\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Sifat Simetri Konjugat $S_{XY}(\omega) = S_{YX}^*(\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan simetri konjugat antara spektrum silang dua proses riil stasioner bersama. Hasil ini menjelaskan mengapa pertukaran urutan proses mengubah tanda fasa, tetapi tidak mengubah magnitudo spektrum.</p>
  <h4>Poin bahasan</h4><p>Hubungkan identitas kovarians silang $R_{YX}(\tau)=R_{XY}(-\tau)$ dengan transformasi Fourier yang memakai $e^{-i\omega\tau}$. Tegaskan bahwa relasi yang diperoleh bergantung pada proses riil dan konvensi lag yang telah ditetapkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $R_{XY}(\tau)=\operatorname{Cov}(X(t+\tau),Y(t))$ dan proses riil stasioner bersama, berlaku $R_{YX}(\tau)=R_{XY}(-\tau)$. Tanda bintang pada $S_{XY}^*(\omega)$ menyatakan konjugat kompleks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasikan identitas lag dengan konvensi Fourier subbab A: substitusi $u=-\tau$ memberi $S_{YX}(\omega)=S_{XY}^*(\omega)$, atau $S_{XY}(\omega)=S_{YX}^*(\omega)$. Akibatnya, kedua spektrum memiliki magnitudo sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada suatu frekuensi $S_{XY}=a+ib$, maka $S_{YX}=a-ib$; bagian riil sama dan bagian imajiner berlawanan tanda. Latihan: buktikan identitas tersebut langsung dari integral Fourier, bukan dari dugaan simetri. Untuk $S_{XY}=3+4i$, diperoleh $S_{YX}=3-4i$; keduanya bermagnitudo $5$, dengan bagian imajiner berlawanan tanda.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan ini dibatasi pada proses riil dengan stasioneritas bersama dan definisi kovarians silang yang dinyatakan. Untuk proses kompleks, simetri lag dan konjugasi memerlukan definisi kovarians yang sesuai dan tidak boleh diasumsikan begitu saja.</p>
  <h4>Keterkaitan</h4><p>Simetri ini melengkapi definisi spektrum silang dan mendukung interpretasi fasa pada subbab E. Bersama ketaksamaan spektral, ia juga menunjukkan bahwa matriks spektrum dua proses bersifat Hermitian pada hampir setiap frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan $S_{XY}=S_{YX}$ kecuali spektrum silang kebetulan riil. Kekeliruan lain ialah menerapkan relasi konjugat pada proses kompleks tanpa memeriksa konvensi kovarians serta definisi spektrumnya.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Ketidaksamaan Cauchy-Schwarz Spektral</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Ketidaksamaan Cauchy-Schwarz Spektral pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas universal bagi besar spektrum silang relatif terhadap spektrum daya kedua proses. Ketaksamaan ini memastikan bahwa hubungan silang tidak melampaui daya yang tersedia pada masing-masing proses di frekuensi yang sama.</p>
  <h4>Poin bahasan</h4><p>Nyatakan ketaksamaan hampir di setiap frekuensi untuk spektrum yang mempunyai kerapatan. Jelaskan kaitannya dengan matriks spektrum Hermitian semidefinit positif dan bedakan batas spektral ini dari Cauchy–Schwarz biasa pada kovarians.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuliskan $S_{XX}(\omega)$ dan $S_{YY}(\omega)$ untuk kerapatan spektral daya, serta $S_{XY}(\omega)$ untuk spektrum silang dengan konvensi Bab 13. Semua kerapatan di sini merujuk pada proses riil stasioner bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk hampir setiap $\omega$, berlaku $|S_{XY}(\omega)|^2\leq S_{XX}(\omega)S_{YY}(\omega)$. Uji dengan membentuk determinan matriks spektrum $\begin{pmatrix}S_{XX}&amp;S_{XY}\\S_{YX}&amp;S_{YY}\end{pmatrix}\geq0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $S_{XX}=4$ dan $S_{YY}=9$ pada frekuensi tertentu, maka $|S_{XY}|\leq6$. Latihan: tentukan batas magnitudo saat salah satu spektrum daya nol dan jelaskan akibatnya bagi spektrum silang pada frekuensi itu.</p>
  <h4>Batas Cakupan</h4><p>Ketaksamaan dibahas untuk kerapatan spektral dan berlaku hampir di mana-mana, bukan sebagai prosedur estimasi dari sampel. Kasus spektrum yang memiliki komponen singular memerlukan formulasi ukuran dan tidak dikembangkan pada subbab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Pembatasan ini menjamin penyebut dan pembilang koherensi memenuhi $0\leq|\gamma_{XY}|^2\leq1$ ketika spektrum daya positif. Ia juga menghubungkan struktur matriks spektrum dengan simetri konjugat subbab B.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghapus kuadrat pada kedua sisi, membandingkan spektrum pada frekuensi berbeda, atau menyatakan kesamaan selalu berlaku. Kesamaan hanya terjadi pada kondisi degenerat tertentu, bukan konsekuensi umum stasioneritas bersama.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Fungsi Koherensi Kuadrat $|\gamma_{XY}(\omega)|^2$</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Fungsi Koherensi Kuadrat $|\gamma_{XY}(\omega)|^2$ dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan koherensi kuadrat sebagai ukuran ternormalisasi hubungan linear antara dua proses pada frekuensi tertentu. Normalisasi memungkinkan perbandingan lintas frekuensi tanpa menyamakan koherensi dengan korelasi empiris.</p>
  <h4>Poin bahasan</h4><p>Definisikan rasio kuadrat spektrum silang terhadap hasil kali spektrum daya. Jelaskan rentang nilainya, syarat penyebut positif, dan arti batas nol maupun satu secara hati-hati dalam kerangka hubungan spektral.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $S_{XX}(\omega)S_{YY}(\omega)&gt;0$, definisikan $|\gamma_{XY}(\omega)|^2=|S_{XY}(\omega)|^2/[S_{XX}(\omega)S_{YY}(\omega)]$. Koherensi kuadrat bernilai riil meskipun $S_{XY}$ kompleks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $|S_{XY}|^2=S_{XY}S_{XY}^*$, lalu bagi dengan $S_{XX}S_{YY}$. Dari ketaksamaan Cauchy–Schwarz diperoleh $0\leq|\gamma_{XY}|^2\leq1$ hampir di setiap frekuensi dengan penyebut positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $S_{XX}=4$, $S_{YY}=9$, dan $S_{XY}=3+4i$, maka $|S_{XY}|^2=25$ dan koherensi kuadrat $25/36$. Latihan: verifikasi bahwa contoh memenuhi batas spektral.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menitikberatkan definisi populasi untuk proses stasioner bersama. Tidak mencakup estimator koherensi, bias dan varians sampel, ambang uji, ataupun interpretasi kausal dari nilai koherensi yang tinggi.</p>
  <h4>Keterkaitan</h4><p>Koherensi kuadrat menggabungkan spektrum silang pada A dan batas pada C, sedangkan fasa spektrum silang tetap membawa informasi yang hilang setelah magnitudo dikuadratkan. Karena itu, koherensi dan fasa perlu dibaca bersama.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai $S_{XY}^2$ sebagai pengganti $|S_{XY}|^2$, sebab spektrum silang dapat kompleks. Nilai koherensi juga tidak terdefinisi melalui rasio tersebut jika salah satu spektrum daya nol.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Interpretasi Fasa Spektrum Silang terhadap Keterlambatan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Interpretasi Fasa Spektrum Silang terhadap Keterlambatan Waktu untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan fasa spektrum silang sebagai petunjuk pergeseran waktu relatif pada komponen frekuensi, dengan menegaskan bahwa tandanya bergantung pada konvensi Fourier dan urutan proses, bukan bukti hubungan sebab-akibat.</p>
  <h4>Poin bahasan</h4><p>Hubungkan argumen kompleks $S_{XY}(\omega)$ dengan pergeseran waktu pada model tertunda. Nyatakan konvensi lag dan transformasi yang digunakan, lalu bedakan fasa linear akibat jeda tetap dari fasa umum yang dapat berubah terhadap frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fasa silang didefinisikan sebagai $\arg S_{XY}(\omega)$ apabila $S_{XY}(\omega)\ne0$. Gunakan $R_{XY}(\tau)=\operatorname{Cov}(X(t+\tau),Y(t))$ dan transformasi Fourier bertanda $e^{-i\omega\tau}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $Y(t)=X(t-d)$ untuk jeda $d$ dan kovarians terdefinisi, maka $R_{XY}(\tau)=R_{XX}(\tau+d)$ sehingga $S_{XY}(\omega)=e^{i\omega d}S_{XX}(\omega)$. Fasa bertambah $\omega d$ modulo $2\pi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jeda $d&gt;0$, model tersebut memberi kemiringan fasa $d$ terhadap $\omega$ pada rentang tanpa lompatan fase. Latihan: balik urutan proses dan gunakan $S_{YX}=S_{XY}^*$ untuk menentukan perubahan tanda fasa. Untuk jeda $d=2$ pada frekuensi $\omega=\frac{\pi}{4}$, perubahan fasa ialah $\frac{\pi}{2}$ radian, sedangkan pembalikan urutan proses memberi $-\frac{\pi}{2}$ radian.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi jeda dibatasi pada model pergeseran sederhana dan konvensi yang dinyatakan. Tidak mencakup estimasi keterlambatan dari data, pembukaan fase terbungkus, atau kesimpulan kausal dari pola fasa.</p>
  <h4>Keterkaitan</h4><p>Fasa melengkapi koherensi kuadrat: koherensi mengukur kuatnya keterkaitan spektral, sedangkan argumen $S_{XY}$ menunjukkan pergeseran relatif. Simetri konjugat memastikan pertukaran $X,Y$ membalik tanda fasa.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan jeda dari fasa tanpa menyebut konvensi tanda, urutan proses, dan frekuensi. Fasa tidak terdefinisi saat spektrum silang nol, terbungkus modulo $2\pi$, dan tidak dengan sendirinya membuktikan sebab-akibat.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sistem LTI dengan Masukan Proses Stasioner</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 14 adalah Sistem LTI dengan Masukan Proses Stasioner — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Tanggapan Keluaran Sistem LTI melalui Integral Konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Tanggapan Keluaran Sistem LTI melalui Integral Konvolusi sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan keluaran sistem linear tak berubah waktu (LTI) dari masukan acak melalui konvolusi, serta menetapkan syarat agar integral tersebut terdefinisi sebagai peubah acak atau limit dalam mean kuadrat.</p>
  <h4>Poin bahasan</h4><p>Uraikan respons impuls h, prinsip superposisi, dan representasi keluaran sebagai kombinasi berbobot nilai masukan terdahulu. Bedakan konvolusi deterministik dengan integral stokastik; yang terakhir tidak diperlukan bila masukan berupa proses biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk waktu kontinu, h(t) adalah respons sistem terhadap impuls satuan dan x(t) masukan. Keluaran ditulis y(t)=(h*x)(t); variabel integrasi u menyatakan jeda, sehingga x(t-u) adalah masukan pada waktu lampau bila h kausal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan y(t)=∫_{−∞}^{∞}h(u)x(t−u)du; untuk sistem kausal, h(u)=0 saat u&lt;0 dan integral menjadi ∫_0^∞. Periksa integrabilitas atau keberadaan integral mean-kuadrat sebelum menukar integral dan nilai harapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk h(t)=e^{−at}1_{t≥0}, a&gt;0, tuliskan y(t)=∫_0^∞e^{−au}x(t−u)du. Latihan: tentukan keluaran bagi masukan konstan dan impuls, lalu periksa apakah hasilnya sesuai respons sistem. Dengan $a=2$ dan masukan konstan $x(t)=3$, integral konvolusi menghasilkan keluaran konstan $y(t)=\frac{3}{2}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada sistem LTI waktu kontinu dan konvolusi deterministik dengan proses masukan. Tidak dibahas realisasi rangkaian, solusi persamaan diferensial secara umum, atau sistem dengan parameter berubah terhadap waktu.</p>
  <h4>Keterkaitan</h4><p>Representasi konvolusi menjadi landasan pengujian kestabilan BIBO dan perhitungan momen keluaran. Dengan h yang sama, respons frekuensi H(ω) menghubungkan konvolusi pada domain waktu dengan perkalian pada domain frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti x(t−u) dengan x(t+u) tanpa mengubah definisi konvolusi; kesalahan tanda menggeser masukan ke masa depan. Jangan pula menganggap integral pasti ada hanya karena rumus formalnya dapat ditulis.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>B. Kestabilan BIBO dan Pelestarian Sifat WSS pada Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Kestabilan BIBO dan Pelestarian Sifat WSS pada Keluaran dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat kestabilan masukan-terbatas, keluaran-terbatas (BIBO) bagi sistem LTI, lalu menunjukkan kapan pemrosesan tersebut mempertahankan stasioneritas orde dua (WSS) pada keluaran.</p>
  <h4>Poin bahasan</h4><p>Untuk respons impuls biasa, integrabilitas absolut h menjamin kestabilan BIBO. Jika masukan WSS memiliki momen kedua hingga, sistem LTI dengan konvolusi yang terdefinisi menghasilkan rerata konstan dan autokorelasi yang hanya bergantung pada jeda.</p>
  <h4>Definisi &amp; notasi</h4><p>BIBO berarti setiap masukan dengan sup_t|x(t)|&lt;∞ menghasilkan keluaran terbatas. WSS berarti E[X(t)]=μ_X konstan dan R_X(t,s)=R_X(s−t), dengan momen kedua hingga; h(t) adalah respons impuls sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat BIBO kontinu ialah ∫_{−∞}^{∞}|h(u)|du&lt;∞, sehingga |y(t)|≤||x||∞||h||_1. Untuk masukan WSS, E[Y(t)]=μ_X∫h(u)du; autokorelasi keluaran hanya bergantung pada selisih waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Respons h(t)=e^{−at}1_{t≥0}, a&gt;0, memenuhi ∫|h|=1/a, sehingga sistem BIBO stabil. Latihan: hitung rerata keluaran untuk μ_X≠0 dan jelaskan mengapa kestasioneran tidak menuntut masukan bermean nol. Untuk $a=2$ dan masukan WSS bermean $\mu_X=3$, rerata keluaran adalah $E[Y(t)]=\frac{3}{2}$, meskipun rerata masukannya tidak nol.</p>
  <h4>Batas Cakupan</h4><p>Syarat integrabilitas absolut dipakai sebagai kondisi cukup yang praktis, bukan klasifikasi lengkap kestabilan untuk semua sistem atau masukan. Tidak dibahas kestabilan internal, sistem nonlinear, maupun estimasi kestasioneran dari data.</p>
  <h4>Keterkaitan</h4><p>Kestabilan memastikan respons terhadap masukan terbatas tetap terkendali; asumsi WSS dan keberadaan momen memungkinkan autokorelasi keluaran dihitung. Hasil berikutnya menghubungkan autokorelasi tersebut dengan fungsi transfer.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan BIBO dengan pelestarian WSS: keduanya memiliki asumsi berbeda. Integrabilitas h menjamin kestabilan BIBO, sedangkan WSS keluaran juga memerlukan momen masukan yang sesuai dan konvolusi yang terdefinisi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>C. Relasi Autokorelasi Masukan-Keluaran dan Autokorelasi Silang</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Relasi Autokorelasi Masukan-Keluaran dan Autokorelasi Silang agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan autokorelasi dan autokorelasi silang antara masukan WSS dan keluaran LTI, dengan menetapkan konvensi jeda secara eksplisit agar tanda argumen tidak ambigu.</p>
  <h4>Poin bahasan</h4><p>Gunakan keluaran y(t)=∫h(u)x(t−u)du untuk memperoleh R_XY(τ) dari R_X. Autokorelasi keluaran memerlukan dua integrasi atas respons impuls; hasilnya bergantung pada jeda τ, bukan waktu absolut.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses real WSS, tetapkan R_X(τ)=E[X(t)X(t+τ)] dan R_XY(τ)=E[X(t)Y(t+τ)]. Autokorelasi keluaran ialah R_Y(τ)=E[Y(t)Y(t+τ)]; jika proses kompleks, gunakan konjugasi pada faktor kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi tersebut, R_XY(τ)=∫h(v)R_X(τ−v)dv dan R_Y(τ)=∫∫h(u)h(v)R_X(τ+u−v)dudv. Rumus berlaku bila pertukaran integral dan nilai harapan dibenarkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika masukan memiliki R_X(τ)=σ²e^{−b|τ|}, b&gt;0, substitusikan fungsi ini ke integral R_XY untuk respons impuls kausal yang dipilih. Latihan: cek nilai R_XY(0) dan bandingkan definisinya dengan R_Y(0). Dengan pilihan $h(v)=e^{-v}\mathbf{1}_{v\ge0}$, $\sigma^2=b=1$, diperoleh $R_{XY}(0)=R_Y(0)=\frac12$, sehingga keduanya sama.</p>
  <h4>Batas Cakupan</h4><p>Rumus diturunkan untuk sistem LTI skalar waktu kontinu dan proses WSS dengan momen kedua hingga. Tidak dibahas korelasi silang antarkanal vektor, proses siklostasioner, atau inferensi korelasi dari pengamatan terbatas.</p>
  <h4>Keterkaitan</h4><p>Konvolusi autokorelasi masukan dengan respons impuls memberikan korelasi silang; dua respons impuls diperlukan untuk autokorelasi keluaran. Transformasi Fourier atas relasi ini menghasilkan hubungan spektral pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Konvensi R_XY(τ)=E[X(t)Y(t+τ)] berbeda dari konvensi yang menukar urutan proses. Menukar urutan atau mengganti tanda τ mengubah argumen rumus; tuliskan definisi sebelum menerapkan hasil.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>D. Relasi Spektral $S_Y(\omega) = |H(\omega)|^2 S_X(\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Relasi Spektral $S_Y(\omega) = |H(\omega)|^2 S_X(\omega)$ menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperoleh hubungan spektrum keluaran dan masukan sistem LTI, serta menjelaskan asumsi transformasi Fourier dan konvensi frekuensi sudut yang membuat faktor |H(ω)|² muncul.</p>
  <h4>Poin bahasan</h4><p>Transformasi Fourier atas relasi autokorelasi menghasilkan perkalian spektrum masukan dengan kuadrat magnitudo respons frekuensi. Hubungan berlaku bagi spektrum proses WSS dan sistem LTI yang memenuhi syarat kestabilan serta keberadaan besaran terkait.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisikan H(ω)=∫h(t)e^{−iωt}dt dan S_X(ω)=∫R_X(τ)e^{−iωτ}dτ bila transformasi biasa ada. Untuk spektrum berukuran atau memiliki garis spektral, relasi dipahami dalam arti ukuran spektral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masukan WSS melalui sistem LTI, S_Y(ω)=|H(ω)|²S_X(ω). Jika digunakan autokorelasi terpusat, rumus menyatakan spektrum fluktuasi; untuk PSD penuh, komponen rerata tak nol turut muncul sebagai garis pada ω=0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk H(ω)=ω_c/(ω_c+iω), terapkan |H(ω)|²=ω_c²/(ω_c²+ω²) pada S_X(ω). Latihan: tentukan pita frekuensi yang paling dilemahkan dan cek apakah S_Y(ω) tetap taknegatif. Jika $\omega_c=1$ dan $S_X(\omega)=2$, maka $S_Y(1)=1$; frekuensi tinggi paling dilemahkan, sedangkan $S_Y(\omega)\ge0$ untuk semua $\omega$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memakai waktu kontinu dan frekuensi sudut dalam radian per satuan waktu. Tidak dibahas aliasing, transformasi Fourier diskret, spektrum empiris, atau metode estimasi spektral dari data deret waktu.</p>
  <h4>Keterkaitan</h4><p>Hubungan spektral merangkum konvolusi korelasi pada domain waktu dan menjadi alat menghitung daya keluaran. Penerapan pada spektrum putih menghasilkan varians derau tersaring dan menjadi dasar definisi lebar pita derau ekuivalen.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai H(ω) alih-alih |H(ω)|² untuk PSD keluaran; daya melibatkan magnitudo kuadrat. Jangan pula mencampur frekuensi sudut ω dengan frekuensi f tanpa faktor 2π pada definisi transformasi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>E. Derau Putih melalui Filter Low-Pass Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Derau Putih melalui Filter Low-Pass Orde Satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keluaran filter low-pass orde satu ketika masukannya derau putih, dengan membedakan PSD dua sisi dari satu sisi dan mengaitkan pelebaran waktu korelasi dengan varians keluaran.</p>
  <h4>Poin bahasan</h4><p>Filter kausal orde satu memiliki respons impuls eksponensial dan respons frekuensi yang meredam frekuensi tinggi. Untuk derau putih ideal ber-PSD konstan, PSD keluaran berbentuk Lorentz dan varians diperoleh dengan integrasi spektrum.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil h(t)=ω_c e^{−ω_ct}1_{t≥0}, ω_c&gt;0, sehingga H(ω)=ω_c/(ω_c+iω). Derau putih real ber-PSD dua sisi S_X(ω)=N_0/2; ω_c dinyatakan dalam radian per satuan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_Y(ω)=(N_0/2)ω_c²/(ω_c²+ω²). Dengan R_Y(0)=(1/2π)∫S_Y(ω)dω, diperoleh varians keluaran N_0ω_c/4; hasil ini memakai konvensi PSD dua sisi dan rerata nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N_0=2 dan ω_c=4 rad/s, varians keluaran ialah 2. Latihan: hitung R_Y(τ) melalui transformasi Fourier balik dan periksa bahwa nilainya pada τ=0 sama dengan varians yang diperoleh.</p>
  <h4>Batas Cakupan</h4><p>Derau putih ideal diperlakukan sebagai proses WSS dalam pengertian spektral, bukan proses dengan varians masukan hingga. Pembahasan tidak mencakup noise kuantum, filter orde tinggi, ataupun desain rangkaian fisik.</p>
  <h4>Keterkaitan</h4><p>Kasus ini menerapkan S_Y=|H|²S_X dan menunjukkan bahwa pita lolos filter menentukan daya derau keluaran. Daya yang sama menjadi pembanding bagi lebar pita derau ekuivalen pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Faktor dua sering keliru saat berpindah dari PSD dua sisi N_0/2 ke PSD satu sisi N_0. Pastikan pula ω_c memakai radian per satuan waktu; menggantinya dengan f_c tanpa 2π mengubah varians.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
  <details>
  <summary><h3>F. Analisis Lebar Pita Derau Ekuivalen (Equivalent Noise Bandwidth)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Analisis Lebar Pita Derau Ekuivalen (Equivalent Noise Bandwidth) pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan lebar pita derau ekuivalen sebagai pita persegi panjang yang menghasilkan daya derau sama dengan filter aktual, serta membedakan konvensi satu sisi dan dua sisi.</p>
  <h4>Poin bahasan</h4><p>Normalisasikan kuadrat respons frekuensi terhadap gain pada frekuensi nol, lalu integrasikan di frekuensi positif untuk memperoleh ENBW satu sisi. Untuk filter low-pass orde satu, hasilnya dapat dibandingkan langsung dengan pita 3 dB.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk respons frekuensi H(f), gain DC H(0)≠0, definisikan ENBW satu sisi B_eq=∫_0^∞|H(f)|²/|H(0)|²df, dalam hertz. Ini adalah definisi untuk respons low-pass dan derau putih dua sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan S_X(f)=N_0/2 dua sisi, daya keluaran ialah N_0|H(0)|²B_eq. Untuk H(f)=1/(1+if/f_c), integrasi rasio 1/[1+(f/f_c)²] memberi B_eq=πf_c/2; pita 3 dB-nya f_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f_c=1 kHz, ENBW filter orde satu adalah sekitar 1,571 kHz, lebih besar daripada pita 3 dB sebesar 1 kHz. Latihan: verifikasi hasil dengan mengintegralkan respons kuadrat ternormalisasi.</p>
  <h4>Batas Cakupan</h4><p>Definisi dibatasi pada filter low-pass dengan gain DC tak nol dan derau putih; filter berpita, resonan, atau berpenurunan frekuensi memerlukan batas integrasi dan normalisasi yang dinyatakan tersendiri.</p>
  <h4>Keterkaitan</h4><p>ENBW mengubah bentuk spektral filter menjadi satu angka yang memudahkan perhitungan daya derau. Rumus daya bersesuaian dengan integral PSD keluaran pada relasi spektral subbab D dan contoh filter derau pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan ENBW dengan frekuensi 3 dB: untuk low-pass orde satu, nilainya π/2 kali lebih besar. Jangan mencampur definisi satu sisi dalam hertz dengan integral dua sisi atau frekuensi sudut tanpa konversi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (Spectral Density &amp; LTI); Grimmett &amp; Stirzaker (2020), Bab 9.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Konsep Dasar Ergodisitas: Rata-Rata Waktu vs Ansambel</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 15 adalah Konsep Dasar Ergodisitas: Rata-Rata Waktu vs Ansambel — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Rata-Rata Waktu Terbatas $\langle X \rangle_T$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Definisi Rata-Rata Waktu Terbatas $\langle X \rangle_T$ dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendefinisikan rata-rata waktu pada interval hingga untuk satu lintasan proses, membedakannya dari ekspektasi ansambel, serta menyatakan syarat integrabilitas yang membuat integral lintasan bermakna.</p>
  <h4>Poin bahasan</h4><p>Uraikan pemilihan titik awal, panjang pengamatan T, dan penghalusan nilai X(t) sepanjang waktu; tekankan bahwa rata-rata ini dihitung pada satu realisasi, sehingga masih merupakan peubah acak sebelum T ditetapkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses kontinu waktu X(t), t∈ℝ, dengan lintasan terintegralkan pada [0,T] dan T&gt;0, definisikan ⟨X⟩_T=(1/T)∫₀ᵀX(t)dt. Hasilnya bergantung pada realisasi dan umumnya acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan T&gt;0, ambil lintasan X(t), lalu hitung integral Lebesgue atau Riemann jika lintasan memenuhi syarat yang sesuai; bagi hasilnya dengan T. Jangan menyamakan ⟨X⟩_T dengan limit saat T→∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lintasan deterministik x(t)=a+bt, hitung ⟨x⟩_T=a+bT/2. Latihan: evaluasi rata-rata lintasan x(t)=cos(ωt+φ) pada [0,T], dengan ω, φ, dan T tetap. Untuk $\omega=1$, $\phi=0$, dan $T=\frac{\pi}{2}$, rata-rata lintasan $\cos t$ pada interval tersebut adalah $\frac{2}{\pi}$.</p>
  <h4>Batas Cakupan</h4><p>Bahas rata-rata kontinu pada interval hingga sebagai konsep probabilitas; jangan masuk ke algoritme estimasi deret waktu, pemilihan jendela empiris, atau analisis stasioner rantai Markov dan proses Poisson kompaun.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi statistik lintasan yang dibandingkan dengan mean ansambel pada subbab berikutnya; perilakunya saat T membesar menjadi dasar pembahasan ergodisitas, bukan definisi ergodisitas itu sendiri.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan faktor 1/T, menganggap integral lintasan selalu ada tanpa asumsi, atau menyebut hasilnya sebagai konstanta. Untuk proses acak, ⟨X⟩_T tetap peubah acak sebelum konvergensi dikaji.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>B. Ekspektasi Rata-Rata Waktu sebagai Penduga Tak Bias</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Ekspektasi Rata-Rata Waktu sebagai Penduga Tak Bias untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menunjukkan kapan ekspektasi rata-rata waktu sama dengan mean proses, serta menjelaskan bahwa kesamaan tersebut menjamin ketakbiasan pada T berhingga, tetapi tidak dengan sendirinya menjamin konsistensi atau ergodisitas.</p>
  <h4>Poin bahasan</h4><p>Gunakan linearitas ekspektasi dan pertukaran ekspektasi dengan integral di bawah syarat integrabilitas yang memadai. Untuk proses bermakna hingga dan mean konstan, setiap panjang pengamatan positif menghasilkan penduga tak bias bagi mean itu.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan μ(t)=E[X(t)] ada dan ∫₀ᵀE[|X(t)|]dt&lt;∞. Maka ⟨X⟩_T=(1/T)∫₀ᵀX(t)dt memiliki ekspektasi yang dapat dihitung dengan menukar ekspektasi dan integral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan syarat pertukaran integral berlaku, E[⟨X⟩_T]=(1/T)∫₀ᵀμ(t)dt. Jika X stasioner orde dua dengan mean konstan μ, hasilnya μ untuk setiap T&gt;0; jadi ⟨X⟩_T tak bias bagi μ.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X(t)=Z+ε(t), E[Z]=μ dan E[ε(t)]=0, maka E[⟨X⟩_T]=μ selama integrabilitas berlaku. Latihan: tunjukkan hasil yang sama tanpa stasioneritas jika μ(t)=μ. Jika $\mu=3$, maka untuk setiap $T>0$ berlaku $E[\langle X\rangle_T]=3$, sehingga penduga rata-rata waktunya tak bias.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketakbiasan teoretis berdasarkan hukum ekspektasi; tidak membahas galat baku dari data, pemilihan T optimal, atau prosedur inferensi statistik untuk deret waktu empiris.</p>
  <h4>Keterkaitan</h4><p>Ketakbiasan menghubungkan rata-rata lintasan berhingga dengan mean ansambel, sedangkan subbab ergodisitas menanyakan konvergensi lintasan ketika T→∞; keduanya merupakan sifat yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa penduga tak bias pasti mendekati μ untuk satu lintasan. Kesamaan ekspektasi hanya mengendalikan nilai rata-rata atas ansambel, bukan sebaran atau limit lintasan individual.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Konseptual Ansambel dan Satu Realisasi Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Perbedaan Konseptual Ansambel dan Satu Realisasi Tunggal sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan distribusi nilai proses pada waktu tetap dari informasi yang diperoleh dengan mengamati satu lintasan, serta menjelaskan mengapa mean ansambel tidak selalu dapat dipulihkan dari satu realisasi.</p>
  <h4>Poin bahasan</h4><p>Ansambel memandang seluruh kemungkinan realisasi pada waktu tertentu, sedangkan rata-rata waktu menelusuri satu realisasi sepanjang interval. Kesetaraan keduanya memerlukan kondisi ergodik; stasioneritas saja tidak cukup.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X(t,ω), mean ansambel pada waktu t ialah E[X(t)], yakni integrasi terhadap ω; rata-rata waktu ⟨X⟩_T(ω) mengintegrasikan t pada lintasan tetap ω. Keduanya beroperasi pada domain berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan μ(t)=E[X(t)] dengan ⟨X⟩_T(ω)=(1/T)∫₀ᵀX(t,ω)dt. Untuk mean konstan μ, ergodisitas terhadap rata-rata menuntut limit rata-rata lintasan bernilai μ dalam pengertian konvergensi yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil X(t)=Z dengan Z peubah acak bermean nol dan varians positif. Mean ansambelnya nol, tetapi setiap rata-rata waktu sama dengan Z; latihan: jelaskan mengapa satu lintasan tidak mengungkap mean ansambel pada contoh ini. Jika $Z$ bernilai $1$ atau $-1$ dengan peluang sama, mean ansambelnya $0$, tetapi rata-rata waktu setiap lintasan bernilai $1$ atau $-1$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada mean dan lintasan proses kontinu; jangan mengembangkan teori stasioner rantai Markov, simulasi ansambel, atau estimasi statistik empiris lanjut.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini memotivasi definisi kekonvergenan ergodik serta contoh tandingan WSS yang tidak ergodik terhadap rata-rata pada subbab D dan E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan ansambel dengan kumpulan titik waktu pada satu lintasan. Waktu dan ruang sampel adalah indeks berbeda; penggantian satu dengan yang lain tidak sah tanpa asumsi ergodik.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Kekonvergenan Ergodik: Mean-Square vs Almost Sure</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Klasifikasi Kekonvergenan Ergodik: Mean-Square vs Almost Sure dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan ergodisitas terhadap rata-rata dalam mean-square dan hampir pasti, menyatakan limit yang tepat, serta memahami bahwa kedua jenis konvergensi memberi kekuatan jaminan yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Bahas limit ⟨X⟩_T menuju mean ansambel μ saat T→∞. Konvergensi mean-square mengendalikan galat kuadrat rata-rata, sedangkan konvergensi hampir pasti menyatakan keberhasilan limit pada hampir setiap lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk μ=E[X(t)] konstan, mean-square berarti E[|⟨X⟩_T−μ|²]→0; hampir pasti berarti P(lim_{T→∞}⟨X⟩_T=μ)=1. Keduanya merujuk pada T yang membesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji mean-square dengan menghitung E[|⟨X⟩_T−μ|²], yang bila integral dapat dipertukarkan melibatkan kovarians. Uji hampir pasti memerlukan argumen konvergensi lintasan; jangan menyimpulkannya dari varians saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: untuk X(t)=Z konstan sepanjang waktu dengan E[Z]=μ dan Var(Z)&gt;0, hitung E[|⟨X⟩_T−μ|²] dan periksa limit hampir pastinya. Kedua uji gagal jika Z tidak degenerat. Jika $Z$ bernilai $\mu\pm2$ dengan peluang sama, maka $E[|\langle X\rangle_T-\mu|^2]=4$ untuk semua $T$, dan limit lintasan bukan $\mu$ hampir pasti.</p>
  <h4>Batas Cakupan</h4><p>Batasi pembahasan pada definisi dan implikasi elementer untuk rata-rata proses; jangan mengembangkan teorema ergodik umum, syarat spektral lanjutan, atau teknik estimasi statistik.</p>
  <h4>Keterkaitan</h4><p>Klasifikasi ini memperjelas klaim pada subbab C: menyebut proses ergodik terhadap rata-rata harus disertai jenis konvergensi. Contoh pada subbab E gagal bahkan pada pengertian mean-square.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan konvergensi mean-square dengan konvergensi hampir pasti tanpa syarat tambahan. Konvergensi hampir pasti mengimplikasikan konvergensi dalam probabilitas, tetapi arah sebaliknya tidak berlaku umum.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>E. Contoh Proses WSS yang Tidak Ergodik terhadap Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Contoh Proses WSS yang Tidak Ergodik terhadap Rata-Rata agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membangun contoh proses WSS yang tidak ergodik terhadap rata-rata dan membuktikan kegagalannya melalui perbandingan langsung antara mean ansambel dan limit rata-rata waktu.</p>
  <h4>Poin bahasan</h4><p>Gunakan peubah acak Z yang tetap sepanjang waktu, bermean hingga dan varians positif. Proses ini memiliki mean konstan serta kovarians yang hanya bergantung pada selisih waktu, tetapi rata-rata lintasannya tidak merata menuju mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil X(t)=Z untuk semua t∈ℝ, dengan E[Z]=μ dan 0&lt;Var(Z)&lt;∞. Maka E[X(t)]=μ dan R_X(t,s)=E[Z²], sehingga kovariansnya C_X(t,s)=Var(Z), hanya bergantung pada t−s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap T&gt;0, ⟨X⟩_T=(1/T)∫₀ᵀZdt=Z. Karena E[|⟨X⟩_T−μ|²]=Var(Z)&gt;0 untuk semua T, limit mean-square gagal; hampir pasti limitnya Z≠μ dengan probabilitas positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih Z bernilai 0 atau 2 dengan peluang masing-masing 1/2. Prosesnya WSS dengan μ=1, tetapi ⟨X⟩_T=Z selalu. Latihan: hitung kovarians dan peluang limit waktu sama dengan μ.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya menunjukkan kegagalan ergodisitas terhadap rata-rata pada proses WSS; tidak menyatakan semua proses WSS gagal, dan tidak membahas rantai Markov, proses Poisson kompaun, atau inferensi empiris.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menguji pembedaan ansambel dan lintasan serta klasifikasi konvergensi sebelumnya: WSS mengatur momen hingga tertentu, sedangkan ergodisitas menuntut kesesuaian mean waktu dan ansambel.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan proses ini tidak stasioner hanya karena lintasan individual konstan, atau mengira kovarians konstan melanggar WSS. Untuk Var(Z)&gt;0, kegagalannya terletak pada ergodisitas rata-rata.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ergodisitas Rata-Rata (Mean-Ergodic Theorem)</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 16 adalah Ergodisitas Rata-Rata (Mean-Ergodic Theorem) — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Rumus Variansi Rata-Rata Waktu melalui Fungsi Autokovariansi</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Rumus Variansi Rata-Rata Waktu melalui Fungsi Autokovariansi menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan variansi rata-rata waktu dari kovariansi proses stasioner orde dua, sehingga galat kuadrat rata-rata dapat dinilai tanpa mengasumsikan independensi atau distribusi Gaussian.</p>
  <h4>Poin bahasan</h4><p>Untuk proses riil stasioner orde dua, kovariansi hanya bergantung pada selisih waktu dan bersifat genap. Menghitung variansi integral ganda menghasilkan bobot segitiga, bukan sekadar integral kovariansi tanpa bobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil $X(t)$ stasioner orde dua dengan $E[X(t)]=m$, $C_X(\tau)=\operatorname{Cov}(X(t+\tau),X(t))$, dan rata-rata $\bar X_T=T^{-1}\int_0^T X(t)\,dt$, untuk $T&gt;0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan integrabilitas yang menjamin pertukaran integral dan ekspektasi, $\operatorname{Var}(\bar X_T)=T^{-2}\int_0^T\int_0^T C_X(t-s)\,dt\,ds=2T^{-2}\int_0^T(T-\tau)C_X(\tau)\,d\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $C_X(\tau)=\sigma^2e^{-a|\tau|}$, $a&gt;0$, substitusikan ke rumus dan peroleh $\operatorname{Var}(\bar X_T)=2\sigma^2(aT-1+e^{-aT})/(a^2T^2)$; periksa bahwa nilainya menuju nol saat $T\to\infty$. Dengan $\sigma^2=a=T=1$, diperoleh $\operatorname{Var}(\bar X_1)=2/e$; secara umum, hasil tersebut menuju nol saat $T\to\infty$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada rata-rata integral proses stasioner orde dua dengan kovariansi hingga dan integrasi yang terdefinisi. Estimasi kovariansi dari data, model parametrik deret waktu, dan proses Markov tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Rumus ini menjadi dasar kriteria konvergensi rata-rata waktu dalam $L^2$ pada subbab berikutnya. Bentuk berbobot segitiga juga sepadan dengan pembobotan lag pada versi waktu diskret.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan bobot $(T-\tau)$ atau faktor dua tanpa menyatakan simetri kovariansi riil. Variansi rata-rata bukan $T^{-1}\int_0^T C_X(\tau)\,d\tau$; faktor skala yang tepat adalah $T^{-2}$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>B. Syarat Perlu dan Cukup Ergodisitas Rata-Rata dalam $L^2$</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Syarat Perlu dan Cukup Ergodisitas Rata-Rata dalam $L^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat perlu dan cukup bagi rata-rata waktu untuk konvergen dalam mean kuadrat ke mean ensembel, lalu menghubungkannya secara langsung dengan peluruhan variansi rata-rata.</p>
  <h4>Poin bahasan</h4><p>Untuk proses stasioner orde dua, konvergensi $\bar X_T\to m$ dalam $L^2$ ekuivalen dengan variansi $\bar X_T$ menuju nol. Dengan demikian, syaratnya dapat dinyatakan sebagai limit integral kovariansi berbobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $m=E[X(t)]$ dan $\bar X_T=T^{-1}\int_0^T X(t)\,dt$. Ergodisitas rata-rata dalam $L^2$ di sini berarti $E[|\bar X_T-m|^2]\to0$ ketika $T\to\infty$, bukan ergodisitas untuk semua fungsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $E[\bar X_T]=m$, berlaku $E[|\bar X_T-m|^2]=\operatorname{Var}(\bar X_T)$. Jadi syarat perlu dan cukup ialah $\lim_{T\to\infty}2T^{-2}\int_0^T(T-\tau)C_X(\tau)\,d\tau=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kovariansi eksponensial $C_X(\tau)=\sigma^2e^{-a|\tau|}$, $a&gt;0$, rumus variansi memberi limit nol; simpulkan ergodisitas rata-rata $L^2$. Bandingkan dengan kovariansi konstan $C_X(\tau)=c&gt;0$. Untuk $\sigma^2=2$, $a=1$, dan $c=3$, varians eksponensial ialah $4/T-4(1-e^{-T})/T^2\to0$, sedangkan kovariansi konstan menghasilkan varians $3$.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini menyangkut konvergensi kuadrat rata-rata ke mean ensemble pada proses stasioner orde dua. Ia tidak dengan sendirinya menyatakan konvergensi hampir pasti, ergodisitas distribusional, atau konsistensi penaksir statistik.</p>
  <h4>Keterkaitan</h4><p>Subbab A menyediakan rumus variansi yang langsung diujikan di sini. Integrabilitas mutlak pada subbab C memberi syarat cukup, sedangkan sudut pandang spektral pada subbab E memberi karakterisasi melalui massa frekuensi nol.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan konvergensi dalam $L^2$ dengan konvergensi hampir pasti. Syarat limit variansi nol perlu dan cukup untuk definisi ini, sedangkan integrabilitas mutlak kovariansi hanyalah salah satu syarat cukup.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>C. Kriteria Cukup Integrabilitas Mutlak $\int |C_X(\tau)| d\tau &lt; \infty$</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Kriteria Cukup Integrabilitas Mutlak $\int |C_X(\tau)| d\tau &lt; \infty$ pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa integrabilitas mutlak fungsi autokovariansi menjamin variansi rata-rata waktu menuju nol, sekaligus menjelaskan laju batas sederhana yang diperoleh dari syarat tersebut.</p>
  <h4>Poin bahasan</h4><p>Jika $C_X$ terintegralkan mutlak pada $[0,\infty)$, bobot $T-\tau$ dalam rumus variansi dibatasi oleh $T$. Akibatnya variansi rata-rata dibatasi oleh konstanta kali $1/T$ dan memenuhi kriteria ergodisitas rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggap $X(t)$ stasioner orde dua dan $C_X(\tau)$ kovariansi riilnya. Syarat integrabilitas mutlak ialah $\int_{-\infty}^{\infty}|C_X(\tau)|\,d\tau&lt;\infty$, setara dengan keterhinggaan integral pada $[0,\infty)$ karena $C_X$ genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari rumus variansi, $0\le\operatorname{Var}(\bar X_T)\le(2/T)\int_0^\infty|C_X(\tau)|\,d\tau$. Ruas kanan menuju nol; maka $\bar X_T\to m$ dalam $L^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $C_X(\tau)=\sigma^2e^{-a|\tau|}$ dengan $a&gt;0$, integral mutlak pada $\mathbb R$ bernilai $2\sigma^2/a$. Gunakan batas di atas untuk memperoleh $\operatorname{Var}(\bar X_T)\le2\sigma^2/(aT)$. Sebagai contoh, untuk $\sigma^2=2$ dan $a=2$, integral mutlak bernilai $2$ dan batasnya $\operatorname{Var}(\bar X_T)\le2/T\to0$.</p>
  <h4>Batas Cakupan</h4><p>Integrabilitas mutlak adalah kriteria cukup, bukan syarat perlu bagi ergodisitas rata-rata; kovariansi yang tidak terintegralkan mutlak masih dapat memenuhi limit berbobot. Tidak dibahas pengujian syarat dari data empiris.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini menerapkan syarat perlu dan cukup subbab B dengan batas analitis yang mudah diperiksa. Dalam representasi spektral, ia mengontrol kerapatan spektral, tetapi tidak menggantikan pemeriksaan atom di frekuensi nol.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut integrabilitas mutlak sebagai syarat perlu dan cukup. Perhatikan domain integral dan nilai mutlak; keberadaan integral bersyarat saja tidak membenarkan batas yang memakai $\int|C_X|$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>D. Versi Waktu Diskret: Syarat $\lim_{N\to\infty} \frac{1}{N} \sum C_X[k] = 0$</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Versi Waktu Diskret: Syarat $\lim_{N\to\infty} \frac{1}{N} \sum C_X[k] = 0$ dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan padanan waktu diskret dari kriteria ergodisitas rata-rata dalam $L^2$, dengan menurunkan variansi rata-rata sampel dari kovariansi lag dan menafsirkan syarat Cesàro yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk urutan stasioner orde dua, variansi rata-rata $N$ pengamatan merupakan jumlah kovariansi dengan bobot segitiga. Syarat $N^{-1}\sum_{k=0}^{N-1}C_X[k]\to0$ juga ekuivalen dengan ketiadaan komponen bersama yang konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $X_n$ stasioner orde dua, bermakna $E[X_n]=m$ dan $C_X[k]=\operatorname{Cov}(X_{n+k},X_n)$. Definisikan $\bar X_N=N^{-1}\sum_{n=0}^{N-1}X_n$ untuk bilangan bulat $N\ge1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk urutan riil, $\operatorname{Var}(\bar X_N)=N^{-2}\sum_{|k|&lt;N}(N-|k|)C_X[k]$. Ergodisitas rata-rata $L^2$ ekuivalen dengan limit variansi nol; bagi kovariansi riil, ini ekuivalen dengan $N^{-1}\sum_{k=0}^{N-1}C_X[k]\to0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $C_X[k]=\sigma^2r^{|k|}$ dengan $|r|&lt;1$, jumlah kovariansi satu sisi terbatas, sehingga $N^{-1}\sum_{k=0}^{N-1}C_X[k]\to0$. Verifikasi pula bahwa rumus variansi rata-rata menuju nol. Ambil $\sigma^2=1$ dan $r=0,5$; jumlah satu sisi menuju $2$, sementara $\operatorname{Var}(\bar X_N)\le3/N\to0$.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini berlaku bagi urutan stasioner orde dua dengan kovariansi riil. Indeks jumlah dinyatakan dari $0$ sampai $N-1$; pembahasan tidak mencakup estimasi kovariansi sampel atau pemodelan deret waktu empiris.</p>
  <h4>Keterkaitan</h4><p>Rumus jumlah berbobot merupakan analog diskret rumus integral subbab A, sedangkan limitnya menjalankan kriteria subbab B. Representasi spektral menjelaskan mengapa syarat Cesàro mendeteksi massa di frekuensi nol.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan bobot $N-|k|$ pada rumus variansi. Nyatakan rentang indeks secara tegas; mengganti jumlah satu sisi dengan jumlah simetris tanpa penyesuaian dapat mengubah faktor atau bentuk syarat.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>E. Interpretasi Spektral: Ketiadaan Impuls di $\omega = 0$</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Interpretasi Spektral: Ketiadaan Impuls di $\omega = 0$ untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan ergodisitas rata-rata melalui spektrum proses stasioner: rata-rata waktu konvergen dalam $L^2$ tepat ketika spektrum tidak memiliki atom pada frekuensi nol.</p>
  <h4>Poin bahasan</h4><p>Variansi rata-rata dapat ditulis sebagai integral kuadrat respons penyaring rata-rata terhadap ukuran spektral. Saat panjang pengamatan bertambah, komponen pada frekuensi nol bertahan, sedangkan kontribusi tanpa atom di sana lenyap.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuliskan ukuran spektral kovariansi sebagai $F$ dengan konvensi $C_X(\tau)=\int e^{i\omega\tau}\,dF(\omega)$. Atom di nol bermakna $F(\{0\})&gt;0$; konvensi frekuensi dan normalisasi harus dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi tersebut, $\operatorname{Var}(\bar X_T)=\int|T^{-1}\int_0^T e^{i\omega t}\,dt|^2dF(\omega)$. Limitnya adalah $F(\{0\})$; jadi ergodisitas rata-rata $L^2$ ekuivalen dengan $F(\{0\})=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $C_X(\tau)=c+R(\tau)$ dengan $c&gt;0$ dan $R$ berasal dari spektrum tanpa atom di nol, komponen konstan menyumbang atom sebesar $c$ dan variansi rata-rata tidak menuju nol. Identifikasi sumber kegagalannya. Misalnya, jika $c=2$, atom di nol bermassa $2$, sehingga variansi rata-rata menuju $2$, bukan nol; kegagalan berasal dari komponen konstan.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan membahas atom ukuran spektral di frekuensi nol, bukan seluruh struktur spektrum atau rekonstruksi spektral dari data. Densitas spektral kontinu dan massa atom harus dibedakan secara eksplisit.</p>
  <h4>Keterkaitan</h4><p>Kriteria spektral memberi tafsir frekuensi bagi limit variansi subbab B dan syarat diskret subbab D. Integrabilitas mutlak pada subbab C merupakan jalur cukup yang lazim mengarah pada spektrum tanpa atom di nol.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan nilai kerapatan spektral di nol dengan massa atom di nol. Kerapatan dapat bernilai positif tanpa atom; yang menggagalkan ergodisitas rata-rata ialah massa spektral diskret tepat pada frekuensi nol.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ergodisitas Autokorelasi dan Pengenalan Teorema Birkhoff</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 17 adalah Ergodisitas Autokorelasi dan Pengenalan Teorema Birkhoff — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Penduga Rata-Rata Waktu untuk Fungsi Autokorelasi $\hat{R}_X(\tau)$</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Penduga Rata-Rata Waktu untuk Fungsi Autokorelasi $\hat{R}_X(\tau)$ sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana hasil kali dua pengamatan pada jeda tetap dirata-ratakan sepanjang waktu untuk menduga autokorelasi ensemble, serta membedakan penduga tersebut dari autokorelasi sampel pada analisis deret waktu empiris.</p>
  <h4>Poin bahasan</h4><p>Bahas proses real stasioner orde dua, jeda tetap, panjang jendela pengamatan, dan hubungan rata-rata waktu dengan harapan ensemble. Tekankan bahwa kesamaan keduanya memerlukan ergodisitas, bukan stasioneritas saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses stasioner orde dua $X(t)$ dengan $t\in\mathbb R$, $\tau\in\mathbb R$, dan $T&gt;0$, autokorelasi ensemble ialah $R_X(\tau)=\mathbb E[X(t)X(t+\tau)]$; definisi ini tidak bergantung pada $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jendela $[0,T]$, gunakan $\hat R_{X,T}(\tau)=T^{-1}\int_0^T X(t)X(t+\tau)\,dt$. Untuk $\tau$ bertanda, proses harus terdefinisi pada seluruh interval yang diperlukan, termasuk di luar jendela.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X(t)=A\cos(\omega t+\Phi)$, dengan $A,\omega$ tetap dan $\Phi$ seragam pada $[0,2\pi)$, hitung $R_X(\tau)$; lalu bandingkan dengan limit $\hat R_{X,T}(\tau)$ saat $T\to\infty$. Untuk $A=2$ dan $\omega=1$, diperoleh $R_X(\tau)=2\cos\tau$ dan $\hat R_{X,T}(\tau)\to2\cos\tau$ saat $T\to\infty$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengasumsikan waktu kontinu dan parameter jeda tetap; tidak mengembangkan pemilihan jendela, koreksi bias, galat baku, atau teknik estimasi spektral untuk data empiris berhingga.</p>
  <h4>Keterkaitan</h4><p>Penduga ini mengubah autokorelasi menjadi rata-rata waktu bagi proses hasil kali $Y_\tau(t)=X(t)X(t+\tau)$. Ergodisitas proses turunan tersebut menjadi pokok subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan nilai $\hat R_{X,T}(\tau)$ pada $T$ berhingga dengan $R_X(\tau)$ secara pasti. Juga, rumus integral mensyaratkan hasil kali terintegralkan dan domain proses mencakup setiap $t+\tau$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>B. Syarat Ergodisitas Autokorelasi (Sifat Momen Keempat)</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Syarat Ergodisitas Autokorelasi (Sifat Momen Keempat) dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat yang menjamin rata-rata waktu hasil kali $X(t)X(t+\tau)$ mendekati autokorelasi ensemble, dengan menautkan galat kuadrat rata-rata pada kovarians hasil kali yang melibatkan momen hingga orde empat.</p>
  <h4>Poin bahasan</h4><p>Definisikan proses hasil kali pada jeda tetap dan kovariansnya, lalu nyatakan varians rata-rata waktu sebagai integral berbobot segitiga. Syarat bahwa varians itu menuju nol memberi konvergensi dalam kuadrat rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $Y_\tau(t)=X(t)X(t+\tau)$, tulis $C_\tau(u)=\operatorname{Cov}(Y_\tau(0),Y_\tau(u))$. Syarat momen keempat hingga memastikan $Y_\tau(t)$ memiliki momen kedua yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $Y_\tau$ stasioner dan bermomen kedua, maka $\operatorname{Var}(T^{-1}\int_0^T Y_\tau(t)dt)=T^{-2}\int_{-T}^T(T-|u|)C_\tau(u)du$. Nilai yang menuju nol memberi konvergensi kuadrat rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa syarat cukup $C_\tau\in L^1(\mathbb R)$: integral berbobot dibagi $T^2$ menuju nol. Jelaskan mengapa syarat ini cukup, tetapi tidak perlu, dan mengapa momen keempat terlibat. Misalnya, untuk $C_\tau(u)=e^{-|u|}$, integral mutlaknya $2$ memberi variansi paling besar $2/T$; syarat ini cukup, bukan perlu, sebab $C_\tau(u)=\cos u$ juga memberi variansi menuju nol, dan momen keempat muncul melalui produk $Y_\tau$.</p>
  <h4>Batas Cakupan</h4><p>Hasil yang dirumuskan adalah kriteria konvergensi kuadrat rata-rata untuk autokorelasi pada jeda tetap; tidak mengklaim konvergensi hampir pasti atau membahas laju galat dan prosedur inferensi.</p>
  <h4>Keterkaitan</h4><p>Kovarians $C_\tau$ memuat momen hingga orde empat dari $X$. Untuk proses Gaussian, teorema Isserlis menguraikan kovarians ini menjadi hasil kali autokovarians, seperti dibahas pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Momen keempat hingga saja tidak menjamin ergodisitas autokorelasi. Jangan pula menyamakan konvergensi kuadrat rata-rata dengan konvergensi hampir pasti; keduanya merupakan mode konvergensi yang berbeda.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>C. Kondisi Ergodisitas pada Proses Gaussian melalui Isserlis/Wick</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Kondisi Ergodisitas pada Proses Gaussian melalui Isserlis/Wick agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan identitas Isserlis untuk menyederhanakan kovarians hasil kali pada proses Gaussian bermean nol, sehingga syarat ergodisitas autokorelasi dapat dinyatakan langsung melalui peluruhan fungsi autokovarians.</p>
  <h4>Poin bahasan</h4><p>Bahas proses Gaussian stasioner bermean nol, pemfaktoran momen keempat, serta penerapannya pada $Y_\tau(t)$. Peluruhan kovarians hasil kali mengarah pada konvergensi rata-rata waktu dalam kuadrat rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil proses Gaussian stasioner bermean nol dengan $R(u)=\mathbb E[X(t)X(t+u)]$. Untuk $Y_\tau(t)=X(t)X(t+\tau)$, kovariansnya ditentukan oleh pasangan kovarians dua titik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas Isserlis memberi $C_\tau(u)=R(u)^2+R(u+\tau)R(u-\tau)$. Jika $R(u)\to0$ saat $|u|\to\infty$, maka $C_\tau(u)\to0$ dan rata-rata waktunya konvergen kuadrat rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R(u)=\sigma^2e^{-a|u|}$ dengan $a&gt;0$, substitusikan ke rumus $C_\tau(u)$ dan tunjukkan peluruhannya. Bandingkan hasil untuk $\tau=0$ dan $\tau\ne0$. Untuk $\sigma^2=a=1$, diperoleh $C_0(u)=2e^{-2|u|}$, sedangkan $C_1(u)=e^{-2|u|}+e^{-|u+1|-|u-1|}$; keduanya meluruh menuju nol.</p>
  <h4>Batas Cakupan</h4><p>Identitas yang digunakan mensyaratkan proses Gaussian bermean nol dan stasioner; rata-rata tak nol memerlukan pemusatan atau suku tambahan. Kesimpulan menyangkut konvergensi kuadrat rata-rata.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memberi kriteria praktis bagi syarat kovarians pada subbab B: peluruhan $R(u)$ menurunkan peluruhan $C_\tau(u)$. Teorema Birkhoff kelak menyediakan kerangka konvergensi hampir pasti.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis $C_\tau(u)=R(u)^2$ saja: pasangan silang $R(u+\tau)R(u-\tau)$ juga muncul. Peluruhan kovarians produk juga tidak serta-merta menyatakan konvergensi hampir pasti.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>D. Konsep Transformasi Pengawet Ukuran (Measure-Preserving)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Konsep Transformasi Pengawet Ukuran (Measure-Preserving) menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan transformasi pengawet ukuran sebagai pemetaan yang mempertahankan peluang, sehingga orbit pengamatan dapat dipakai untuk merumuskan rata-rata waktu dan teorema ergodik dalam ruang probabilitas.</p>
  <h4>Poin bahasan</h4><p>Jelaskan ruang probabilitas, keterukuran transformasi, invariansi ukuran, himpunan invarian, dan iterasi pemetaan. Bedakan sifat pengawet ukuran dari ergodisitas, yang membatasi struktur himpunan invarian.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $(\Omega,\mathcal F,\mathbb P)$, transformasi terukur $T:\Omega\to\Omega$ mengawetkan ukuran jika $\mathbb P(T^{-1}A)=\mathbb P(A)$ untuk setiap $A\in\mathcal F$; $T^{-1}A$ ialah prabayang, bukan invers.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f\in L^1(\mathbb P)$, orbit menghasilkan rata-rata $A_n f(\omega)=n^{-1}\sum_{k=0}^{n-1}f(T^k\omega)$. Periksa keterukuran $T$, invariansi peluang, lalu integrabilitas $f$ sebelum menerapkan teorema ergodik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran $[0,1)$ dengan ukuran Lebesgue, ambil $T(x)=x+\alpha\pmod 1$. Tunjukkan bahwa translasi ini mengawetkan ukuran; tentukan apakah hasil itu sendiri membuktikan ergodisitas. Untuk $\alpha=\tfrac12$, translasi tetap mengawetkan ukuran, tetapi $[0,\tfrac12)$ invariant dan bermassa $\tfrac12$, sehingga transformasi tersebut tidak ergodik.</p>
  <h4>Batas Cakupan</h4><p>Pemaparan menggunakan transformasi diskret pada ruang probabilitas sebagai landasan teorema Birkhoff; tidak membahas konstruksi umum aliran kontinu atau ergodisitas rantai Markov.</p>
  <h4>Keterkaitan</h4><p>Orbit $T^k\omega$ menjadi analog diskret dari pengamatan sepanjang waktu. Sifat pengawet ukuran menjamin kestabilan distribusi, sedangkan Birkhoff menghubungkan rata-rata orbit dengan harapan bersyarat.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan $T^{-1}A$ sebagai keharusan bahwa $T$ bijektif; notasi itu berarti prabayang. Pengawetan ukuran juga tidak sama dengan ergodisitas atau independensi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
  <details>
  <summary><h3>E. Pernyataan Teorema Ergodik Birkhoff Tingkat Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Pernyataan Teorema Ergodik Birkhoff Tingkat Pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan teorema ergodik Birkhoff pada tingkat pengantar, dengan asumsi integrabilitas dan transformasi pengawet ukuran, serta menjelaskan kapan limit rata-rata orbit sama dengan harapan.</p>
  <h4>Poin bahasan</h4><p>Nyatakan konvergensi hampir pasti rata-rata orbit, identifikasi limit sebagai fungsi invarian dan harapan bersyarat terhadap sigma-aljabar invarian. Tambahkan akibat khusus ketika transformasi ergodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $T$ pengawet ukuran pada $(\Omega,\mathcal F,\mathbb P)$ dan $f\in L^1(\mathbb P)$. Sigma-aljabar invarian memuat himpunan $A$ dengan $T^{-1}A=A$ hingga kesamaan hampir pasti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Birkhoff menyatakan $n^{-1}\sum_{k=0}^{n-1}f(T^k\omega)\to\mathbb E[f\mid\mathcal I](\omega)$ hampir pasti. Jika $T$ ergodik, limit itu sama dengan $\mathbb E[f]$ hampir pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $f=\mathbf 1_A$ untuk $A\in\mathcal F$. Tafsirkan rata-rata orbit sebagai proporsi kunjungan ke $A$, lalu nyatakan limitnya pada kasus ergodik sebagai $\mathbb P(A)$. Jika $\mathbb P(A)=0,3$ pada sistem ergodik, proporsi kunjungan ke $A$ konvergen hampir pasti ke $0,3$.</p>
  <h4>Batas Cakupan</h4><p>Teorema disajikan untuk iterasi transformasi diskret dan fungsi terintegralkan; tidak dibuktikan di sini serta tidak mencakup versi aliran waktu kontinu atau teorema limit bagi fluktuasi.</p>
  <h4>Keterkaitan</h4><p>Untuk transformasi ergodik, Birkhoff menjelaskan kesamaan rata-rata orbit dan rata-rata ensemble. Pada masalah autokorelasi, fungsi yang dirata-ratakan dapat berupa hasil kali pengamatan pada jeda tetap.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan limit $\mathbb E[f]$ hanya dari pengawetan ukuran; diperlukan ergodisitas. Konvergensi teorema adalah hampir pasti, bukan pernyataan otomatis tentang konvergensi seragam atau setiap orbit.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 13 (Ergodicity); Grimmett &amp; Stirzaker (2020), Bab 9 (Ergodic Theorem).</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Estimasi Spektral Dasar dan Keterbatasan Periodogram</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 18 adalah Estimasi Spektral Dasar dan Keterbatasan Periodogram — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Konstruksi Periodogram dari Sampel Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Konstruksi Periodogram dari Sampel Berhingga pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan periodogram sebagai ukuran distribusi daya pada sampel berhingga, serta menjelaskan bahwa nilainya merupakan estimasi spektrum yang bergantung pada panjang dan pemusatan data.</p>
  <h4>Poin bahasan</h4><p>Uraikan transformasi Fourier diskret sampel, hubungan kuadrat modulusnya dengan daya, frekuensi Fourier pada kisi, dan perlunya menetapkan apakah rerata proses diketahui atau ditaksir.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk data $X_0,\ldots,X_{N-1}$, definisikan $D_N(\omega)=\sum_{t=0}^{N-1}X_t e^{-it\omega}$ dan $I_N(\omega)=|D_N(\omega)|^2/(2\pi N)$, dengan $\omega\in[-\pi,\pi]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi $f(\omega)=(2\pi)^{-1}\sum_h\gamma(h)e^{-ih\omega}$, hitung $D_N$ dan $I_N$ pada kisi $\omega_j=2\pi j/N$; pemusatan sampel mengubah komponen frekuensi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk deret putih ber-mean nol dan variansi $\sigma^2$, periksa bahwa $E[I_N(\omega_j)]$ mendekati $\sigma^2/(2\pi)$; bandingkan keluaran saat rerata sampel tidak dikurangi. Untuk $\sigma^2=1$ dan $N=4$, bin bukan nol memiliki ekspektasi $1/(2\pi)$, sedangkan tanpa pemusatan rerata $\mu=2$, bin nol bernilai harapan $(1+16)/(2\pi)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada data berhingga dan definisi spektral dasar; tidak mencakup pemilihan model deret waktu, inferensi parameter, ataupun prosedur estimasi empiris lanjutan.</p>
  <h4>Keterkaitan</h4><p>Periodogram menjadi objek yang bias dan bervariansi besar pada subbab berikutnya; definisi transformasi Fourier dan kovariansi stasioner menjadi prasyarat untuk memahami sifat-sifat tersebut.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan periodogram dengan spektrum sejati atau mengabaikan faktor $2\pi$; periodogram mentah berfluktuasi dan normalisasinya harus konsisten dengan konvensi spektrum yang dipakai.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>B. Bias Periodogram akibat Jendela Persegi Panjang (Spectral Leakage)</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Bias Periodogram akibat Jendela Persegi Panjang (Spectral Leakage) dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa pemotongan pengamatan dengan jendela persegi panjang menyebabkan kebocoran spektral, sehingga daya pada frekuensi lain turut memengaruhi nilai harapan periodogram.</p>
  <h4>Poin bahasan</h4><p>Hubungkan jendela waktu berhingga dengan konvolusi spektrum oleh kernel Fejér; bahas pelebaran puncak, sidelobe, dan dampak komponen kuat yang tidak tepat berada pada kisi Fourier.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk spektrum $f$ dan kernel $F_N(u)=(2\pi N)^{-1}|\sum_{t=0}^{N-1}e^{-itu}|^2$, berlaku $E[I_N(\omega)]=\int_{-\pi}^{\pi} f(\lambda)F_N(\omega-\lambda)\,d\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tafsirkan harapan periodogram sebagai konvolusi periodik dengan kernel Fejér yang sudah bermassa satu pada $[-\pi,\pi]$ karena faktor $(2\pi N)^{-1}$ terintegrasi menjadi $1$; saat $N$ membesar kernel menyempit, tetapi sidelobe tetap dapat mencampurkan daya frekuensi berdekatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tinjau sinyal sinus yang frekuensinya tidak tepat pada kisi $2\pi j/N$; tunjukkan bahwa periodogramnya menyebar ke bin lain, lalu jelaskan perubahan sebaran saat $N$ bertambah. Untuk $N=4$ dan $x_n=\cos(\pi n/4)$, frekuensi sinus bukan kisi dan bin nol bernilai periodogram $1/(8\pi)$, sehingga energi menyebar.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya ialah bias akibat pengamatan persegi panjang dan mekanisme kebocoran; perancangan jendela alternatif serta analisis resolusi lanjut tidak dikembangkan di sini.</p>
  <h4>Keterkaitan</h4><p>Konvolusi oleh Fejér menjelaskan bias yang melekat pada periodogram mentah; penghalusan kovariansi berbobot pada metode Blackman–Tukey menawarkan cara lain mengendalikan bentuk estimasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut kebocoran sebagai kesalahan komputasi atau menganggap penambahan panjang sampel menghapusnya sepenuhnya; sidelobe jendela tetap memindahkan daya antarfrekuensi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>C. Variansi Periodogram yang Tidak Menuju Nol</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Variansi Periodogram yang Tidak Menuju Nol untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa periodogram mentah tidak konsisten sebagai estimasi titik spektrum: walau biasnya dapat mengecil, fluktuasi acaknya umumnya tidak lenyap saat ukuran sampel bertambah.</p>
  <h4>Poin bahasan</h4><p>Bahas perilaku asimtotik periodogram pada frekuensi interior untuk proses Gaussian stasioner dengan spektrum positif; bedakan penurunan bias dari kegagalan variansi menuju nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses Gaussian stasioner dengan $f(\omega)&gt;0$, pada frekuensi Fourier interior, pendekatan asimtotik memberi $I_N(\omega)/f(\omega)\Rightarrow\mathrm{Exp}(1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena variansi peubah eksponensial berskala satu adalah satu, pendekatan tersebut memberi $\operatorname{Var}(I_N(\omega))\approx f(\omega)^2$, bukan nilai yang menyusut ke nol ketika $N\to\infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada deret putih Gaussian dengan $f(\omega)=\sigma^2/(2\pi)$, gunakan pendekatan eksponensial untuk menaksir variansi periodogram dan bandingkan dengan kuadrat nilai spektrumnya. Contoh numerik: untuk white noise dengan σ²=2π, f(ω)=1 sehingga Var(I_N(ω))≈1 tidak menyusut saat N membesar.</p>
  <h4>Batas Cakupan</h4><p>Hasil asimtotik dinyatakan untuk kondisi regularitas dan frekuensi interior yang sesuai; kasus frekuensi batas, spektrum nol, dan teori distribusi yang lebih umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Kegagalan konsistensi ini memotivasi penghalusan periodogram melalui perataan frekuensi atau perataan beberapa periodogram, yang diperkenalkan pada dua subbab sesudahnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa bias kecil menjamin estimasi stabil; periodogram mentah dapat tetap berfluktuasi besar, dan pendekatan eksponensial memerlukan asumsi yang tidak berlaku bagi semua proses.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>D. Metode Penghalusan Jendela Lag (Blackman-Tukey)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Metode Penghalusan Jendela Lag (Blackman-Tukey) sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan metode Blackman–Tukey sebagai estimasi spektrum melalui transformasi Fourier kovariansi sampel yang dipotong dan dibobot, dengan kompromi antara bias dan variansi.</p>
  <h4>Poin bahasan</h4><p>Jelaskan pemotongan pada lag maksimum $M$, fungsi bobot lag, simetri kovariansi, serta pengaruh pilihan rentang dan bobot terhadap kehalusan spektrum dan resolusi frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuliskan $\hat\gamma(h)=N^{-1}\sum_{t=0}^{N-|h|-1}(X_{t+|h|}-\bar X)(X_t-\bar X)$ dan $\hat f_{BT}(\omega)=(2\pi)^{-1}\sum_{|h|\le M}w_h\hat\gamma(h)e^{-ih\omega}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $M&lt;N$ dan bobot simetris $w_{-h}=w_h$, kalikan kovariansi sampel untuk $|h|\le M$, lalu hitung transformasi Fourier; peningkatan $M$ mengubah bias dan kestabilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan bobot segitiga $w_h=1-|h|/(M+1)$ untuk $|h|\le M$; hitung estimasi pada $\omega=0$ dan amati bagaimana perubahan $M$ memengaruhi kehalusan kurva. Dengan $\widehat\gamma(0)=1$, $\widehat\gamma(1)=0,5$ dan $M=1$, bobot segitiganya menghasilkan estimasi pada $\omega=0$ sebesar $3/(4\pi)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada prinsip estimator lag-window dan kompromi dasarnya; sifat positif definit umum, pemilihan bandwidth optimal, serta teori inferensi spektral tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Metode ini menghaluskan melalui kovariansi berbobot, sedangkan Welch merata-ratakan periodogram segmen; keduanya mengurangi fluktuasi dengan mengorbankan sebagian resolusi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap setiap pilihan bobot menghasilkan estimasi nonnegatif; pemotongan lag dan penggunaan kovariansi sampel juga menimbulkan bias yang bergantung pada $M$.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>E. Konsep Dasar Metode Welch untuk Pengurangan Variansi</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Konsep Dasar Metode Welch untuk Pengurangan Variansi dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan gagasan metode Welch: membagi data menjadi segmen bertumpang tindih, menerapkan jendela pada tiap segmen, lalu merata-ratakan periodogram untuk menurunkan fluktuasi.</p>
  <h4>Poin bahasan</h4><p>Uraikan panjang segmen, langkah pergeseran, jendela, normalisasi daya, dan perataan; tekankan bahwa segmen bertumpang tindih berkorelasi sehingga jumlahnya bukan jumlah replikasi independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $K$ segmen berjendela $x_r[n]$, tuliskan estimator konseptual $\hat f_W(\omega)=K^{-1}\sum_{r=1}^{K}I_r(\omega)$, dengan $I_r$ periodogram segmen yang dinormalisasi sesuai energi jendelanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk segmen berpanjang $L$, kalikan setiap segmen dengan jendela $w[n]$, hitung periodogram ternormalisasi, lalu rata-ratakan; overlap menambah segmen tanpa menjamin informasi independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan perataan periodogram dari segmen tidak bertumpang tindih dan segmen dengan overlap pada data yang sama; jelaskan pengaruh panjang segmen terhadap variasi dan resolusi frekuensi. Untuk data $(1,0,1,0)$, panjang segmen $L=2$ dan jendela persegi, perataan pada frekuensi nol bernilai $1/(4\pi)$ baik tanpa maupun dengan overlap satu sampel.</p>
  <h4>Batas Cakupan</h4><p>Welch diperkenalkan secara konseptual sebagai teknik pengurangan variansi; analisis pemilihan parameter optimal dan estimasi ketidakpastian terperinci berada di luar cakupan bab.</p>
  <h4>Keterkaitan</h4><p>Welch menanggapi variansi periodogram mentah yang tidak menghilang dengan merata-ratakan segmen; seperti Blackman–Tukey, pengurangan variansi disertai kompromi resolusi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan variansi berkurang tepat sebesar $1/K$ ketika segmen overlap atau berkorelasi; pastikan pula normalisasi jendela dan skala spektrum konsisten.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Prediksi Linear Optimal dan Persamaan Yule-Walker</h2></summary>
<p><strong>Catatan:</strong> Fokus Bab 19 adalah Prediksi Linear Optimal dan Persamaan Yule-Walker — menekankan ketepatan asumsi, notasi formal, serta keterhubungan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Masalah Prediksi Satu Langkah ke Depan (Minimum MSE)</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Masalah Prediksi Satu Langkah ke Depan (Minimum MSE) agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prediksi linear satu langkah ke depan sebagai kombinasi linear pengamatan terdahulu yang meminimumkan galat kuadrat rata-rata, serta menetapkan asumsi dan sasaran optimasi secara tepat.</p>
  <h4>Poin bahasan</h4><p>Uraikan informasi masa lalu, bentuk prediktor linear, galat prediksi, dan kriteria MSE. Bedakan prediksi dari nilai harapan bersyarat umum serta jelaskan peran rerata proses dalam pemusatan data.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan {Xₜ} proses stasioner dengan rerata μ dan autokovariansi γ(h). Prediktor Ŷₜ₊₁ = μ + Σⱼ₌₁ᵖ aⱼ(Xₜ₊₁₋ⱼ − μ) memakai p pengamatan lampau; MSE adalah E[(Xₜ₊₁ − Ŷₜ₊₁)²].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kelas prediktor linear, tulis galat sebagai Xₜ₊₁ − Ŷₜ₊₁, lalu minimalkan ekspektasi kuadratnya terhadap koefisien. Gunakan momen orde dua agar optimasi menjadi kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan model AR(1) terpusat dengan koefisien φ untuk membandingkan prediktor nol dan φXₜ. Latihan: hitung MSE masing-masing dan tentukan syarat prediktor berbasis Xₜ lebih baik. Jika $\phi=0,5$ dan variansi inovasi $1$, variansi stasioner $X_t$ adalah $4/3$; MSE prediktor nol $4/3$, sedangkan MSE $\phi X_t$ adalah $1$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prediksi linear berdasarkan sejumlah pengamatan lampau dan MSE tak bersyarat. Jangan menyamakan hasilnya dengan prediksi optimal di antara semua fungsi atau membahas pemilihan orde secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Masalah ini menjadi dasar prinsip ortogonalitas dan persamaan normal Yule-Walker. Solusi koefisiennya bergantung pada autokovariansi, sedangkan galat minimumnya terkait matriks kovariansi Toeplitz.</p>
  <h4>Kesalahan umum</h4><p>Hindari mencampur autokorelasi dengan autokovariansi tanpa memperhitungkan skala, melupakan pemusatan ketika μ ≠ 0, atau menganggap prediktor linear selalu sama dengan harapan bersyarat.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>B. Prinsip Ortogonalitas dalam Ruang Hilbert $L^2$</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Prinsip Ortogonalitas dalam Ruang Hilbert $L^2$ menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan ruang Hilbert L² sebagai kerangka geometri bagi prediksi linear, sehingga prediktor terbaik dipahami sebagai proyeksi ortogonal dan galatnya tegak lurus terhadap informasi linear masa lalu.</p>
  <h4>Poin bahasan</h4><p>Bahas hasil kali dalam E[UV], norma kuadrat E[U²], subruang yang dibangkitkan pengamatan lampau, proyeksi, dan keunikan prediktor. Nyatakan syarat momen kuadrat hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk peubah acak U dan V dengan momen kuadrat hingga, hasil kali dalamnya ⟨U,V⟩ = E[UV]. Ruang tertutup yang dibangkitkan Xₜ, Xₜ₋₁, … menjadi ruang prediksi linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prediktor proyeksi Ŷ memenuhi E[(Xₜ₊₁ − Ŷ)Z] = 0 untuk setiap Z dalam subruang masa lalu. Uji syarat pada pembangkitnya; ortogonalitas memberi minimum norma galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil subruang yang dibangkitkan Xₜ dan prediktor aXₜ. Terapkan E[(Xₜ₊₁ − aXₜ)Xₜ] = 0 untuk memperoleh koefisien jika E[Xₜ²] &gt; 0, lalu tafsirkan sisanya. Jika $E[X_t^2]=1$ dan $E[X_{t+1}X_t]=0,6$, persamaan ortogonalitas menghasilkan $a=0,6$, sehingga prediktornya adalah $0,6X_t$.</p>
  <h4>Batas Cakupan</h4><p>Gunakan ruang L² dan proyeksi pada subruang linear tertutup sebagai landasan. Pembuktian teorema proyeksi secara abstrak, ruang berdimensi tak hingga, dan prediksi nonlinear berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Ortogonalitas mengubah optimasi MSE menjadi persamaan linear bagi koefisien prediktor. Penerapannya pada pengamatan proses stasioner menghasilkan persamaan normal Yule-Walker.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan galat bebas dari masa lalu hanya karena ortogonal terhadapnya; hal itu memerlukan asumsi tambahan. Pastikan pula semua peubah yang digunakan berada di L².</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>C. Penurunan Persamaan Normal Yule-Walker</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Penurunan Persamaan Normal Yule-Walker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan normal Yule-Walker dari syarat ortogonalitas galat terhadap setiap pengamatan lampau, serta menghubungkan koefisien prediksi dengan autokovariansi proses stasioner.</p>
  <h4>Poin bahasan</h4><p>Tulis galat untuk prediktor berorde p, kalikan dengan tiap pengamatan lampau terpusat, lalu ambil ekspektasi. Gunakan ketergantungan autokovariansi hanya pada selisih waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan Yₜ = Xₜ − μ dan γ(h) = E[Yₜ₊ₕYₜ], prediktor satu langkah berorde p ialah Σⱼ₌₁ᵖ aⱼYₜ₊₁₋ⱼ. Koefisien aⱼ memenuhi sistem normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ortogonalitas memberi γ(k) = Σⱼ₌₁ᵖ aⱼγ(k−j), untuk k = 1,…,p. Susun Γₚa = gₚ, dengan Γₚ berentri γ(i−j) dan gₚ = (γ(1),…,γ(p))ᵀ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 2, tulis dua persamaan: γ(1) = a₁γ(0) + a₂γ(1) dan γ(2) = a₁γ(1) + a₂γ(0). Latihan: susun matriksnya dan periksa simetrinya. Untuk $\gamma(0)=2$, $\gamma(1)=1$, dan $\gamma(2)=0,5$, matriksnya $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ dan penyelesaiannya $(a_1,a_2)=(0,5,0)$.</p>
  <h4>Batas Cakupan</h4><p>Turunkan sistem untuk prediksi linear satu langkah dengan data terpusat dan stasioner lemah. Jangan menyamakan sistem prediksi ini dengan seluruh persamaan parameter AR tanpa memeriksa asumsi model.</p>
  <h4>Keterkaitan</h4><p>Sistem normal merupakan bentuk koordinat dari proyeksi ortogonal di L². Struktur Toeplitz matriks Γₚ mencerminkan stasioneritas dan menentukan keberadaan solusi koefisien.</p>
  <h4>Kesalahan umum</h4><p>Perhatikan indeks lag: γ(k−j) mengikuti selisih waktu antara target dan pengamatan. Kesalahan tanda, urutan koefisien, atau tidak memusatkan data dapat mengubah sistem.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>D. Solusi Eksplisit untuk Proses AR(1) dan AR(2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Solusi Eksplisit untuk Proses AR(1) dan AR(2) pada ruang peluang yang terdefinisi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara memperoleh koefisien prediksi eksplisit untuk proses AR(1) dan AR(2), dengan membedakan koefisien prediksi berhingga dari parameter model autoregresif.</p>
  <h4>Poin bahasan</h4><p>Gunakan autokorelasi teoretis AR(1) dan persamaan rekursif AR(2), kemudian substitusikan ke sistem Yule-Walker. Nyatakan syarat kestasioneran sebelum memakai kovariansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Model AR(1) terpusat memenuhi Yₜ = φYₜ₋₁ + εₜ; AR(2) memenuhi Yₜ = φ₁Yₜ₋₁ + φ₂Yₜ₋₂ + εₜ. Inovasi bermean nol dan tak berkorelasi dengan masa lalu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada AR(1), γ(1)/γ(0) = φ, jadi prediktor satu langkah ialah φYₜ. Pada AR(2), gunakan Γ₂a = (γ(1),γ(2))ᵀ dan selesaikan untuk a₁,a₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk AR(1) dengan |φ| &lt; 1, verifikasi prediktor φYₜ dan MSE inovasi. Untuk AR(2), pilih parameter stasioner, hitung γ(1), γ(2), lalu selesaikan koefisien prediksinya. Kasus numerik AR(2): dengan φ₁=0,5, φ₂=0,25, dan σ_ε²=1, koefisien prediksi optimal satu langkah adalah (0,5; 0,25) dengan MSE minimum = 1.</p>
  <h4>Batas Cakupan</h4><p>Bahas prediksi linear satu langkah pada model AR berorde satu dan dua yang stasioner. Hindari pembahasan lengkap wilayah kestasioneran, estimasi parameter, atau prediksi banyak langkah.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan persamaan Yule-Walker dan memperlihatkan peran matriks Toeplitz. Pada model AR yang benar, inovasi menjadi galat prediksi satu langkah berdasarkan masa lalu.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap koefisien AR(2) selalu sama dengan koefisien prediksi dari dua lag; kesetaraan perlu kondisi model tepat. Jangan pula mengabaikan syarat kestasioneran.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
  <details>
  <summary><h3>E. Galat Prediksi Minimum dan Hubungannya dengan Matriks Toeplitz</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Galat Prediksi Minimum dan Hubungannya dengan Matriks Toeplitz dengan syarat integrabilitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan MSE prediksi minimum dengan kovariansi proses dan matriks Toeplitz, serta menjelaskan bagaimana solusi sistem normal menentukan besar galat yang tersisa setelah proyeksi.</p>
  <h4>Poin bahasan</h4><p>Nyatakan MSE sebagai variansi target dikurangi kontribusi proyeksi. Hubungkan kontribusi itu dengan vektor autokovariansi, invers matriks kovariansi, dan sifat definit positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan Γₚ = [γ(i−j)]ᵢ,ⱼ₌₁ᵖ, gₚ = (γ(1),…,γ(p))ᵀ, dan γ(0) sebagai variansi proses terpusat. Matriks Γₚ adalah Toeplitz simetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Γₚ invertibel, a = Γₚ⁻¹gₚ dan MSE minimum = γ(0) − gₚᵀΓₚ⁻¹gₚ. Bentuk ekuivalen γ(0) − aᵀgₚ memperlihatkan pengurangan galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk prediktor satu lag, MSE minimum = γ(0) − γ(1)²/γ(0), jika γ(0) &gt; 0. Latihan: bandingkan nilai ini dengan γ(0) dan tafsirkan peran korelasi lag satu. Jika $\gamma(0)=2$ dan $\gamma(1)=1$, MSE minimum adalah $2-1^2/2=1,5$, lebih kecil daripada ragam awal sebesar $0,5$.</p>
  <h4>Batas Cakupan</h4><p>Batasi pembahasan pada orde berhingga dan matriks kovariansi invertibel; bila matriks singular, solusi proyeksi masih dapat ada tetapi rumus invers biasa tidak berlaku. Jangan bahas rekursi orde lanjut.</p>
  <h4>Keterkaitan</h4><p>Hasil ini menutup rangkaian dari optimasi MSE, ortogonalitas, hingga persamaan Yule-Walker. Struktur Toeplitz memungkinkan analisis sistematis saat orde prediksi bertambah.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan suku silang saat mengembangkan MSE atau memakai invers ketika Γₚ singular. MSE harus taknegatif; nilai negatif menandakan kesalahan aljabar atau kovariansi.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 12–13; Kay (1988) (periodogram, Blackman–Tukey, Welch, Yule–Walker); Brockwell &amp; Davis (2016), Bab 4–5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Aplikasi Lintas Bidang dan Batas Model Stasioner</h2></summary>
<p><strong>Catatan:</strong> Bab 20 menutup rangkaian teori proses stasioner dengan aplikasi lintas bidang (komunikasi, mekanik, kontrol) dan menegaskan batas transisi menuju analisis deret waktu empiris pada Cabang 11 Statistika.</p>
  <details>
  <summary><h3>A. Model Derau Termal dan Analisis SNR pada Komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Kajian formal meliputi Model Derau Termal dan Analisis SNR pada Komunikasi untuk analisis proses waktu-diskrit maupun kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana model derau termal stasioner memberi dasar untuk menghitung daya derau dan rasio sinyal terhadap derau pada kanal komunikasi, dengan asumsi suhu dan lebar pita tetap serta tanpa membahas rancangan penerima secara mendalam.</p>
  <h4>Poin bahasan</h4><p>Bahas derau termal sebagai pendekatan proses acak bermean nol dengan autokorelasi yang hanya bergantung pada selang waktu, kerapatan spektrum daya, lebar pita penerima, dan pengaruhnya pada keterandalan komunikasi; tekankan batas model pada kondisi fisik yang berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Nyatakan derau sebagai X(t), dengan E[X(t)]=0 dan R_X(τ)=E[X(t)X(t+τ)]; untuk derau putih ideal, S_X(f) konstan. Pada suhu T, konstanta Boltzmann k, dan pita B Hz, daya derau termal tersedia ialah N=kTB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk daya sinyal rata-rata P_s dan derau termal N=kTB, hitung SNR=P_s/(kTB); dalam desibel, SNR_dB=10 log₁₀(SNR). Samakan satuan daya dan pastikan B adalah lebar pita ekuivalen derau yang dipakai model.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T=290 K dan B=10⁶ Hz, gunakan k≈1,38×10⁻²³ J/K untuk memperoleh N≈4,00×10⁻¹⁵ W; jika P_s=4,00×10⁻¹² W, maka SNR = P_s / N = 1000 (setara 30 dB) dengan asumsi pita frekuensi serta suhu konstan.</p>
  <h4>Batas Cakupan</h4><p>Model kTB mengandaikan kesetimbangan termal dan pita yang terdefinisi; ia bukan deskripsi lengkap derau berwarna, interferensi, atau kanal berubah waktu. Pembahasan tidak mencakup desain kode, estimasi kanal, maupun pemrosesan sinyal komunikasi lanjut.</p>
  <h4>Keterkaitan</h4><p>Autokorelasi dan spektrum daya menghubungkan deskripsi waktu dengan frekuensi, sedangkan SNR merangkum perbandingan daya. Contoh ini menerapkan konsep stasioner pada komunikasi tanpa mengubahnya menjadi kajian statistik data terukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kerapatan spektrum dengan daya total: daya derau diperoleh dengan mengintegralkan spektrum pada pita. Jangan pula memakai N=kTB sebagai daya derau tegangan tanpa memperhitungkan impedansi dan definisi spektrum.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (derau termal dan SNR).</em></p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi Getaran Acak Struktur Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Telaah teknis berfokus pada Karakterisasi Getaran Acak Struktur Mekanik sesuai kerangka stasioneritas lemah tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan autokovarians dan spektrum untuk merangkum getaran acak pada struktur mekanik, lalu menafsirkan bagaimana resonansi sistem memengaruhi respons. Tujuannya ialah pemodelan probabilistik dasar, bukan sertifikasi keselamatan atau diagnosis kerusakan.</p>
  <h4>Poin bahasan</h4><p>Uraikan eksitasi acak, respons perpindahan atau percepatan, skala waktu korelasi, serta puncak spektrum di sekitar frekuensi alami. Kaitkan respons dengan sifat dinamis struktur linear dan jelaskan bahwa asumsi stasioner memerlukan kondisi operasi relatif tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan X(t) eksitasi stasioner bermean nol dengan spektrum S_X(f), dan Y(t) respons keluaran sistem linear tak berubah waktu dengan fungsi alih H(f). Untuk proses nyata, spektrum keluaran memenuhi S_Y(f)=|H(f)|²S_X(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan H(f) dari model struktur, lalu hitung S_Y(f)=|H(f)|²S_X(f). Varians respons diperoleh sebagai ∫S_Y(f)df untuk spektrum dua sisi; gunakan konvensi frekuensi dan satuan yang konsisten serta pastikan integralnya hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil struktur bermassa-pegas-redaman dengan frekuensi alami f₀ dan redaman positif; eksitasi dengan spektrum hampir datar menghasilkan respons yang menonjol dekat f₀. Latihan: jelaskan perubahan puncak saat redaman meningkat. Dengan $H(\omega)=(1-\omega^2+i\omega)^{-1}$ dan $S_X(\omega)=1$, integral spektrum dua sisi menghasilkan varians respons $\int_{-\infty}^{\infty}S_Y(\omega)d\omega=\pi$.</p>
  <h4>Batas Cakupan</h4><p>Hubungan spektrum ini mengandaikan respons linear, parameter tetap, dan masukan stasioner. Benturan, plastisitas, kerusakan yang berkembang, serta identifikasi parameter dari rekaman lapangan melampaui model pengantar dan tidak disimpulkan dari puncak spektrum saja.</p>
  <h4>Keterkaitan</h4><p>Sifat kovarians stasioner memungkinkan spektrum daya menjadi ringkasan frekuensi, sementara fungsi alih meneruskan masukan ke keluaran. Penerapan ini memperlihatkan kegunaan teori tanpa masuk ke inferensi deret waktu empiris.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan frekuensi puncak respons dengan frekuensi alami secara pasti; bentuk spektrum masukan dan redaman turut berpengaruh. Pastikan pula konvensi spektrum satu sisi atau dua sisi cocok dengan rumus varians.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (getaran acak dan respons sistem linear).</em></p>
  </details>
  <details>
  <summary><h3>C. Fluktuasi Stasioner dalam Sistem Kontrol Stokastik</h3></summary>
  <p><strong>Catatan:</strong> Uraian mendalam mencakup Fluktuasi Stasioner dalam Sistem Kontrol Stokastik dengan verifikasi numerik yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan fluktuasi stasioner pada sistem kontrol stokastik melalui hubungan antara gangguan masukan dan respons keluaran. Fokusnya pada momen orde dua dan kestabilan model linear, bukan pada sintesis pengendali atau analisis rantai Markov.</p>
  <h4>Poin bahasan</h4><p>Bahas gangguan bermean nol, respons setelah pengaruh kondisi awal mereda, dan peran kestabilan sistem dalam menghasilkan statistik keluaran yang tetap. Bedakan kestabilan dinamis dari stasioneritas statistik serta nyatakan asumsi masukan yang digunakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem linear tak berubah waktu dengan masukan W(t) stasioner dan keluaran Y(t), tulis S_Y(f)=|H(f)|²S_W(f). Stasioner tingkat dua berarti mean konstan dan kovarians hanya bergantung pada jeda τ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kestabilan BIBO atau peluruhan respons impuls h(t), lalu bentuk Y(t)=∫h(u)W(t−u)du. Jika integral relevan konvergen dan masukan stasioner tingkat dua, hitung spektrum keluaran melalui S_Y=|H|²S_W.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem orde satu dengan h(t)=a e^(−at) untuk t≥0 dan a&gt;0, masukan derau putih ideal menghasilkan keluaran dengan varians terbatas bila intensitas derau berhingga. Latihan: jelaskan mengapa syarat a&gt;0 penting. Untuk $a=2$ dan intensitas derau putih $q=3$, varians keluaran adalah $q\int_0^\infty h(u)^2du=qa/2=3$.</p>
  <h4>Batas Cakupan</h4><p>Model mengandaikan dinamika linear tak berubah waktu dan gangguan dengan momen orde dua yang terdefinisi. Kendali adaptif, saturasi aktuator, transisi operasi, serta rantai Markov tidak dibahas; kestabilan saja tidak membuktikan semua asumsi stasioner.</p>
  <h4>Keterkaitan</h4><p>Teori autokorelasi memberi ukuran fluktuasi keluaran, sedangkan fungsi alih menjelaskan penyaringan gangguan. Kerangka ini menjadi contoh lintas bidang bagi proses stasioner tanpa mengulas optimasi pengendali atau estimasi parameter.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan keluaran stasioner hanya karena persamaan sistem linear; masukan, kestabilan, dan pengaruh kondisi awal juga penting. Derau putih ideal pun perlu dipahami sebagai model dengan daya per pita terbatas.</p>
  <p><em>Sumber: Papoulis &amp; Pillai (2002), Bab 10 (fluktuasi stasioner pada kontrol stokastik).</em></p>
  </details>
  <details>
  <summary><h3>D. Deteksi Non-Stasioneritas Kualitatif: Tren dan Heteroskedastisitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan diarahkan ke Deteksi Non-Stasioneritas Kualitatif: Tren dan Heteroskedastisitas agar hubungan antarparameter tetap konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali secara kualitatif tanda bahwa asumsi stasioner mungkin tidak sesuai, terutama perubahan tren dan ragam. Pembahasan melatih pembacaan model dan grafik, bukan pengujian hipotesis formal atau prosedur inferensi statistik.</p>
  <h4>Poin bahasan</h4><p>Bandingkan proses bermean tetap dan ragam tetap dengan pola bertren atau berkelompok volatilitas. Tekankan bahwa perubahan tingkat, sebaran, atau skala waktu korelasi dapat menandakan non-stasioneritas, tetapi pola visual saja tidak menetapkan penyebabnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses stasioner tingkat dua memiliki E[X(t)]=μ konstan dan Cov(X(t),X(t+τ))=C(τ). Tren berarti mean bergantung waktu; heteroskedastisitas berarti Var(X(t)) berubah terhadap t, sehingga syarat tersebut gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati grafik X(t) dan bandingkan rata-rata serta ragam pada jendela waktu berbeda sebagai pemeriksaan deskriptif. Nyatakan bahwa pembagian jendela bergantung konteks dan tidak menghasilkan uji formal atau bukti pasti tentang distribusi proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Deret dengan mean μ(t)=βt, β≠0, tidak stasioner tingkat dua; proses X_t=σ_t ε_t dengan ragam ε_t tetap dan σ_t berubah juga memiliki ragam berubah. Latihan: tentukan syarat yang gagal pada masing-masing contoh. Untuk $\beta=2$, mean berubah dari $0$ pada $t=0$ menjadi $2$ pada $t=1$; jika $\sigma_0=1$ dan $\sigma_1=2$, ragam berubah dari $1$ menjadi $4$.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini hanya bersifat kualitatif: tren tampak dapat dipengaruhi rentang pengamatan, dan variasi ragam dapat muncul karena pencilan. Detrending, uji akar unit, model volatilitas, serta inferensi empiris berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Kriteria mean dan kovarians stasioner menjadi tolok ukur untuk menilai kecocokan model pada komunikasi, mekanika, dan kontrol. Bagian ini mengantar pembaca memahami batas asumsi sebelum mempelajari analisis data deret waktu.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap grafik yang tampak mendatar membuktikan stasioneritas, atau setiap perubahan lokal sebagai tren. Stasioneritas melibatkan sifat probabilistik; pengamatan terbatas hanya memberi petunjuk, bukan kepastian.</p>
  <p><em>Sumber: Brockwell &amp; Davis (2016), Bab 1 &amp; 6 (tren, musiman, dan non-stasioneritas).</em></p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan menuju Analisis Deret Waktu Empiris</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsep dan notasi untuk Batas Cakupan menuju Analisis Deret Waktu Empiris menggunakan notasi proses stokastik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas antara teori proses stasioner dan analisis deret waktu empiris, agar pembaca memahami asumsi yang mendasari model tanpa mengira konsep autokorelasi sebagai prosedur lengkap untuk menganalisis data nyata.</p>
  <h4>Poin bahasan</h4><p>Bedakan objek teoretis X(t) dari rekaman berhingga x₁,…,xₙ; jelaskan bahwa estimasi sampel, pemilihan model, ketidakpastian, dan diagnostik memerlukan perangkat tersendiri. Hubungkan materi lanjut itu dengan prasyarat stasioneritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses stokastik menetapkan hukum bersama peubah acak X(t), sedangkan deret teramati x₁,…,xₙ ialah satu realisasi berhingga. Autokorelasi teoretis ρ(τ) tidak identik dengan taksiran sampel dari rekaman tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tingkat teori, gunakan R(τ)=E[X(t)X(t+τ)] untuk proses bermean nol; pada data, penggantian harapan oleh rata-rata sampel adalah langkah estimasi yang memerlukan asumsi tambahan. Jangan menafsirkan taksiran sebagai nilai pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Berikan satu realisasi berhingga dari proses stasioner dan tanyakan mengapa grafiknya tetap dapat menunjukkan tren semu. Latihan: bedakan autokorelasi populasi yang didefinisikan melalui ekspektasi dari korelasi sampel yang dihitung pada data. Misalnya, realisasi $0,1,2,1$ dapat tampak menanjak, meskipun proses derau putih bermean nol memiliki autokorelasi populasi lag satu sebesar $0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibahas estimasi parameter deret waktu, pemilihan orde model, uji formal stasioneritas, prediksi empiris, atau inferensi ketidakpastian. Topik tersebut memerlukan asumsi dan metode statistika yang melampaui teori probabilitas pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Bab-bab sebelumnya mendefinisikan stasioneritas, autokorelasi, spektrum, dan ergodik sebagai sifat proses. Analisis empiris memakai gagasan tersebut, tetapi memerlukan jembatan metodologis untuk menghubungkan satu rekaman dengan hukum probabilitas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan rata-rata waktu dari satu rekaman dengan harapan probabilistik tanpa syarat ergodik yang sesuai. Jangan pula menganggap data terbatas dapat memastikan stasioneritas atau menentukan model populasi secara unik.</p>
  <p><em>Sumber: Brockwell &amp; Davis (2016), Bab 1 (batas teori menuju deret waktu empiris).</em></p>
  </details>
</details>
