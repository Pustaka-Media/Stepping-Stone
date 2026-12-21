<h1>Fungsi Pembangkit Momennya: MGF dan Aplikasinya</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas fungsi pembangkit momen (MGF) univariat secara menyeluruh: definisi dan interval konvergensi, teknik perhitungan deret dan integral, ekstraksi momen melalui turunan dan deret Maclaurin, fungsi pembangkit pembantu (CGF dan kaitan PGF), katalog MGF sebaran diskrit dan kontinu klasik, sifat transformasi linier dan pembakuan, MGF penjumlahan dan selisih peubah bebas, teorema keunikan dan kekontinuan, identifikasi sebaran, kesalahan umum, aplikasi jumlah acak (klaim majemuk), batas ekor Chernoff, serta pembuktian limit (Binomial ke Poisson, WLLN, dan CLT) berikut studi kasus biaya kerusakan harian. Transformasi peubah kontinu dasar berada di Buku 15; ketidaksetaraan umum tanpa MGF (Markov, Chebyshev, Jensen) dan versi lanjut teorema batas berada di Rumpun 04 (Buku 17–20); sedangkan analisis kompleks untuk inversi fungsi karakteristik berada di luar cakupan buku ini.</p>

<p><strong>Prasyarat Pembaca:</strong> Pemahaman PMF, PDF, CDF, ekspektasi, varians, serta sebaran diskrit dan kontinu klasik (Buku 07–13), ditambah kalkulus diferensial, integral parsial, dan deret Taylor/Maclaurin dasar.</p>

<h2>Daftar Bab Buku 16</h2>
<ol>
  <li>Bab 1: Gagasan fungsi pembangkit momen (5 subbab)</li>
  <li>Bab 2: Menghitung fungsi pembangkit (5 subbab)</li>
  <li>Bab 3: Memperoleh momen dari fungsi pembangkit (5 subbab)</li>
  <li>Bab 4: Fungsi pembangkit sebaran diskrit klasik (5 subbab)</li>
  <li>Bab 5: Fungsi pembangkit sebaran kontinu (5 subbab)</li>
  <li>Bab 6: Sifat linier fungsi pembangkit (5 subbab)</li>
  <li>Bab 7: Fungsi pembangkit jumlah peubah bebas (5 subbab)</li>
  <li>Bab 8: Keunikan fungsi pembangkit (5 subbab)</li>
  <li>Bab 9: Kesinambungan fungsi pembangkit (5 subbab)</li>
  <li>Bab 10: Fungsi pembangkit dan pengenalan sebaran (5 subbab)</li>
  <li>Bab 11: Tabel fungsi pembangkit (5 subbab)</li>
  <li>Bab 12: Kesalahan umum fungsi pembangkit (5 subbab)</li>
  <li>Bab 13: Latihan fungsi pembangkit diskrit (5 subbab)</li>
  <li>Bab 14: Latihan fungsi pembangkit kontinu (5 subbab)</li>
  <li>Bab 15: Soal cerita jumlah klaim (5 subbab)</li>
  <li>Bab 16: Menaksir sebaran jumlah (5 subbab)</li>
  <li>Bab 17: Fungsi pembangkit dan teorema batas (5 subbab)</li>
  <li>Bab 18: Kajian kasus jumlah kerusakan harian (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan fungsi pembangkit momen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi pembangkit momen (MGF) M_X(t) = E[e^{tX}] sebagai transformasi Laplace-dua-sisi dari sebaran peluang yang merangkum seluruh momen dalam satu fungsi analitik.</p>
  <details>
  <summary><h3>A. Motivasi merangkum seluruh momen dalam satu fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa perhitungan momen ke-n satu per satu melalui integral atau deret dapat disederhanakan dengan MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan gagasan pengkodean urutan momen E[X], E[X^2], E[X^3], ... ke dalam koefisien deret pangkat M_X(t).</p>
  <h4>Poin bahasan</h4><p>Beban integrasi berulang untuk momen tinggi; analogi fungsi pembangkit pada kombinatorika; representasi ekspektasi e^{tX}; keunggulan aljabar untuk jumlah peubah bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pembangkit momen (MGF) peubah acak X didefinisikan sebagai M_X(t) = E[e^{tX}] untuk semua t real tempat ekspektasi tersebut berhingga [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konseptual: (1) bangun ekspresi e^{tX} = jumlah_{n=0}^{inf} (t^n X^n)/n!; (2) ambil ekspektasi suku demi suku bila konvergen di sekitar t = 0; (3) identifikasi koefisien t^n/n! sebagai E[X^n] [S2, Sec. 6.4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika X mengambil nilai 0 dan 1 masing-masing dengan peluang 1/2, maka M_X(t) = 0,5 + 0,5 e^t. Ekspansinya 1 + 0,5 t + 0,5 (t^2/2!) + 0,5 (t^3/3!) + ... langsung memperlihatkan E[X^n] = 0,5 untuk semua n ≥ 1. Latihan: tuliskan M_X(t) jika P(X=2) = 1 (hasil: e^{2t}).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada intuisi dan definisi dasar; sifat transformasi Fourier (fungsi karakteristik) tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani konsep ekspektasi dan momen (Buku 12–13) ke teknik penurunan dan sifat aljabar MGF di Bab 2–7.</p>
  <h4>Kesalahan umum</h4><p>Mengira MGF adalah peluang P(X = t) atau kepadatan f_X(t), padahal t adalah parameter bantu tak berdimensi.</p>
  </details>
  <details>
  <summary><h3>B. Definisi MGF pada kasus diskrit dan kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan bentuk penjumlahan untuk peubah diskrit dan integral untuk peubah kontinu beserta domain t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan rumus integral atau sigma M_X(t) secara tepat untuk sebarang PMF atau PDF.</p>
  <h4>Poin bahasan</h4><p>Bentuk sigma untuk diskrit; bentuk integral untuk kontinu; nilai universal M_X(0) = 1; peran dukungan X dalam menentukan batas penjumlahan atau integrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk diskrit, M_X(t) = jumlah_x e^{tx} p_X(x); untuk kontinu, M_X(t) = integral_{-inf}^{inf} e^{tx} f_X(x) dx, asalkan nilai tersebut berhingga [S3, Sec. 4.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan awal: substitusikan t = 0; wajib diperoleh M_X(0) = E[e^0] = E[1] = 1. Jika hasil ≠ 1, pasti ada galat normalisasi atau batas integrasi [S5, Sec. 2.3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Bernoulli(p), M_X(t) = (1-p) e^0 + p e^t = 1 - p + p e^t. Untuk X ~ Eksponensial(lambda), M_X(t) = integral_0^{inf} lambda e^{-(lambda - t)x} dx = lambda / (lambda - t) untuk t &lt; lambda. Latihan: cek nilai M_X(0) pada keduanya (hasil: 1).</p>
  <h4>Batas Cakupan</h4><p>Kasus campuran (atomik plus kontinu) hanya disinggung sebagai catatan penjumlahan dua komponen.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama untuk seluruh perhitungan pada Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan syarat konvergensi domain t (misalnya t &lt; lambda pada Eksponensial).</p>
  </details>
  <details>
  <summary><h3>C. Interval konvergensi di sekitar titik asal t = 0</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat eksistensi MGF yaitu harus berhingga pada suatu selang terbuka (-h, h) yang memuat 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan MGF yang eksis (berhingga pada (-h, h)) dari MGF yang tidak eksis meskipun nilai di t = 0 sama dengan 1.</p>
  <h4>Poin bahasan</h4><p>Selang konvergensi (-h, h) dengan h &gt; 0; perilaku ekor kanan dan kiri e^{tx} f_X(x); kasus eksis hanya di t = 0 atau satu sisi saja; syarat agar turunan di t = 0 sah.</p>
  <h4>Definisi &amp; notasi</h4><p>MGF dikatakan eksis jika terdapat h &gt; 0 sehingga M_X(t) &lt; inf untuk semua t dengan |t| &lt; h [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ekor: periksa konvergensi integral/deret untuk t &gt; 0 (ekor kanan) dan t &lt; 0 (ekor kiri). Jika salah satu ekor meluruh lebih lambat dari eksponensial (misalnya pangkat x^{-alpha}), maka M_X(t) = inf di sisi tersebut [S4, Sec. 5.7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(2), M_X(t) = 2/(2 - t) konvergen pada (-inf, 2), memuat selang terbuka (-2, 2) sehingga eksis. Sebaliknya, untuk distribusi Cauchy f_X(x) = 1/(pi(1+x^2)), integral e^{tx}/(1+x^2) divergen untuk semua t ≠ 0, sehingga MGF tidak eksis. Latihan: tentukan batas atas t agar M_X(t) konvergen untuk X ~ Eksponensial(0,5) (hasil: t &lt; 0,5).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kekontinuan seragam dan teori ukuran mengenai eksistensi momen tidak dibahas formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat sahnya diferensiasi di bawah tanda integral pada Bab 3 [S2, Sec. 6.4].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan MGF ada hanya karena M_X(0) = 1 tanpa memeriksa apakah integral berhingga untuk t ≠ 0.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan MGF dengan fungsi pembangkit peluang (PGF)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan aljabar antara PGF G_X(s) = E[s^X] dan MGF M_X(t) = G_X(e^t) pada peubah cacah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi PGF peubah diskrit bulat tak-negatif ke MGF dan sebaliknya melalui substitusi s = e^t.</p>
  <h4>Poin bahasan</h4><p>Definisi PGF G_X(s) = E[s^X]; substitusi s = e^t; penurunan faktorial momen dari PGF versus momen mentah dari MGF; kegunaan praktis masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk peubah acak bernilai bulat tak-negatif X, PGF didefinisikan G_X(s) = E[s^X], sehingga M_X(t) = G_X(e^t) dan G_X(s) = M_X(ln s) untuk s &gt; 0 [S4, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konversi: (1) tuliskan G_X(s); (2) ganti setiap kemunculan s dengan e^t untuk memperoleh M_X(t); (3) verifikasi M_X(0) = G_X(1) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Poisson(lambda), G_X(s) = e^{lambda(s - 1)}. Substitusi s = e^t langsung menghasilkan M_X(t) = e^{lambda(e^t - 1)}. Untuk X ~ Binomial(n, p), G_X(s) = (1 - p + ps)^n memberi M_X(t) = (1 - p + p e^t)^n. Latihan: ubah G_X(s) = p s / (1 - (1-p)s) (Geometrik pada {1,2,...}) ke M_X(t) (hasil: p e^t / (1 - (1-p)e^t)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada PGF hanya sebagai jembatan konversi; aplikasi proses percabangan Galton-Watson di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mempercepat penurunan MGF sebaran diskrit pada Bab 4 tanpa harus mengulang deret eksponensial.</p>
  <h4>Kesalahan umum</h4><p>Menyubstitusi s = t alih-alih s = e^t sehingga menghasilkan rumus momen yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Posisi MGF terhadap fungsi karakteristik dan kumulan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan MGF di antara alat transformasi peluang lain agar pembaca tahu kapan harus beralih ke fungsi karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan perbedaan keberadaan MGF versus fungsi karakteristik phi_X(t) = E[e^{itX}] serta definisi fungsi pembangkit kumulan K_X(t) = ln M_X(t).</p>
  <h4>Poin bahasan</h4><p>Keterbatasan MGF pada sebaran ekor berat (Cauchy, Pareto, Lognormal); fungsi karakteristik selalu ada untuk semua peubah acak; fungsi pembangkit kumulan K_X(t) = ln M_X(t); kumulan pertama dan kedua adalah mean dan varians.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pembangkit kumulan (CGF) adalah K_X(t) = ln M_X(t), dengan K'_X(0) = mu dan K''_X(0) = Var(X). Fungsi karakteristik adalah phi_X(t) = E[e^{itX}] yang selalu eksis karena |e^{itX}| = 1 [S2, Sec. 6.4; S4, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pilih: (1) jika semua momen tinggi ada dan ekor meluruh eksponensial, pakai MGF; (2) jika menghitung varians atau skewness hasil jumlah bebas, CGF K_X(t) = ln M_X(t) lebih ringkas; (3) jika sebaran berekor berat seperti Cauchy atau Lognormal, gunakan fungsi karakteristik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ N(mu, sigma^2), M_X(t) = e^{mu t + 0,5 sigma^2 t^2}, sehingga K_X(t) = mu t + 0,5 sigma^2 t^2. Terlihat langsung K'_X(0) = mu, K''_X(0) = sigma^2, dan K^{(n)}_X(0) = 0 untuk semua n ≥ 3. Latihan: hitung K_X(t) untuk X ~ Poisson(lambda) (hasil: lambda(e^t - 1)).</p>
  <h4>Batas Cakupan</h4><p>Teori bilangan kompleks untuk inversi fungsi karakteristik tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberi peta konteks sebelum melangkah ke perhitungan MGF (Bab 2), teorema keunikan (Bab 8), dan teorema batas (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap variabel acak yang punya mean dan varians pasti memiliki MGF (Lognormal adalah contoh tandingan klasik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menghitung fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik analitik menghitung M_X(t) secara langsung dari PMF dan PDF melalui deret geometri, integral parsial, substitusi, dan pengenalan kernel sebaran.</p>
  <details>
  <summary><h3>A. Menghitung MGF dengan penjumlahan deret berhingga dan tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan M_X(t) peubah diskrit menggunakan teorema binomial, deret eksponensial, dan deret geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung MGF dari tabel PMF berhingga maupun sebaran diskrit tak hingga secara aljabar tertutup.</p>
  <h4>Poin bahasan</h4><p>Ekspansi langsung jumlah p_X(x) e^{tx}; penerapan rumus deret geometri jumlah_{k=0}^{inf} r^k = 1/(1-r); identifikasi syarat |r| &lt; 1; penulisan hasil ringkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika deret MGF berbentuk jumlah_{k=0}^{inf} a r(t)^k, maka M_X(t) = a / (1 - r(t)) dengan syarat konvergensi |r(t)| &lt; 1 [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis sigma e^{tx} p_X(x); (2) gabungkan pangkat x menjadi basis (q e^t)^x; (3) jumlahkan deret geometri atau deret Taylor e^u; (4) catat batas domain t dari |r(t)| &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal P(X = k) = 2^{-(k+1)} untuk k = 0, 1, 2, ... . Maka M_X(t) = (1/2) jumlah_{k=0}^{inf} (e^t / 2)^k = (1/2) / (1 - e^t / 2) = 1 / (2 - e^t) untuk e^t / 2 &lt; 1, yaitu t &lt; ln 2 ≈ 0,6931. Latihan: hitung M_X(t) untuk tabel P(X=-1)=0,2; P(X=0)=0,5; P(X=2)=0,3 (hasil: 0,2 e^{-t} + 0,5 + 0,3 e^{2t}).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup deret hipergeometrik umum; contoh dibatasi pada deret geometri, binomial, dan Poisson.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan dasar untuk menurunkan tabel MGF diskrit pada Bab 4 [S1, Sec. 7.7].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat |e^t q| &lt; 1 sehingga menuliskan rumus tertutup seolah berlaku untuk seluruh t real.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung MGF dengan integrasi langsung</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi integral e^{tx} f_X(x) dx untuk PDF berbentuk fungsi konstan, eksponensial sepotong-sepotong, atau polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani kasus khusus t = 0 agar tidak terjadi pembagian nol saat mengintegralkan e^{tx}.</p>
  <h4>Poin bahasan</h4><p>Integral e^{tx} pada selang [a, b]; pemisahan kasus t = 0 (hasil 1) dan t ≠ 0; limit L'Hopital di t -&gt; 0; penyederhanaan dengan fungsi sinus/kosinus hiperbolik jika perlu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Uniform(a, b), M_X(t) = (e^{tb} - e^{ta}) / (t(b - a)) untuk t ≠ 0, dan M_X(0) = 1 [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis batas integral sesuai dukungan S_X; (2) gabungkan suku eksponensial e^{tx} f_X(x); (3) periksa apakah t = 0 membuat penyebut nol; (4) verifikasi limit_{t -&gt; 0} M_X(t) = 1 memakai aturan L'Hopital [S5, Sec. 2.3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ U(0, 4), f_X(x) = 1/4 pada (0, 4). Untuk t ≠ 0, M_X(t) = (1/4) integral_0^4 e^{tx} dx = (e^{4t} - 1) / (4t). Uji limit t -&gt; 0: turunan pembilang/penyebut memberi 4 e^0 / 4 = 1. Latihan: hitung M_X(t) untuk f_X(x) = 2x pada (0, 1) dengan integral parsial (hasil: 2((t-1)e^t + 1)/t^2 untuk t ≠ 0, dan 1 untuk t = 0).</p>
  <h4>Batas Cakupan</h4><p>Untuk PDF polinomial berderajat tinggi, cukup dijelaskan metode integrasi parsial berulang.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perhitungan MGF kontinu pada Bab 5 dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Tidak memisahkan definisi sepotong-sepotong saat t = 0 pada MGF Uniform sehingga menimbulkan bentuk 0/0.</p>
  </details>
  <details>
  <summary><h3>C. Trik melengkapi kuadrat dan substitusi kernel sebaran</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan konstanta normalisasi PDF yang sudah dikenal agar integral MGF selesai tanpa integrasi parsial panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kernel Normal dan Gamma di dalam integral e^{tx} f_X(x) dx untuk membaca nilai integralnya secara instan.</p>
  <h4>Poin bahasan</h4><p>Melengkapi kuadrat pada eksponen Normal; perubahan skala u = (beta - t)x pada integral Gamma; konsep kernel PDF; pemeriksaan domain parameter baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika integral_S g(x; theta) dx = c(theta) diketahui dari normalisasi PDF, maka memodifikasi eksponen ke bentuk g(x; theta') langsung menghasilkan integral sebesar c(theta') [S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gabungkan e^{tx} dengan faktor eksponensial f_X(x); (2) rapikan eksponen agar menyerupai kernel sebaran asal; (3) keluarkan faktor yang tidak memuat x; (4) sisa integral bernilai 1 bila parameter baru valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Gamma(alpha, beta) (parameter laju beta), eksponennya adalah e^{-(beta - t)x}. Agar menjadi kernel Gamma(alpha, beta - t) yang valid, syaratnya beta - t &gt; 0 (t &lt; beta). Faktor pengalinya adalah (beta / (beta - t))^alpha, sehingga M_X(t) = (beta / (beta - t))^alpha. Latihan: tentukan domain t agar kernel Normal baku e^{-x^2/2 + tx} valid (hasil: seluruh t real).</p>
  <h4>Batas Cakupan</h4><p>Hanya digunakan untuk keluarga eksponensial baku seperti Normal, Gamma, dan Eksponensial.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu secara drastis ketika menurunkan MGF di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan substitusi kernel Gamma berlaku untuk semua t tanpa mengecek syarat laju baru beta - t &gt; 0.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung MGF fungsi sepotong-sepotong dan PDF bersimetri</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan integral MGF ketika PDF terdefinisi dalam beberapa selang atau simetris di sekitar titik nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memecah integral pada titik batas dan memanfaatkan simetri genap untuk menyederhanakan perhitungan.</p>
  <h4>Poin bahasan</h4><p>Pemecahan integral pada titik sudut (misal Laplace dan Segitiga); simetri f_X(-x) = f_X(x) menghasilkan M_X(t) = M_X(-t); keterkaitan dengan momen ganjil nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f_X(-x) = f_X(x) untuk semua x, maka M_X(t) merupakan fungsi genap: M_X(-t) = M_X(t), dan semua momen ganjil yang eksis bernilai 0 [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bagi integral menjadi subselang (-inf, 0) dan [0, inf); (2) pada selang negatif lakukan substitusi u = -x; (3) gabungkan kedua komponen eksponensial e^{tu} dan e^{-tu}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Laplace(0, b) dengan f_X(x) = (1/(2b)) e^{-|x|/b}, diperoleh M_X(t) = (1/2) [1/(1 - bt) + 1/(1 + bt)] = 1 / (1 - b^2 t^2) untuk |t| &lt; 1/b. Terlihat jelas M_X(-t) = M_X(t). Latihan: tentukan domain konvergensi Laplace(0, 2) (hasil: |t| &lt; 0,5).</p>
  <h4>Batas Cakupan</h4><p>PDF dengan lebih dari tiga potongan hanya diberikan skema pemecahan batas tanpa hitungan panjang.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk soal cerita kesalahan pengukuran dua arah dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua selang |t| &lt; 1/b dari sisi kiri dan kanan menjadi t &lt; 1/b saja.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa validitas hasil perhitungan MGF</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa cepat (sanity check) untuk menangkap galat aljabar sebelum MGF dipakai mencari momen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi setiap rumus MGF hasil turunan dengan 4 uji cepat tanpa menghitung ulang dari nol.</p>
  <h4>Poin bahasan</h4><p>Uji M_X(0) = 1; uji kepositifan M_X(t) &gt; 0; uji kecembungan M''_X(t) ≥ 0; uji kecocokan tanda turunan pertama M'_X(0) dengan ekspektasi geometris X.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap MGF yang valid pada (-h, h) wajib memenuhi: M_X(0) = 1, M_X(t) &gt; 0, dan bersifat cembung (M''_X(t) = E[X^2 e^{tX}] ≥ 0) [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist 4 langkah: (1) cek M_X(0) = 1 (atau limit_{t-&gt;0} = 1); (2) cek M_X(t) &gt; 0 untuk seluruh t dalam domain; (3) cek tanda M'_X(0) sesuai letak pusat massa X; (4) cek M''_X(0) ≥ (M'_X(0))^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang siswa menulis M_X(t) = lambda / (lambda + t) untuk Eksponensial(lambda). Uji langkah 1 lolos (M(0)=1), uji langkah 2 lolos, namun langkah 3 memberi M'_X(0) = -1/lambda &lt; 0, padahal X ≥ 0 harus memiliki E[X] &gt; 0. Galat tanda segera terdeteksi: seharusnya lambda / (lambda - t). Latihan: uji apakah M(t) = 1 - t^2 mungkin menjadi MGF (tidak, karena M''(0) = -2 &lt; 0).</p>
  <h4>Batas Cakupan</h4><p>Uji perlu ini mendeteksi kesalahan, namun tidak cukup membuktikan suatu fungsi pasti MGF (syarat Bernstein di luar cakupan).</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada seluruh latihan Bab 13–14 dan audit kesalahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai hasil MGF tanpa menguji M_X(0) = 1 dan tanda turunan pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Memperoleh momen dari fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara mengekstrak momen ke-n baik lewat diferensiasi berulang di t = 0 maupun lewat pembacaan koefisien deret Maclaurin.</p>
  <details>
  <summary><h3>A. Teorema momen ke-n melalui turunan di t = 0</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan M^{(n)}_X(0) = E[X^n] dan syarat pertukaran tanda turunan dengan ekspektasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung E[X], E[X^2], E[X^3], dan E[X^4] dengan menurunkan M_X(t) lalu mengevaluasi di t = 0.</p>
  <h4>Poin bahasan</h4><p>Penurunan formal d^n/dt^n E[e^{tX}] = E[X^n e^{tX}]; evaluasi di t = 0; eksistensi semua momen jika MGF ada pada (-h, h); perbedaan momen mentah dan momen pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M_X(t) berhingga pada selang terbuka (-h, h), maka untuk setiap bilangan asli n berlaku E[|X|^n] &lt; inf dan E[X^n] = M^{(n)}_X(0) = d^n M_X(t)/dt^n |_{t=0} [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan domain konvergensi memuat t = 0 di bagian dalam; (2) turunkan M_X(t) terhadap t sebanyak n kali; (3) substitusikan t = 0 pada hasil akhir (jangan sebelum selesai menurunkan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(lambda), M_X(t) = lambda (lambda - t)^{-1}. Turunan pertama: M'_X(t) = lambda (lambda - t)^{-2} memberi E[X] = 1/lambda. Turunan kedua: M''_X(t) = 2 lambda (lambda - t)^{-3} memberi E[X^2] = 2/lambda^2. Turunan ke-n memberi E[X^n] = n!/lambda^n. Latihan: hitung E[X^3] untuk Eksponensial(2) (hasil: 6/8 = 0,75).</p>
  <h4>Batas Cakupan</h4><p>Bukti teoretis teorema konvergensi terdominasi untuk menukar limit turunan dan integral tidak disajikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama untuk menghitung varians, skewness, dan kurtosis di sisa Bab 3 [S1, Sec. 7.7].</p>
  <h4>Kesalahan umum</h4><p>Mensubstitusikan t = 0 sebelum semua turunan selesai, atau mengalikan M^{(n)}_X(0) dengan n! padahal tidak perlu.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung mean dan varians dari turunan pertama dan kedua</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan M'_X(0) dan M''_X(0) untuk memperoleh rata-rata dan varians, serta membandingkannya dengan CGF K_X(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Var(X) baik dari M''_X(0) - (M'_X(0))^2 maupun dari K''_X(0).</p>
  <h4>Poin bahasan</h4><p>Rumus Var(X) = M''_X(0) - [M'_X(0)]^2; definisi K_X(t) = ln M_X(t); bukti ringkas K'_X(0) = M'_X(0) dan K''_X(0) = Var(X); perbandingan beban hitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan M_X(0) = 1 dan K_X(t) = ln M_X(t), berlaku mu = M'_X(0) = K'_X(0) serta Var(X) = M''_X(0) - [M'_X(0)]^2 = K''_X(0) [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis: bila M_X(t) berupa hasil kali atau pangkat besar seperti (1 - p + p e^t)^n atau e^{lambda(e^t - 1)}, ambil logaritma natural K_X(t) terlebih dahulu agar turunan pertama dan kedua jauh lebih singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Poisson(lambda), K_X(t) = lambda(e^t - 1). Maka K'_X(t) = lambda e^t sehingga mu = K'_X(0) = lambda; K''_X(t) = lambda e^t sehingga Var(X) = K''_X(0) = lambda. Jauh lebih singkat daripada menurunkan e^{lambda(e^t - 1)} dua kali. Latihan: gunakan K_X(t) untuk mencari Var(X) pada X ~ Binomial(n, p) (hasil: np(1-p)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mean dan varians; sifat kumulan orde tinggi disinggung singkat pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang secara intensif di Bab 4, 5, 13, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan [M'_X(0)]^2 saat menghitung varians langsung dari M''_X(0).</p>
  </details>
  <details>
  <summary><h3>C. Momen ketiga, keempat, skewness, dan kurtosis</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak ukuran kemiringan dan keruncingan sebaran dari turunan ketiga dan keempat MGF atau CGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kemiringan (skewness) dan kurtosis berlebih (excess kurtosis) dari momen mentah maupun kumulan.</p>
  <h4>Poin bahasan</h4><p>Konversi momen mentah ke momen pusat mu_3 dan mu_4; rumus skewness gamma_1 = mu_3 / sigma^3; kurtosis gamma_2 = mu_4 / sigma^4 - 3; kepraktisan kumulan K^{(3)}(0) = mu_3.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan kumulan dengan momen pusat: K^{(3)}_X(0) = mu_3 = E[(X-mu)^3] dan K^{(4)}_X(0) = mu_4 - 3 sigma^4. Jadi skewness = K^{(3)}(0) / [K''(0)]^{3/2} dan excess kurtosis = K^{(4)}(0) / [K''(0)]^2 [S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung K_X(t) = ln M_X(t); (2) turunkan hingga orde 4 di t = 0; (3) masukkan ke rumus skewness dan excess kurtosis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(lambda), K_X(t) = ln lambda - ln(lambda - t). Maka K'(0)=1/lambda, K''(0)=1/lambda^2, K'''(0)=2/lambda^3, K^{(4)}(0)=6/lambda^4. Didapat skewness = (2/lambda^3)/(1/lambda^3) = 2 dan excess kurtosis = (6/lambda^4)/(1/lambda^4) = 6, keduanya tak bergantung lambda. Latihan: hitung skewness X ~ N(mu, sigma^2) (hasil: 0).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan uji normalitas Jarque-Bera dan inferensi sampel berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metrik bentuk sebaran yang dipakai saat menaksir pendekatan Normal di Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan momen mentah E[X^3]/sigma^3 alih-alih momen pusat E[(X-mu)^3]/sigma^3 saat menghitung skewness.</p>
  </details>
  <details>
  <summary><h3>D. Membaca momen langsung dari deret Maclaurin MGF</h3></summary>
  <p><strong>Catatan:</strong> Menghindari turunan panjang (terutama untuk fungsi rasional atau produk) dengan mengekspansi M_X(t) menjadi deret pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperoleh E[X^n] dengan mengalikan koefisien t^n pada deret Maclaurin M_X(t) dengan n!.</p>
  <h4>Poin bahasan</h4><p>Identitas M_X(t) = jumlah_{n=0}^{inf} E[X^n] t^n / n!; deret baku e^u, 1/(1-u), dan (1+u)^alpha; cara mengisolasi koefisien t^n; efisiensi untuk MGF simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M_X(t) = jumlah_{n=0}^{inf} c_n t^n pada (-h, h), maka E[X^n] = n! * c_n untuk setiap n ≥ 0 [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) uraikan M_X(t) dengan deret baku hingga orde t^n; (2) baca koefisien c_n di depan t^n; (3) kalikan dengan n! untuk mendapatkan E[X^n].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ N(0, 1), M_X(t) = e^{t^2/2} = 1 + t^2/2 + (t^2/2)^2/2! + (t^2/2)^3/3! + ... = 1 + (1/2)t^2 + (1/8)t^4 + (1/48)t^6 + ... . Semua pangkat ganjil nol sehingga E[X^{2k-1}] = 0. Untuk n = 4: E[X^4] = 4! * (1/8) = 24/8 = 3. Untuk n = 6: E[X^6] = 6! * (1/48) = 720/48 = 15. Latihan: tentukan E[X^4] untuk Laplace(0, 1) dari 1/(1-t^2) = 1 + t^2 + t^4 + ... (hasil: 4! * 1 = 24).</p>
  <h4>Batas Cakupan</h4><p>Operasi deret dibatasi hingga orde yang diperlukan (umumnya n ≤ 6).</p>
  <h4>Keterkaitan</h4><p>Sangat ampuh pada soal MGF Normal, Laplace, dan latihan cepat Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan koefisien t^n dengan n! sehingga memperoleh 1/8 alih-alih 3 untuk E[Z^4].</p>
  </details>
  <details>
  <summary><h3>E. Kapan MGF gagal menghasilkan momen (sebaran tanpa MGF)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kasus penting di mana semua momen E[X^n] berhingga tetapi MGF tetap tidak eksis di sekitar 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa eksistensi MGF adalah syarat cukup bagi eksistensi semua momen, bukan syarat perlu.</p>
  <h4>Poin bahasan</h4><p>Lognormal memiliki semua momen E[X^n] = e^{n mu + n^2 sigma^2/2} namun M_X(t) = inf untuk t &gt; 0; deret momen yang divergen; perbedaan dari Cauchy yang bahkan tidak memiliki mean.</p>
  <h4>Definisi &amp; notasi</h4><p>Ada peubah acak seperti X ~ Lognormal(0, 1) yang memiliki seluruh momen berhingga (E[X^n] = e^{n^2/2}) tetapi MGF-nya divergen untuk semua t &gt; 0 [S2, Sec. 6.4; S4, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji nalar: jika M_X(t) eksis di (-h, h) maka semua momen pasti berhingga. Sebaliknya, bila M_X(t) = inf untuk t &gt; 0, jangan simpulkan momen tidak ada sebelum mengecek integral E[|X|^n] langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Lognormal(0, 1), E[X^n] = e^{n^2/2}. Jika kita paksa menyusun deret sum e^{n^2/2} t^n / n!, rasio suku berurutan adalah e^{n + 1/2} |t| / (n+1) -&gt; inf untuk semua t ≠ 0, sehingga jari-jari konvergensi nol. Latihan: apakah Cauchy memiliki mean? (Tidak, karena integral |x|/(pi(1+x^2)) divergen).</p>
  <h4>Batas Cakupan</h4><p>Masalah momen Hamburger dan kriteria Carleman tidak dibahas formal.</p>
  <h4>Keterkaitan</h4><p>Memberi peringatan dini sebelum membahas Teorema Keunikan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pernyataan 'semua momen ada' ekuivalen dengan 'MGF eksis'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Fungsi pembangkit sebaran diskrit klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan merangkum MGF dari sebaran diskrit utama: Bernoulli, Binomial, Geometrik, Binomial Negatif, Poisson, dan catatan mengenai Hipergeometrik.</p>
  <details>
  <summary><h3>A. MGF Bernoulli dan Binomial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MGF Bernoulli(p) lalu memperluasnya ke Binomial(n, p) sebagai jumlah n percobaan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan M_X(t) Bernoulli dan Binomial serta mengekstrak mean dan varians keduanya.</p>
  <h4>Poin bahasan</h4><p>Bernoulli(p): M_X(t) = 1 - p + p e^t; Binomial(n, p): (1 - p + p e^t)^n lewat sifat perkalian atau teorema binomial; domain seluruh t real; penurunan E[X] dan Var(X).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Bernoulli(p), M_X(t) = q + p e^t dengan q = 1 - p. Untuk X ~ Binomial(n, p), M_X(t) = (q + p e^t)^n untuk seluruh t real [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah Binomial: tulis M_X(t) = jumlah_{k=0}^n C(n,k) (p e^t)^k q^{n-k}, lalu terapkan teorema binomial (a + b)^n dengan a = p e^t dan b = q [S2, Sec. 6.4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Binomial(10; 0,3), M_X(t) = (0,7 + 0,3 e^t)^{10}. Turunan pertama: M'_X(t) = 10 (0,7 + 0,3 e^t)^9 (0,3 e^t), jadi E[X] = 3. Melalui CGF: K'_X(0) = 3 dan K''_X(0) = 10(0,3)(0,7) = 2,1. Latihan: tuliskan MGF peubah X ~ Binomial(5; 0,4) dan hitung E[X^2] (hasil: Var + mu^2 = 1,2 + 4 = 5,2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada Binomial standar; variasi Binomial-Poisson tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh prototipe bagi teorema penjumlahan peubah bebas pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan pangkat e^{nt} di luar kurung menjadi (q + p)^n e^{nt} = e^{nt}.</p>
  </details>
  <details>
  <summary><h3>B. MGF Geometrik dan Binomial Negatif</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MGF untuk jumlah percobaan hingga sukses pertama maupun hingga sukses ke-r dengan dua konvensi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan MGF Geometrik pada dukungan {1, 2, ...} dari dukungan {0, 1, 2, ...} beserta batas domain t.</p>
  <h4>Poin bahasan</h4><p>Konvensi A (banyak percobaan, x ≥ 1): p e^t / (1 - q e^t); Konvensi B (banyak gagal, x ≥ 0): p / (1 - q e^t); syarat konvergensi q e^t &lt; 1 atau t &lt; -ln q; perluasan ke Binomial Negatif(r, p).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dukungan {1, 2, ...}: M_X(t) = p e^t / (1 - q e^t) untuk t &lt; -ln q. Untuk dukungan {0, 1, ...}: M_X(t) = p / (1 - q e^t) untuk t &lt; -ln q. Binomial Negatif(r, p) memangkatkan keduanya dengan r [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi konvensi sebelum menghitung: periksa apakah X bernilai minimal 0 atau 1. Lalu gunakan jumlah deret geometri dan catat batas atas t &lt; -ln(1 - p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p = 0,4 (q = 0,6), batas konvergensi adalah t &lt; -ln(0,6) ≈ 0,5108. Pada dukungan {1, 2, ...}, M'_X(0) = 1/p = 2,5 dan Var(X) = q/p^2 = 0,6/0,16 = 3,75. Pada dukungan {0, 1, ...}, E[X] = q/p = 1,5 dan Var(X) = 3,75 (sama karena bergeser 1). Latihan: tentukan M_X(t) untuk Binomial Negatif(r=3, p=0,5) pada dukungan {3, 4, ...} (hasil: (0,5 e^t / (1 - 0,5 e^t))^3, t &lt; ln 2).</p>
  <h4>Batas Cakupan</h4><p>Selalu wajib menyatakan konvensi dukungan secara eksplisit di setiap soal.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada pemodelan waktu tunggu diskrit dan perbandingan klaim pada Bab 15 [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Kesalahan umum</h4><p>Mencampur rumus mean dukungan {0, 1, ...} dengan MGF dukungan {1, 2, ...}.</p>
  </details>
  <details>
  <summary><h3>C. MGF distribusi Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan M_X(t) = e^{lambda(e^t - 1)} memakai deret Maclaurin eksponensial dan menurunkan sifat aditivitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan MGF Poisson(lambda), mengonfirmasi semua kumulannya bernilai lambda, dan membuktikan jumlah Poisson bebas tetap Poisson.</p>
  <h4>Poin bahasan</h4><p>Deret eksponensial sum (lambda e^t)^k / k!; faktor e^{-lambda}; domain seluruh t real; semua kumulan K^{(n)}_X(0) = lambda; sifat jumlah bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Poisson(lambda), M_X(t) = e^{lambda(e^t - 1)} untuk seluruh t real, dan K_X(t) = lambda(e^t - 1) [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis e^{-lambda} jumlah_{k=0}^{inf} (lambda e^t)^k / k!; (2) kenali jumlah tersebut sebagai e^{lambda e^t}; (3) gabungkan eksponen menjadi e^{lambda(e^t - 1)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Poisson(4), M_X(t) = e^{4(e^t - 1)}. Momen ketiga pusat sama dengan kumulan ketiga K'''_X(0) = 4, sehingga skewness = 4 / 4^{3/2} = 0,5. Excess kurtosis = 4 / 16 = 0,25. Latihan: bila X ~ Poisson(2) dan Y ~ Poisson(3) bebas, tentukan M_{X+Y}(t) (hasil: e^{5(e^t - 1)}, yaitu Poisson(5)).</p>
  <h4>Batas Cakupan</h4><p>Poisson majemuk (compound Poisson) dibahas di Bab 15 sebagai aplikasi soal cerita klaim.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung dari soal cerita klaim (Bab 15) dan kajian kasus kerusakan harian (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menulis M_X(t) = e^{lambda e^t - 1} alih-alih e^{lambda(e^t - 1)}.</p>
  </details>
  <details>
  <summary><h3>D. MGF diskrit seragam (Discrete Uniform)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung MGF peubah diskrit seragam pada {1, 2, ..., n} maupun {a, a+1, ..., b} menggunakan deret geometri berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk tertutup MGF Diskrit Uniform dan mengevaluasi limit di t = 0.</p>
  <h4>Poin bahasan</h4><p>Deret geometri berhingga sum_{k=a}^b e^{tk}; pemisahan kasus t = 0; penyederhanaan dengan rumus (e^{t(b+1)} - e^{ta}) / (e^t - 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ DiscreteUniform(a, b) dengan m = b - a + 1 titik, M_X(t) = (e^{ta} (1 - e^{mt})) / (m (1 - e^t)) untuk t ≠ 0 dan M_X(0) = 1 [S3, Sec. 4.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) faktorkan e^{ta}; (2) jumlahkan 1 + e^t + ... + e^{(m-1)t} = (1 - e^{mt})/(1 - e^t); (3) bagi dengan m = b - a + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk dadu enam sisi X dalam {1, 2, ..., 6}, M_X(t) = e^t (1 - e^{6t}) / (6 (1 - e^t)) untuk t ≠ 0 dan M_X(0) = 1. Uji mean dengan ekspansi atau limit memberi E[X] = (1+6)/2 = 3,5. Latihan: tuliskan M_X(t) untuk koin simetris pada {0, 1} dan sederhanakan (hasil: (1 + e^t)/2).</p>
  <h4>Batas Cakupan</h4><p>Distribusi seragam berindeks spasi bukan 1 dapat diolah lewat transformasi linier Bab 6.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum sebaran diskrit pada tabel rangkuman Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan MGF diskrit seragam pada {0, 1, ..., n} dengan MGF kontinu seragam U(0, n).</p>
  </details>
  <details>
  <summary><h3>E. Catatan khusus MGF Hipergeometrik dan batasan praktis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa MGF distribusi Hipergeometrik tidak berbentuk aljabar sederhana untuk keperluan penurunan tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan MGF Hipergeometrik jarang dipakai dalam perhitungan langsung dan mengetahui pendekatan Binomialnya.</p>
  <h4>Poin bahasan</h4><p>Bentuk deret dengan koefisien binomial ganda; tidak adanya penyederhanaan tertutup tanpa fungsi hipergeometrik Gauss; pendekatan oleh Binomial ketika N &gt;&gt; n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Hipergeometrik(N, K, n), M_X(t) = sum_x [C(K,x) C(N-K,n-x) / C(N,n)] e^{tx} yang tidak memiliki rumus elementer sederhana [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi praktis: untuk menghitung E[X] dan Var(X) Hipergeometrik gunakan indikator linier (Buku 07); gunakan MGF Binomial(n, K/N) sebagai hampiran jika n/N ≤ 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sampel n = 5 dari populasi N = 200 dengan K = 40 cacat memiliki p = 0,2 dan faktor koreksi populasi (200-5)/(200-1) = 195/199 ≈ 0,9799. MGF Binomial (0,8 + 0,2 e^t)^5 memberi mean tepat 1 dan varians 0,80 vs eksak 0,7839. Latihan: hitung galat relatif hampiran varians tersebut (hasil: sekitar 2,05%).</p>
  <h4>Batas Cakupan</h4><p>Fungsi hipergeometrik Gauss _2F_1 di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mencegah kebuntuan saat pembaca menemui soal MGF dari pengambilan tanpa pengembalian.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan sifat perkalian MGF pada percobaan tanpa pengembalian yang saling bergantung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fungsi pembangkit sebaran kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan merangkum MGF distribusi kontinu utama: Uniform, Eksponensial, Gamma, Chi-kuadrat, Normal, dan Laplace.</p>
  <details>
  <summary><h3>A. MGF distribusi Uniform kontinu U(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MGF U(a, b) dan mengeksplorasi simetri sekitar titik tengah (a + b)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan M_X(t) untuk U(a, b), memisahkan nilai t = 0, dan membaca momennya lewat deret Taylor.</p>
  <h4>Poin bahasan</h4><p>Integral langsung 1/(b-a) integral_a^b e^{tx} dx; definisi sepotong-sepotong di t = 0; penulisan simetris e^{t(a+b)/2} sinh(t(b-a)/2) / (t(b-a)/2); domain seluruh t real.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ U(a, b), M_X(t) = (e^{tb} - e^{ta}) / (t(b - a)) untuk t ≠ 0, dan M_X(0) = 1, eksis pada seluruh t real [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk momen cepat dari U(-c, c): M_X(t) = (e^{ct} - e^{-ct})/(2ct) = 1 + (ct)^2/3! + (ct)^4/5! + ... . Koefisien t^{2k} langsung memberi E[X^{2k}] = c^{2k}/(2k+1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ U(-1, 1), M_X(t) = sinh(t)/t = 1 + t^2/6 + t^4/120 + ... . Dari sini E[X^2] = 2!*(1/6) = 1/3 dan E[X^4] = 4!*(1/120) = 1/5. Latihan: hitung E[X^4] untuk U(-3, 3) (hasil: 3^4 / 5 = 16,2).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk Uniform 1D; Uniform pada cakram atau segitiga di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh prototipe pemisahan kasus t = 0 pada Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan batas nilai M_X(0) = 1 pada rumus Uniform kontinu.</p>
  </details>
  <details>
  <summary><h3>B. MGF distribusi Eksponensial, Gamma, dan Chi-kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MGF keluarga Gamma menggunakan konvensi laju lambda dan menunjukkan Eksponensial serta Chi-kuadrat sebagai kasus khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi MGF Gamma antara parameter laju (rate) dan skala (scale) serta menurunkan MGF Chi-kuadrat.</p>
  <h4>Poin bahasan</h4><p>Eksponensial(lambda): lambda/(lambda - t) atau (1 - t/lambda)^{-1}; Gamma(alpha, beta) laju: (beta/(beta - t))^alpha; Gamma(alpha, theta) skala: (1 - theta t)^{-alpha}; Chi-kuadrat(k) = Gamma(k/2, 1/2).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan parameter laju beta &gt; 0, X ~ Gamma(alpha, beta) memiliki M_X(t) = (beta / (beta - t))^alpha untuk t &lt; beta. Untuk X ~ chi^2(k), M_X(t) = (1 - 2t)^{-k/2} untuk t &lt; 1/2 [S2, Sec. 6.4; S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konvensi: pastikan E[X] = M'_X(0) cocok dengan konvensi buku. Jika laju beta, E[X] = alpha/beta; jika skala theta, E[X] = alpha*theta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Gamma(3, 2) (laju beta = 2), M_X(t) = (2/(2 - t))^3 untuk t &lt; 2. Didapat E[X] = 3/2 = 1,5 dan Var(X) = 3/4 = 0,75. Untuk X ~ chi^2(6) = Gamma(3, 1/2), M_X(t) = (1 - 2t)^{-3} untuk t &lt; 0,5, memberi E[X] = 6 dan Var(X) = 12. Latihan: tuliskan MGF untuk Eksponensial dengan mean 5 (laju 0,2) (hasil: (1 - 5t)^{-1}, t &lt; 0,2).</p>
  <h4>Batas Cakupan</h4><p>Selalu wajib menyebut apakah parameter kedua Gamma adalah laju atau skala.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung pembuktian sifat penjumlahan Gamma dan Chi-kuadrat di Bab 7 [S2, Sec. 6.4; S5, Sec. 2.3].</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara konvensi laju (beta/(beta-t))^alpha dan skala (1 - beta t)^{-alpha}.</p>
  </details>
  <details>
  <summary><h3>C. MGF distribusi Normal baku dan Normal umum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan M_Z(t) = e^{t^2/2} dengan melengkapi kuadrat lalu memperluasnya ke N(mu, sigma^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan M_Z(t) = e^{t^2/2} dan M_X(t) = e^{mu t + sigma^2 t^2 / 2} untuk seluruh t real.</p>
  <h4>Poin bahasan</h4><p>Melengkapi kuadrat -z^2/2 + tz = -(z-t)^2/2 + t^2/2; normalisasi integral Normal bergeser; transformasi linier X = mu + sigma Z; seluruh kumulan orde ≥ 3 nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Z ~ N(0, 1), M_Z(t) = e^{t^2/2}. Untuk X ~ N(mu, sigma^2), M_X(t) = e^{mu t + (1/2) sigma^2 t^2} untuk seluruh t real [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis M_Z(t) = (1/akar(2 pi)) integral e^{-z^2/2 + tz} dz; (2) faktorkan e^{t^2/2} ke luar; (3) sisa integral adalah PDF N(t, 1) bernilai 1; (4) terapkan X = mu + sigma Z -&gt; M_X(t) = e^{mu t} M_Z(sigma t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ N(10, 4) (sigma = 2), M_X(t) = e^{10t + 2t^2}. Dari CGF K_X(t) = 10t + 2t^2 langsung terbaca E[X] = 10, Var(X) = 4, dan skewness = 0. Latihan: bila diketahui M_Y(t) = e^{-3t + 8t^2}, tentukan sebaran Y (hasil: N(-3, 16), sehingga sigma = 4).</p>
  <h4>Batas Cakupan</h4><p>Normal multivariat MGF vektor hanya disinggung sekilas sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang pada Bab 6 (transformasi linier), Bab 7 (jumlah Normal), Bab 8 (pengenalan), dan Bab 17 (CLT).</p>
  <h4>Kesalahan umum</h4><p>Menulis koefisien t^2 sebagai sigma^2 alih-alih sigma^2 / 2.</p>
  </details>
  <details>
  <summary><h3>D. MGF distribusi Laplace dan eksponensial dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MGF distribusi Laplace(mu, b) dengan menggabungkan dua sisi eksponensial dan melihat hubungannya dengan selisih dua Eksponensial bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan M_X(t) = e^{mu t} / (1 - b^2 t^2) dan menginterpretasikannya sebagai selisih X_1 - X_2.</p>
  <h4>Poin bahasan</h4><p>Integrasi terpisah x &lt; mu dan x ≥ mu; syarat konvergensi |t| &lt; 1/b; identitas Laplace(0, 1/lambda) = Eksponensial(lambda) - Eksponensial(lambda); excess kurtosis = 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Laplace(mu, b) dengan PDF (1/(2b)) e^{-|x-mu|/b}, M_X(t) = e^{mu t} / (1 - b^2 t^2) untuk |t| &lt; 1/b [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi cepat: bila X_1, X_2 i.i.d. Eksponensial(1/b), maka M_{X_1 - X_2}(t) = [1/(1-bt)] * [1/(1+bt)] = 1/(1 - b^2 t^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Laplace(2, 0,5), M_X(t) = e^{2t} / (1 - 0,25 t^2) untuk |t| &lt; 2. Dari CGF K_X(t) = 2t - ln(1 - 0,25 t^2), diperoleh mu = 2 dan Var(X) = 2 b^2 = 0,5. Excess kurtosis Laplace selalu 3 (ekor lebih tebal dari Normal). Latihan: tentukan batas t agar MGF Laplace(0, 4) konvergen (hasil: |t| &lt; 0,25).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada Laplace simetris; Laplace asimetris di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh perbandingan ekor tebal terhadap Normal pada kajian kasus pengukuran Bab 18 [S2, Sec. 6.4].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat t &lt; 1/b saja dan melupakan batas bawah t &gt; -1/b.</p>
  </details>
  <details>
  <summary><h3>E. Sebaran kontinu yang MGF-nya tidak memiliki bentuk elementer (Beta, Weibull, Lognormal)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sebaran kontinu penting yang tidak memiliki MGF aljabar tertutup atau bahkan tidak memiliki MGF sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sebaran yang MGF-nya tidak tertutup (Beta) dari sebaran yang MGF-nya divergen (Lognormal, Cauchy, Student-t).</p>
  <h4>Poin bahasan</h4><p>Beta(a, b): eksis untuk semua t real karena dukungan terbatas [0,1], berupa deret tak hingga; Weibull(k, lambda): eksis jika k ≥ 1; Lognormal: semua momen ada tapi MGF = inf untuk t &gt; 0; Student-t dan Cauchy: ekor pangkat membuat MGF tidak eksis.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran dengan dukungan terbatas [a, b] selalu memiliki MGF pada seluruh t real, namun belum tentu berbentuk fungsi elementer. Sebaran berekor pangkat seperti Cauchy atau Student-t tidak memiliki MGF pada selang terbuka sekitar 0 [S4, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan identifikasi: periksa ekor kanan x -&gt; +inf; bila f_X(x) meluruh seperti x^{-p} (pangkat) atau lebih lambat dari e^{-c x}, MGF divergen untuk t &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Beta(2, 2), f_X(x) = 6x(1-x) pada (0, 1). Dukungan terbatas sehingga M_X(t) pasti ada untuk semua t real, tetapi bernilai 6[(t-2)e^t + (t+2)]/t^3 untuk kasus bulat khusus ini; secara umum untuk Beta(a, b) tidak bulat berupa deret tak hingga. Sebaliknya, Student-t(df=5) punya mean dan varians namun MGF = inf untuk semua t ≠ 0. Latihan: apakah U(0, 1000) memiliki MGF untuk t = 100? (Ya, karena dukungannya terbatas).</p>
  <h4>Batas Cakupan</h4><p>Deret confluent hypergeometric untuk Beta umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi keterbatasan MGF pada analisis data nyata dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira Student-t memiliki MGF hanya karena grafiknya menyerupai lonceng Normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sifat linier fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku MGF di bawah transformasi afin Y = aX + b, pergeseran lokasi, perubahan skala, pencerminan, dan pembakuan Z = (X - mu)/sigma.</p>
  <details>
  <summary><h3>A. Teorema transformasi linier Y = aX + b</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dan menggunakan identitas M_{aX + b}(t) = e^{bt} M_X(at) beserta perubahan domain konvergensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung MGF dari Y = aX + b langsung dari M_X(t) tanpa mengulang integrasi atau penjumlahan.</p>
  <h4>Poin bahasan</h4><p>Bukti satu baris dari definisi E[e^{t(aX+b)}]; efek pergeseran b menjadi faktor e^{bt}; efek skala a mengubah argumen t menjadi at; penyesuaian domain konvergensi |at| &lt; h.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Y = aX + b dengan a, b konstan dan M_X(t) eksis pada domain D_X, maka M_Y(t) = e^{bt} M_X(at) untuk semua t sehingga at berada dalam D_X [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis M_X(t) dan domainnya; (2) ganti setiap t dengan at; (3) kalikan seluruh ekspresi dengan e^{bt}; (4) selesaikan pertidaksamaan at dalam D_X untuk domain baru t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika X ~ Eksponensial(2) dengan M_X(t) = 2/(2 - t) pada t &lt; 2, dan Y = 3X - 4, maka M_Y(t) = e^{-4t} * 2/(2 - 3t) dengan domain 3t &lt; 2, yaitu t &lt; 2/3. Cek mean: M'_Y(0) = -4 + 3*(0,5) = -2,5 = 3*0,5 - 4. Latihan: bila X ~ N(2, 9) dan Y = 2X + 1, tentukan M_Y(t) (hasil: e^{5t + 18t^2}, yaitu N(5, 36)).</p>
  <h4>Batas Cakupan</h4><p>Khusus transformasi afin satu peubah; transformasi nonlinier seperti X^2 merujuk Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi sifat aljabar paling sering digunakan pada Bab 7, 8, 13, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan faktor e^{bt} di dalam argumen M_X sehingga keliru menulis M_X(at + b).</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran lokasi Y = X + b dan efeknya pada CGF</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pergeseran murni b terhadap MGF, kumulan pertama, serta kekebalan kumulan orde ≥ 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa pergeseran b hanya menambah konstanta b pada mean tanpa mengubah varians, skewness, atau kurtosis.</p>
  <h4>Poin bahasan</h4><p>M_{X+b}(t) = e^{bt} M_X(t); K_{X+b}(t) = bt + K_X(t); turunan orde ≥ 2 menghilangkan suku bt; pemusatan peubah X - mu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Y = X + b, berlaku K_Y(t) = bt + K_X(t), sehingga K'_Y(0) = K'_X(0) + b dan K^{(n)}_Y(0) = K^{(n)}_X(0) untuk seluruh n ≥ 2 [S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memusatkan sebaran agar M'_Y(0) = 0, cukup kalikan M_X(t) dengan e^{-mu t}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Poisson(5), Y = X - 5 memiliki M_Y(t) = e^{-5t} e^{5(e^t - 1)} = e^{5(e^t - 1 - t)}. Turunan K_Y(t) memberi E[Y] = 0, Var(Y) = 5, dan K'''_Y(0) = 5 (identik dengan X). Latihan: jika X ~ U(0, 2) dan Y = X + 10, hitung M_Y(0) dan M''_Y(0) - [M'_Y(0)]^2 (hasil: 1 dan 1/3).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pergeseran parameter bentuk (seperti Gamma).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk pembakuan variabel acak di subbab E dan teorema batas di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira pergeseran b juga mengalikan varians dengan b^2.</p>
  </details>
  <details>
  <summary><h3>C. Perubahan skala Y = aX dan pencerminan Y = -X</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek perkalian skala a &gt; 0, pembagian unit, dan pencerminan a = -1 terhadap domain konvergensi dan tanda momen ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyesuaikan batas domain konvergensi ketika a &lt; 0 (tanda pertidaksamaan wajib dibalik).</p>
  <h4>Poin bahasan</h4><p>Skala a &gt; 0: domain melebar/menyempit; pencerminan a = -1: M_{-X}(t) = M_X(-t); uji simetri X dan -X bersebaran sama; efek pada momen ganjil (-1)^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Y = aX dengan a ≠ 0, M_Y(t) = M_X(at) dan E[Y^n] = a^n E[X^n]. Bila a = -1, domain t &lt; c berbalik menjadi -t &lt; c, yaitu t &gt; -c [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah domain: (1) substitusi at ke syarat konvergensi asal; (2) bila a &lt; 0, balik tanda pertidaksamaan saat membagi dengan a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika X ~ Eksponensial(1) (t &lt; 1) dan Y = -X, maka M_Y(t) = 1/(1 + t) dengan domain -t &lt; 1, yaitu t &gt; -1. Momen ganjilnya berbalik tanda: E[Y] = -1 dan E[Y^3] = -6, sedangkan E[Y^2] = 2 tetap positif. Latihan: jika X ~ Gamma(2, 3) (t &lt; 3) dan Y = -2X, tentukan M_Y(t) dan domainnya (hasil: (3/(3+2t))^2, t &gt; -1,5).</p>
  <h4>Batas Cakupan</h4><p>Kasus a = 0 menghasilkan peubah konstan Y = 0 dengan M_Y(t) = 1.</p>
  <h4>Keterkaitan</h4><p>Kunci untuk menyelesaikan MGF selisih X - Y = X + (-Y) pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda ketaksamaan domain saat a negatif.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi satuan pengukuran dan konversi skala</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat linier MGF pada konversi satuan praktis seperti Celsius ke Fahrenheit atau meter ke milimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan MGF data dalam satuan baru dari MGF satuan lama dan mengecek kesesuaian momennya.</p>
  <h4>Poin bahasan</h4><p>Konversi F = 1,8C + 32; konversi meter ke sentimeter; pengecekan dimensi parameter t (satuan t adalah kebalikan satuan X); dampak pada selang konvergensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena eksponen tX harus tak berdimensi, satuan parameter t adalah [satuan X]^{-1}. Transformasi Y = aX + b mengubah M_Y(t) = e^{bt} M_X(at) [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tuliskan persamaan konversi Y = aX + b; (2) terapkan sifat linier; (3) periksa satuan t baru sesuai dengan satuan Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: galat termometer C ~ N(0, 0,25) derajat Celsius (sigma = 0,5). Dalam Fahrenheit F = 1,8C + 32, M_F(t) = e^{32t} M_C(1,8t) = e^{32t + 0,5*(1,8)^2*0,25 t^2} = e^{32t + 0,405 t^2}. Jadi F ~ N(32; 0,81) dengan sigma_F = 0,9 derajat Fahrenheit. Latihan: jika X ~ U(0, 1) meter dan Y = 100X cm, tentukan M_Y(t) (hasil: (e^{100t} - 1)/(100t)).</p>
  <h4>Batas Cakupan</h4><p>Konversi nonlinier seperti decibel atau skala pH tidak menggunakan sifat linier ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 15 (transformasi satuan pengukuran) dengan representasi MGF.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan konstanta konversi ke dalam faktor skala sehingga varians ikut bergeser oleh konstanta 32.</p>
  </details>
  <details>
  <summary><h3>E. Pembakuan variabel acak Z = (X - mu) / sigma</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus MGF peubah terstandardisasi Z sebagai persiapan langsung untuk Teorema Limit Pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan M_Z(t) = e^{-mu t / sigma} M_X(t / sigma) dan memverifikasi M'_Z(0) = 0 serta M''_Z(0) = 1.</p>
  <h4>Poin bahasan</h4><p>Menulis Z = (1/sigma)X - mu/sigma; substitusi a = 1/sigma dan b = -mu/sigma; ekspansi Taylor e^{-mu t/sigma} M_X(t/sigma) = 1 + t^2/2 + O(t^3); kaitan dengan skewness dan kurtosis.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika E[X] = mu dan SD(X) = sigma &gt; 0, maka Z = (X - mu)/sigma memiliki M_Z(t) = e^{-mu t / sigma} M_X(t / sigma) dengan M_Z(0) = 1, M'_Z(0) = 0, dan M''_Z(0) = 1 [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung mu dan sigma dari X; (2) substitusikan t -&gt; t/sigma pada M_X(t); (3) kalikan e^{-mu t / sigma}; (4) verifikasi ekspansi sampai orde t^2 memberi 1 + t^2/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Poisson(lambda), mu = lambda dan sigma = akar(lambda). Maka M_Z(t) = e^{-akar(lambda) t} e^{lambda(e^{t/akar(lambda)} - 1)} = exp(lambda [e^{t/akar(lambda)} - 1 - t/akar(lambda)]). Ekspansi e^u memberi exp(t^2/2 + t^3/(6 akar(lambda)) + ...) yang mendekati e^{t^2/2} saat lambda besar. Latihan: tuliskan M_Z(t) untuk X ~ Eksponensial(1) (hasil: e^{-t}/(1-t), t &lt; 1).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian limit n -&gt; inf secara penuh dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan utama pembuktian Teorema Limit Pusat lewat MGF di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membagi t dengan varians sigma^2 alih-alih simpangan baku sigma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fungsi pembangkit jumlah peubah bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan sifat terpenting MGF: mengubah penjumlahan peubah acak bebas (konvolusi) menjadi perkalian fungsi aljabar biasa.</p>
  <details>
  <summary><h3>A. Teorema perkalian MGF untuk peubah acak bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan M_{X+Y}(t) = M_X(t) M_Y(t) ketika X dan Y saling bebas, beserta domain irisan konvergensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan teorema perkalian dari sifat E[g(X)h(Y)] = E[g(X)]E[h(Y)] dan menentukan domain konvergensi hasil kali.</p>
  <h4>Poin bahasan</h4><p>Identitas e^{t(X+Y)} = e^{tX} e^{tY}; pemakaian kebebasan untuk memfaktorkan ekspektasi; domain hasil kali adalah irisan D_X irisan D_Y; perluasan ke n peubah bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_1, ..., X_n saling bebas dengan MGF M_{X_i}(t) pada domain D_i, maka untuk S_n = jumlah_{i=1}^n X_i berlaku M_{S_n}(t) = produk_{i=1}^n M_{X_i}(t) pada irisan semua D_i [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan asumsi kebebasan terpenuhi; (2) kalikan seluruh M_{X_i}(t); (3) sederhanakan pangkat/faktor aljabar; (4) ambil irisan domain (batas atas terkecil dan batas bawah terbesar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila X ~ Eksponensial(2) (t &lt; 2) dan Y ~ Eksponensial(5) (t &lt; 5) bebas, maka M_{X+Y}(t) = 2/(2-t) * 5/(5-t) = 10/((2-t)(5-t)) pada irisan t &lt; min(2, 5) = 2. Latihan: jika X_1, X_2 i.i.d. Bernoulli(p), tentukan M_{X_1+X_2}(t) (hasil: (1 - p + p e^t)^2, yaitu Binomial(2, p)).</p>
  <h4>Batas Cakupan</h4><p>Syarat kebebasan mutlak diperlukan; kasus tak bebas (berkorelasi) dibahas pada subbab E.</p>
  <h4>Keterkaitan</h4><p>Menggantikan integral konvolusi yang berat dari Buku 15 Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gabungan (union) domain konvergensi alih-alih irisan (intersection).</p>
  </details>
  <details>
  <summary><h3>B. MGF jumlah peubah i.i.d. dan rata-rata sampel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teorema perkalian pada n salinan bebas bersebaran identik (i.i.d.) serta rata-rata sampel X-bar = S_n / n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan M_{S_n}(t) = [M_X(t)]^n dan M_{X-bar}(t) = [M_X(t/n)]^n dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Kasus i.i.d.: M_{S_n}(t) = [M_X(t)]^n; rata-rata sampel X-bar = (1/n) S_n; kombinasi dengan sifat skala memberi M_{X-bar}(t) = [M_X(t/n)]^n; implikasi pada mean dan varians X-bar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X_1, ..., X_n i.i.d. dengan MGF M_X(t), berlaku M_{S_n}(t) = [M_X(t)]^n dan M_{X-bar}(t) = [M_X(t/n)]^n [S5, Sec. 5.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan CGF agar lebih cepat: K_{X-bar}(t) = n K_X(t/n). Turunan pertama memberi K'_{X-bar}(0) = K'_X(0) = mu; turunan kedua memberi K''_{X-bar}(0) = K''_X(0)/n = sigma^2/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 16 sampel i.i.d. dari N(mu, sigma^2), M_{X-bar}(t) = [exp(mu t/16 + sigma^2 (t/16)^2 / 2)]^{16} = exp(mu t + (sigma^2/16) t^2 / 2), sehingga X-bar ~ N(mu, sigma^2/16). Latihan: tuliskan M_{X-bar}(t) untuk n = 10 sampel i.i.d. Eksponensial(lambda) (hasil: (n lambda / (n lambda - t))^n = (10 lambda / (10 lambda - t))^{10}).</p>
  <h4>Batas Cakupan</h4><p>Distribusi t dan F untuk inferensi sampel berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke hukum bilangan besar dan CLT di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis M_{X-bar}(t) = M_X(t/n) (lupa memangkatkan n) atau [M_X(t)]^n / n.</p>
  </details>
  <details>
  <summary><h3>C. Sifat aditif keluarga sebaran (Binomial, Poisson, Gamma, Chi-kuadrat, Normal)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat ketertutupan terhadap penjumlahan bebas (reproductive property) dari lima sebaran utama dalam satu langkah aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali sebaran jumlah dua atau lebih peubah bebas sejenis hanya dengan mengalikan MGF-nya.</p>
  <h4>Poin bahasan</h4><p>Binomial(n_1, p) + Binomial(n_2, p) = Binomial(n_1+n_2, p); Poisson(lambda_1) + Poisson(lambda_2) = Poisson(lambda_1+lambda_2); Gamma(a_1, b) + Gamma(a_2, b) = Gamma(a_1+a_2, b); chi^2(k_1)+chi^2(k_2)=chi^2(k_1+k_2); Normal + Normal = Normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan sifat perkalian MGF (dan teorema keunikan Bab 8): jumlah bebas dari dua Poisson, Gamma berlaju sama, Binomial berpeluang sama, Chi-kuadrat, atau Normal tetap berada dalam keluarga yang sama [S2, Sec. 6.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat wajib: periksa kesamaan parameter pendukung (p sama untuk Binomial; laju beta sama untuk Gamma). Untuk Poisson dan Normal, parameternya boleh berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila X ~ Binomial(4; 0,3) dan Y ~ Binomial(6; 0,3) bebas, M_{X+Y}(t) = (0,7 + 0,3 e^t)^{10}, sehingga X + Y ~ Binomial(10; 0,3). Sebaliknya, bila p berbeda (misal 0,3 dan 0,5), M_{X+Y}(t) = (0,7+0,3e^t)^4 (0,5+0,5e^t)^6 yang bukan Binomial. Latihan: tentukan sebaran jumlah X_1 ~ Gamma(2, 5) dan X_2 ~ Gamma(4, 5) bebas (hasil: Gamma(6, 5)).</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan dengan parameter p atau laju beta berbeda dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Merupakan contoh utama yang dirujuk oleh teorema keunikan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan Binomial(n_1, p_1) + Binomial(n_2, p_2) menjadi Binomial(n_1+n_2, (p_1+p_2)/2) padahal p berbeda.</p>
  </details>
  <details>
  <summary><h3>D. MGF selisih peubah acak bebas D = X - Y</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sifat pencerminan (Bab 6C) dan perkalian (Bab 7A) untuk menghitung M_{X-Y}(t) = M_X(t) M_Y(-t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan MGF selisih dua peubah bebas beserta irisan domainnya.</p>
  <h4>Poin bahasan</h4><p>Menulis X - Y = X + (-Y); substitusi M_{-Y}(t) = M_Y(-t); contoh selisih dua Normal; contoh selisih dua Eksponensial menjadi Laplace.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X dan Y saling bebas, maka M_{X-Y}(t) = M_X(t) M_Y(-t) untuk semua t di mana t dalam D_X dan -t dalam D_Y [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatian tanda: varians selisih peubah bebas tetap menjumlah, Var(X - Y) = Var(X) + Var(Y), yang langsung terlihat dari turunan kedua CGF K_{X-Y}(t) = K_X(t) + K_Y(-t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika X ~ N(50, 16) dan Y ~ N(45, 9) bebas, maka M_{X-Y}(t) = e^{50t + 8t^2} * e^{-45t + 4,5t^2} = e^{5t + 12,5t^2}. Jadi X - Y ~ N(5, 25) dengan sigma = 5. Latihan: bila X, Y i.i.d. Eksponensial(3), tentukan M_{X-Y}(t) dan domainnya (hasil: 9/(9 - t^2), |t| &lt; 3, yaitu Laplace(0, 1/3)).</p>
  <h4>Batas Cakupan</h4><p>Selisih dua Poisson menghasilkan sebaran Skellam (cukup ditulis bentuk MGF-nya tanpa fungsi Bessel).</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menganalisis galat selisih pengukuran dan margin klaim pada Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan varians alih-alih menjumlahkannya atau lupa menukar tanda t pada M_Y(-t).</p>
  </details>
  <details>
  <summary><h3>E. Mengapa M_{X+Y}(t) ≠ M_X(t) M_Y(t) bila tidak bebas (kasus tandingan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh tandingan sederhana yang membuktikan syarat kebebasan tidak boleh diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung M_{X+Y}(t) untuk peubah tak bebas (misal Y = X) dan membandingkannya dengan M_X(t) M_Y(t).</p>
  <h4>Poin bahasan</h4><p>Uji Y = X: M_{2X}(t) = M_X(2t) ≠ [M_X(t)]^2; uji korelasi negatif Y = -X: M_{X-X}(t) = 1 ≠ M_X(t) M_X(-t); konsep MGF bersama M_{X,Y}(s, t).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum, M_{X+Y}(t) = M_{X,Y}(t, t) = E[e^{tX + tY}], yang hanya sama dengan M_X(t) M_Y(t) bila kebebasan atau sifat faktorisasi khusus berlaku [S2, Sec. 6.4; S4, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji diagnostik cepat: jika M_{X+Y}(t) ≠ M_X(t) M_Y(t) pada suatu t, maka X dan Y pasti tidak bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal X ~ N(0, 1) dan Y = X. Maka X + Y = 2X ~ N(0, 4) sehingga M_{X+Y}(t) = e^{2t^2}. Sebaliknya, hasil kali M_X(t) M_Y(t) = e^{t^2/2} * e^{t^2/2} = e^{t^2}. Keduanya jelas berbeda karena varians 4 ≠ 2. Latihan: bandingkan M_{X+Y}(t) dan M_X(t)M_Y(t) jika X ~ Bernoulli(0,5) dan Y = 1 - X (hasil: e^t vs (0,5 + 0,5 e^t)^2).</p>
  <h4>Batas Cakupan</h4><p>Teori MGF bersama M_{X,Y}(s, t) secara penuh hanya sebagai pengenalan singkat.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan paling fatal pada audit Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan M_{X+Y}(t) = M_X(t) M_Y(t) hanya karena Cov(X, Y) = 0 (tidak berkorelasi ≠ bebas).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Keunikan fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan Teorema Keunikan MGF yang memungkinkan kita menyimpulkan sebaran X langsung dari kesamaan bentuk MGF.</p>
  <details>
  <summary><h3>A. Pernyataan Teorema Keunikan MGF</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat agar dua peubah acak dengan MGF sama pasti memiliki fungsi distribusi kumulatif (CDF) yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan syarat selang terbuka (-h, h) di sekitar 0 dalam Teorema Keunikan MGF.</p>
  <h4>Poin bahasan</h4><p>Dua peubah X dan Y; kesamaan M_X(t) = M_Y(t) untuk semua t dalam (-h, h) dengan h &gt; 0; kesimpulan F_X(x) = F_Y(x) untuk semua x; bukan sekadar cocok di beberapa titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat h &gt; 0 sehingga M_X(t) = M_Y(t) &lt; inf untuk semua t dalam (-h, h), maka X dan Y memiliki sebaran yang sama (F_X(x) = F_Y(x) untuk semua x real) [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengidentifikasi sebaran: (1) periksa M_X(t) valid pada (-h, h); (2) cocokkan bentuk aljabarnya dengan tabel MGF baku; (3) nyatakan nama sebaran beserta parameternya berdasarkan Teorema Keunikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila dari perhitungan diperoleh M_Y(t) = (1 - 2t)^{-5} pada |t| &lt; 0,5, cocokkan dengan MGF chi^2(k) = (1 - 2t)^{-k/2}. Didapat k/2 = 5 sehingga k = 10; menurut Teorema Keunikan, Y ~ chi^2(10). Latihan: bila M_W(t) = e^{7(e^t - 1)} pada seluruh t real, identifikasi sebaran W (hasil: Poisson(7)).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian inversi analitik via fungsi karakteristik dan teorema Fourier berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sahnya seluruh kesimpulan pengenalan sebaran pada Bab 7C dan Bab 10 [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua sebaran sama hanya karena M_X(t) dan M_Y(t) bernilai sama pada satu atau dua nilai t.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa urutan momen yang sama saja tidak selalu unik</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan pembaca lewat contoh Lognormal (konstruksi Heyde) bahwa kesamaan semua momen E[X^n] belum menjamin keunikan tanpa eksistensi MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa syarat MGF berhingga pada (-h, h) jauh lebih kuat daripada sekadar semua momen sama.</p>
  <h4>Poin bahasan</h4><p>Kasus Lognormal; tidak adanya MGF membuat fungsi karakteristik tidak analitik di 0; peran kondisi cukup jari-jari konvergensi positif; contoh non-teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat pasangan peubah acak berbeda (contoh klasik Heyde berbasis Lognormal) yang memiliki seluruh momen E[X^n] identik untuk semua n ≥ 1, namun kedua peubah tidak memiliki MGF di sekitar 0 [S4, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman: bila menyimpulkan keunikan sebaran, selalu verifikasi apakah MGF eksis pada (-h, h) atau dukungannya terbatas [a, b].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ilustratif: untuk X ~ Lognormal(0, 1) dengan f(x) = (1/(x akar(2 pi))) exp(-(ln x)^2/2), modifikasi f_a(x) = f(x)[1 + a sin(2 pi ln x)] untuk |a| ≤ 1 tetap berupa PDF sah dan memiliki seluruh momen E[X^n] persis sama dengan X untuk setiap n ≥ 1, namun berbeda sebaran. Hal ini terjadi karena MGF Lognormal divergen untuk t &gt; 0. Latihan: apakah contoh serupa bisa terjadi pada distribusi Uniform(0, 1)? (Tidak, karena MGF Uniform eksis pada seluruh R).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian integral nol dari f(x) sin(2 pi ln x) x^n cukup disampaikan secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman tajam dari Bab 3E dan menghindari klaim palsu mengenai keunikan momen.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika dua sebaran punya mean, varians, skewness, dan kurtosis sama maka sebarannya pasti sama.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi keunikan untuk mengidentifikasi sebaran campuran diskrit terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kesamaan bentuk jumlah e^{tx} p_X(x) untuk langsung membaca PMF peubah diskrit dari MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung membaca titik dukungan dan peluang tiap nilai dari MGF berbentuk kombinasi linier eksponensial.</p>
  <h4>Poin bahasan</h4><p>Identifikasi p_k dari koefisien e^{t x_k}; kebebasan linier fungsi eksponensial e^{t x_1}, ..., e^{t x_m}; contoh pemecahan teka-teki sebaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena fungsi eksponensial dengan eksponen berbeda bebas linier, jika M_X(t) = jumlah_{k=1}^m p_k e^{t x_k} dengan x_k berbeda, maka satu-satunya sebaran X adalah P(X = x_k) = p_k [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) uraikan M_X(t) menjadi jumlah suku c_k e^{a_k t}; (2) tiap pangkat a_k adalah nilai yang mungkin bagi X; (3) tiap koefisien c_k adalah peluang P(X = a_k); (4) cek jumlah semua c_k = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui M_X(t) = (0,4 + 0,6 e^t)^2 = 0,16 + 0,48 e^t + 0,36 e^{2t}. Tanpa merujuk tabel Binomial, langsung terbaca P(X = 0) = 0,16; P(X = 1) = 0,48; dan P(X = 2) = 0,36. Latihan: tentukan PMF peubah Y dengan M_Y(t) = 0,25 e^{-2t} + 0,5 + 0,25 e^{3t} (hasil: P(Y=-2)=0,25; P(Y=0)=0,5; P(Y=3)=0,25).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pula untuk deret tak hingga konvergen seperti pada Poisson dan Geometrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik favorit pada soal latihan Bab 10 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira konstanta 0,5 pada MGF tidak mewakili titik X = 0, padahal 0,5 = 0,5 e^{0*t}.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi sebaran campuran (mixture) dari kombinasi cembung MGF</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika X diambil dari sebaran A dengan peluang w dan sebaran B dengan peluang 1 - w, maka M_X(t) = w M_A(t) + (1 - w) M_B(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali MGF campuran (mixture) dan membedakannya dari MGF penjumlahan dua peubah acak (konvolusi).</p>
  <h4>Poin bahasan</h4><p>Hukum ekspektasi total untuk MGF: E[e^{tX}] = E[E[e^{tX}|I]]; kombinasi cembung w M_A(t) + (1-w) M_B(t); contoh campuran dua Normal atau nol-terinflasi (zero-inflated).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X adalah campuran dengan bobot w dalam [0, 1] antara F_1 dan F_2, maka M_X(t) = w M_1(t) + (1 - w) M_2(t) pada irisan domain D_1 irisan D_2 [S3, Sec. 4.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan operator: (1) PENJUMLAHAN MGF (berbobot w, 1-w) -&gt; peubah CAMPURAN (memilih salah satu); (2) PERKALIAN MGF -&gt; peubah PENJUMLAHAN bebas (menjumlahkan keduanya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jumlah klaim X bernilai 0 dengan peluang 0,7 (tidak ada klaim) dan mengikuti Poisson(4) dengan peluang 0,3. Maka M_X(t) = 0,7 * 1 + 0,3 * e^{4(e^t - 1)}. Uji mean: M'_X(0) = 0,3 * 4 = 1,2. Latihan: tentukan MGF campuran 50% N(0,1) dan 50% N(4,1) (hasil: 0,5 e^{t^2/2} + 0,5 e^{4t + t^2/2}).</p>
  <h4>Batas Cakupan</h4><p>MGF campuran tidak sama dengan MGF dari N(2, 1) (campuran bisa bimodal).</p>
  <h4>Keterkaitan</h4><p>Sangat relevan untuk soal cerita klaim asuransi dengan banyak polis nol klaim pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara campuran (w M_1 + (1-w) M_2) dan kombinasi linier peubah acak (M_{w X_1 + (1-w) X_2}).</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan keunikan untuk membuktikan sifat distribusi ulang</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pembuktian struktur distribusi (misalnya kuadrat Normal baku bersebaran chi^2(1)) melalui MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi bahwa Z^2 untuk Z ~ N(0, 1) memiliki MGF (1 - 2t)^{-1/2}, sehingga pasti chi^2(1).</p>
  <h4>Poin bahasan</h4><p>Integral M_{Z^2}(t) = E[e^{t Z^2}]; substitusi u = z akar(1 - 2t); pencocokan dengan MGF chi^2(1); perluasan jumlah kuadrat n Normal baku menjadi chi^2(n).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Z ~ N(0, 1), M_{Z^2}(t) = (1 - 2t)^{-1/2} untuk t &lt; 1/2, yang identik dengan MGF chi^2(1). Jadi untuk Z_1, ..., Z_n i.i.d. N(0, 1), jumlah Z_i^2 ~ chi^2(n) [S1, Sec. 7.7; S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis integral M_{Z^2}(t) = (1/akar(2 pi)) integral e^{-(1-2t)z^2/2} dz; (2) ubah variabel agar menyerupai PDF Normal baku; (3) baca faktor Jacobian 1/akar(1-2t); (4) terapkan Teorema Keunikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila Z_1, Z_2, Z_3, Z_4 i.i.d. N(0, 1), maka W = Z_1^2 + Z_2^2 + Z_3^2 + Z_4^2 memiliki M_W(t) = [(1-2t)^{-1/2}]^4 = (1-2t)^{-2} untuk t &lt; 0,5. Jadi W ~ chi^2(4) dengan mean 4 dan varians 8. Latihan: tentukan MGF dari Y = 3 Z^2 (hasil: (1 - 6t)^{-1/2}, t &lt; 1/6).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bukti teorema Cochran untuk independensi rata-rata dan varians sampel.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan cantik antara transformasi kontinu (Buku 15) dan MGF (Buku 16) [S1, Sec. 7.7; S5, Sec. 2.3].</p>
  <h4>Kesalahan umum</h4><p>Mengira M_{Z^2}(t) = [M_Z(t)]^2 (padahal perkalian MGF hanya untuk penjumlahan peubah bebas).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kesinambungan fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat analitik kehalusan M_X(t) pada domain konvergensinya dan Teorema Kekontinuan MGF (konvergensi titik ke titik M_{X_n}(t) -&gt; M_X(t)).</p>
  <details>
  <summary><h3>A. Kekontinuan dan diferensiabilitas tak hingga M_X(t)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa MGF merupakan fungsi sangat halus (analitik C^{inf}) di seluruh titik interior domain konvergensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami hubungan antara kekonvergenan MGF pada (-h, h) dengan kehalusan grafik dan adanya semua turunan di 0.</p>
  <h4>Poin bahasan</h4><p>Domain konvergensi selalu berupa selang (cembung); sifat C^{inf} di interior; kecekungan ke atas (log-convexity) M''_X(t) ≥ 0; tidak pernah memiliki sudut atau lompatan di interior.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M_X(t) berhingga pada (a, b), maka M_X(t) terdiferensialkan tak hingga kali dan cembung di seluruh (a, b) [S2, Sec. 6.4; S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan bentuk kurva: grafik M_X(t) selalu positif, melewati (0, 1), dan melengkung ke atas (kecuali X konstan nol yang berupa garis datar y = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(1), M_X(t) = 1/(1-t) pada (-inf, 1). Di setiap titik t &lt; 1 fungsi ini mulus, M'(t) = (1-t)^{-2} &gt; 0, dan M''(t) = 2(1-t)^{-3} &gt; 0. Latihan: apakah fungsi f(t) = 1 + |t| bisa menjadi MGF? (Tidak, karena tidak terdiferensialkan di t = 0).</p>
  <h4>Batas Cakupan</h4><p>Bukti analitik kompleksitas holomorfik pada pita bidang kompleks di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memastikan kelancaran analisis limit di sekitar t = 0 pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira MGF boleh terputus atau membentuk sudut tajam di titik t = 0 seperti distribusi Laplace PDF.</p>
  </details>
  <details>
  <summary><h3>B. Konvergensi MGF dan konvergensi dalam distribusi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan Teorema Kekontinuan (Curtiss / Levy) versi MGF sebagai alat utama pembuktian limit sebaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan syarat konvergensi M_{X_n}(t) -&gt; M_X(t) untuk t dalam (-h, h) guna menyimpulkan X_n -&gt;_d X.</p>
  <h4>Poin bahasan</h4><p>Konvergensi dalam distribusi (F_{X_n}(x) -&gt; F_X(x) di titik kontinuitas); syarat M_{X_n}(t) -&gt; M_X(t) untuk semua t dalam (-h, h); sifat kecukupan limit seragam lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat h &gt; 0 sehingga M_{X_n}(t) eksis dan lim_{n -&gt; inf} M_{X_n}(t) = M_X(t) untuk semua t dalam (-h, h) (dengan M_X MGF yang valid), maka X_n konvergen dalam distribusi ke X [S2, Sec. 6.4; S4, Sec. 5.9].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bukti limit: (1) tuliskan M_{X_n}(t); (2) ambil limit n -&gt; inf dengan t tetap dalam (-h, h); (3) cocokkan limit tersebut dengan MGF baku M_X(t); (4) simpulkan konvergensi distribusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal X_n bernilai konstan 1/n dengan peluang 1. M_{X_n}(t) = e^{t/n} -&gt; e^0 = 1 untuk seluruh t real. Karena 1 adalah MGF peubah X = 0, maka X_n -&gt;_d 0. Latihan: tentukan limit distribusi Y_n jika M_{Y_n}(t) = (1 + 2t/n)^n (hasil: e^{2t}, yaitu konstan Y = 2).</p>
  <h4>Batas Cakupan</h4><p>Untuk kasus di mana MGF tidak eksis pada sebaran limit (misal Student-t ke Normal), teori fungsi karakteristik diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menjadi senjata utama Bab 17 untuk membuktikan hampiran Poisson dan Teorema Limit Pusat.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan konvergensi distribusi dari M_{X_n}(t) -&gt; M_X(t) hanya di t = 0 (selalu bernilai 1 untuk semua peubah!).</p>
  </details>
  <details>
  <summary><h3>C. Limit eksponensial (1 + a/n)^n dan derivasinya pada peluang</h3></summary>
  <p><strong>Catatan:</strong> Mengulas limit kalkulus e^a = lim (1 + a/n)^n beserta variasi suku galat o(1/n) yang muncul terus-menerus pada limit MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi limit MGF berbentuk [1 + c(t)/n + o(1/n)]^n menjadi e^{c(t)} tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku lim (1 + x/n)^n = e^x; bentuk umum dengan suku o(1/n); penggunaan ekspansi logaritma ln(1 + u) = u - u^2/2 + o(u^2); aplikasi pada limit Binomial dan CLT.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika lim_{n-&gt;inf} n * a_n = c, maka lim_{n-&gt;inf} (1 + a_n)^n = e^c [S1, Sec. 7.7; S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standar: (1) ambil ln dari M_{X_n}(t); (2) ekspansi deret Taylor hingga orde suku 1/n (atau 1/akar(n) untuk CLT); (3) hitung limit saat n -&gt; inf; (4) eksponensialkan kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M_n(t) = [1 + (e^t - 1)lambda / n]^n, langsung diperoleh limit e^{lambda(e^t - 1)}. Untuk M_n(t) = [1 + t^2/(2n) + c/n^{3/2}]^n, ln M_n(t) = n[t^2/(2n) + O(n^{-3/2})] = t^2/2 + O(n^{-1/2}) -&gt; t^2/2, sehingga limitnya e^{t^2/2}. Latihan: hitung lim (1 - 2t/n)^{-n/2} (hasil: e^t).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan galat laju konvergensi Berry-Esseen di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada subbab D (Binomial -&gt; Poisson) dan Bab 17 (CLT).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku orde 1/n di dalam pangkat n saat mengambil limit secara terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Bukti limit Binomial(n, lambda/n) menuju Poisson(lambda) via MGF</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hukum peristiwa jarang (law of rare events) dalam empat baris menggunakan Teorema Kekontinuan MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara rigorus bahwa Binomial(n, p_n) dengan n p_n -&gt; lambda konvergen dalam distribusi ke Poisson(lambda).</p>
  <h4>Poin bahasan</h4><p>Substitusi p = lambda/n ke MGF Binomial; penulisan ulang [1 + lambda(e^t - 1)/n]^n; evaluasi limit n -&gt; inf; pencocokan dengan MGF Poisson(lambda).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_n ~ Binomial(n, p_n) dengan n p_n -&gt; lambda &gt; 0 saat n -&gt; inf, maka M_{X_n}(t) = (1 + p_n(e^t - 1))^n -&gt; e^{lambda(e^t - 1)}, sehingga X_n -&gt;_d Poisson(lambda) [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis M_{X_n}(t) = (1 - p_n + p_n e^t)^n; (2) kelompokkan menjadi [1 + (n p_n)(e^t - 1)/n]^n; (3) gunakan n p_n -&gt; lambda sehingga limitnya e^{lambda(e^t - 1)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: untuk n = 100 dan p = 0,03 (lambda = 3), evaluasi di t = 0,5 memberi M_{Bin}(0,5) = (1 + 0,03*(e^{0,5}-1))^{100} = (1 + 0,0194616)^{100} ≈ 6,8728, sedangkan M_{Pois}(0,5) = e^{3*(e^{0,5}-1)} ≈ 6,9992 (galat relatif ≈ 1,8%). Saat n = 1000 dan p = 0,003, galat menyusut menjadi ≈ 0,19%. Latihan: berapa limit dari (1 + 0,5(e^t - 1)/n)^n saat n -&gt; inf? (hasil: MGF Poisson(0,5)).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan batas galat total variation (Le Cam) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 4 (MGF Diskrit) ke Bab 15 (aproksimasi klaim) dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil limit p_n -&gt; 0 terlebih dahulu menjadi 1^n = 1 alih-alih mempertahankan hasil kali n p_n -&gt; lambda.</p>
  </details>
  <details>
  <summary><h3>E. Limit sebaran Geometrik terstandardisasi menuju Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan limit peubah diskrit waktu tunggu Y_n = X_n / n menuju peubah kontinu Eksponensial(lambda) lewat MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa Geometrik(lambda/n) yang diskalakan dengan 1/n konvergen dalam distribusi ke Eksponensial(lambda).</p>
  <h4>Poin bahasan</h4><p>Substitusi p = lambda/n dan skala t -&gt; t/n pada MGF Geometrik; pemakaian limit (1 - p) e^{t/n} ≈ 1 + (t - lambda)/n; evaluasi limit n -&gt; inf menjadi lambda/(lambda - t).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_n ~ Geometrik(p_n) pada {1, 2, ...} dengan n p_n -&gt; lambda &gt; 0, maka M_{X_n / n}(t) -&gt; lambda / (lambda - t) untuk t &lt; lambda, sehingga X_n / n -&gt;_d Eksponensial(lambda) [S3, Sec. 4.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis M_{X_n/n}(t) = [p_n e^{t/n}] / [1 - (1 - p_n) e^{t/n}]; (2) kalikan pembilang dan penyebut dengan n; (3) pakai ekspansi e^{t/n} = 1 + t/n + O(1/n^2) lalu ambil limit n -&gt; inf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila peluang sukses per detik p = 0,02 (lambda = 2 per 100 detik), maka X/100 memiliki mean 0,5 (50 detik) yang sangat dekat dengan Eksponensial(2). Evaluasi di t = 0,5 memberi M_{Eks}(0,5) = 2/1,5 ≈ 1,3333. Latihan: tunjukkan apa yang terjadi bila p tetap (tidak menuju 0) saat n -&gt; inf (hasil: X_n/n -&gt; 0 dalam distribusi).</p>
  <h4>Batas Cakupan</h4><p>Limit serupa berlaku untuk Binomial Negatif menuju Gamma.</p>
  <h4>Keterkaitan</h4><p>Memberi bukti mulus hubungan waktu tunggu diskrit dan kontinu (Rumpun 02 &amp; 03).</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi domain limit pada t &lt; lambda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Fungsi pembangkit dan pengenalan sebaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah keterampilan detektif: diberikan suatu rumus MGF (hasil olahan aljabar atau simulasi teoritis), kenali sebaran beserta parameter eksaknya.</p>
  <details>
  <summary><h3>A. Strategi mencocokkan bentuk aljabar MGF ke keluarga baku</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur visual cepat berdasarkan bentuk fungsi (polinomial eksponensial, rasional, eksponensial rangkap, kuadrat di eksponen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan MGF ke keluarga diskrit atau kontinu hanya dengan melihat struktur aljabarnya.</p>
  <h4>Poin bahasan</h4><p>Polinomial dalam e^t -&gt; diskrit berhingga/Binomial; eksponensial dari e^t -&gt; Poisson; rasional pangkat negatif (1 - c t)^{-a} -&gt; Gamma/Chi-kuadrat/Eksponensial; exp(a t + b t^2) -&gt; Normal; rasional e^{at}/(1 - b^2 t^2) -&gt; Laplace.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencocokan pola MGF didasarkan pada Teorema Keunikan (Bab 8A) dengan membandingkan bentuk kanonik M_X(t) setelah disederhanakan [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta 4 pertanyaan: (1) apakah memuat e^t di dalam fungsi? Jika ya, kemungkinan diskrit; (2) apakah berbentuk exp(a t + b t^2)? Itu Normal; (3) apakah berbentuk (1 - c t)^{-k}? Itu keluarga Gamma/Chi-kuadrat; (4) apakah ada pembagian t di luar eksponensial? Itu Uniform kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M_X(t) = (1 - 3t)^{-4} untuk t &lt; 1/3. Bentuk (1 - c t)^{-a} dengan a = 4 dan skala c = 3 langsung dikenali sebagai Gamma(alpha = 4, skala theta = 3) atau Gamma(alpha = 4, laju beta = 1/3). Latihan: kenali M_Y(t) = e^{3(e^t - 1)} * e^{5(e^t - 1)} (hasil: Poisson(8)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada 10 sebaran baku yang sudah diturunkan pada Bab 4–5.</p>
  <h4>Keterkaitan</h4><p>Menyediakan kerangka kerja bagi soal pengenalan cepat di Bab 11, 13, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mencampur antara parameter skala (1 - c t)^{-a} dan parameter laju (b/(b - t))^a.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan parameter tersembunyi melalui penyederhanaan aljabar</h3></summary>
  <p><strong>Catatan:</strong> Melatih manipulasi seperti membagi pembilang-penyebut atau menyatukan konstanta agar MGF cocok persis dengan tabel baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengekstrak nilai parameter (mu, sigma^2, n, p, lambda, alpha, beta) setelah menormalisasi bentuk MGF.</p>
  <h4>Poin bahasan</h4><p>Menyamakan konstanta di depan (e^t - 1); mengubah (2/(2 - 3t))^5 menjadi (1 - 1,5t)^{-5}; menyederhanakan exp(a t + b t^2) menjadi sigma^2 = 2b; memfaktorkan koefisien polinomial Binomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik Normal mensyaratkan koefisien t^2 sama dengan sigma^2 / 2, sedangkan bentuk kanonik Gamma skala mensyaratkan suku konstan dalam kurung bernilai 1 [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek M_X(0) = 1 (jika belum, mungkin ada faktor pengali salah); (2) faktorkan konstanta agar sesuai format kanonik; (3) baca parameter satu per satu; (4) uji ulang dengan menghitung M'_X(0) dan M''_X(0) - [M'_X(0)]^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diberikan M_X(t) = (5 / (5 - 2t))^3. Bagi pembilang dan penyebut dengan 5 sehingga menjadi (1 - (2/5)t)^{-3} = (1 - 0,4t)^{-3}. Terbaca alpha = 3, skala theta = 0,4 (atau laju beta = 2,5). Cek mean: alpha*theta = 1,2. Latihan: tentukan mu dan sigma dari M_Z(t) = e^{-4t + 4,5t^2} (hasil: mu = -4, sigma^2 = 9, sigma = 3).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi parameter dari data empiris (masuk ranah Statistika).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada soal identifikasi distribusi di Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Membaca sigma = akar(4,5) dari e^{-4t + 4,5t^2} karena lupa mengalikan koefisien t^2 dengan 2.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali sebaran yang sudah digeser atau diskalakan</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi faktor e^{bt} di depan MGF baku sebagai indikasi peubah acak hasil pergeseran Y = X + b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan faktor pergeseran e^{bt} terlebih dahulu lalu mengenali distribusi peubah dasar X.</p>
  <h4>Poin bahasan</h4><p>Pemisahan faktor e^{bt}; contoh Exponential tergeser (shifted exponential); contoh Binomial bergeser Y = 2X + 1; pengenalan X dari M_Y(t) e^{-bt}.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M_Y(t) = e^{bt} M_0(t) dengan M_0(t) suatu MGF baku, maka Y = X_0 + b di mana X_0 mengikuti sebaran milik M_0 [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jika ada faktor e^{bt} berdiri sendiri di luar struktur kanonik, pisahkan terlebih dahulu; (2) kenali sisa M_0(t) sebagai sebaran X_0; (3) nyatakan Y = X_0 + b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M_Y(t) = e^{3t} / (1 - 2t) untuk t &lt; 0,5. Pisahkan e^{3t}; sisa 1/(1-2t) adalah Eksponensial(laju 0,5). Maka Y = 3 + X dengan X ~ Eksponensial(0,5), sehingga dukungannya mulai dari 3 (bukan 0) dan E[Y] = 3 + 2 = 5. Latihan: identifikasi sebaran W dari M_W(t) = e^{2t} (0,5 + 0,5 e^{3t})^4 (hasil: W = 2 + 3X dengan X ~ Binomial(4; 0,5)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pula untuk pengenalan sebaran dengan dukungan negatif via faktor e^{-bt}.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah baca dukungan sebaran saat menyelesaikan masalah praktis di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor e^{3t} dan tetap menganggap dukungan Y mulai dari 0.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali penjumlahan dua sebaran berbeda jenis (dekomposisi)</h3></summary>
  <p><strong>Catatan:</strong> Memfaktorkan MGF gabungan menjadi perkalian dua atau lebih MGF baku untuk menguraikan struktur penjumlahan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendekomposisi M_S(t) = M_A(t) M_B(t) menjadi interpretasi S = X + Y bebas.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran ekspresi e^{a t + b t^2} * e^{c(e^t - 1)}; identifikasi komponen diskrit vs kontinu; penafsiran fisik seperti waktu layanan + waktu tunggu; pengenalan dua Normal atau Poisson + Binomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M_S(t) dapat difaktorkan menjadi M_1(t) M_2(t) di mana keduanya MGF sah, maka secara distribusi S =_d X_1 + X_2 dengan X_1, X_2 saling bebas [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kelompokkan suku-suku eksponen sejenis (kuadratik, e^t, rasional); (2) pastikan tiap faktor memenuhi M_i(0) = 1; (3) kenali sebaran masing-masing faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M_S(t) = e^{2t + 0,5t^2} * (0,4 + 0,6 e^t)^5. Faktor pertama adalah X ~ N(2, 1) dan faktor kedua adalah Y ~ Binomial(5; 0,6), sehingga S bersebaran seperti jumlah bebas X + Y dengan E[S] = 2 + 3 = 5 dan Var(S) = 1 + 1,2 = 2,2. Latihan: dekomposisi M_T(t) = (1/(1-t)) * (1/(1-2t)) (hasil: jumlah bebas Eksponensial(1) dan Eksponensial(0,5)).</p>
  <h4>Batas Cakupan</h4><p>Dekomposisi Cramér (bila jumlah Normal maka tiap suku Normal) hanya disebutkan sebagai catatan teoritis.</p>
  <h4>Keterkaitan</h4><p>Penting untuk memodelkan total klaim dan total galat pada Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyatukan dua faktor berbeda jenis ke satu nama sebaran tunggal padahal memang sebaran campuran jumlah.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi yang mirip MGF tetapi bukan MGF yang valid</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan membedakan fungsi yang melanggar syarat dasar MGF (misal M(0) ≠ 1, cekung ke bawah, atau negatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak fungsi palsu sebagai MGF dan menyebutkan alasan matematis spesifiknya.</p>
  <h4>Poin bahasan</h4><p>Uji M(0) = 1; uji M(t) &gt; 0; uji M''(t) ≥ 0 (log-convexity); uji Var(X) = M''(0) - [M'(0)]^2 ≥ 0; contoh cos(t) dan e^{-t^2}.</p>
  <h4>Definisi &amp; notasi</h4><p>MGF selalu positif, bernilai 1 di t = 0, dan memenuhi syarat ketaksamaan Cauchy-Schwarz [M_X(t)]^2 ≤ M_X(2t) serta Var(X) ≥ 0 [S2, Sec. 6.4; S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji tolak: jika salah satu dari (1) M(0) = 1, (2) M(t) &gt; 0, (3) M''(0) ≥ [M'(0)]^2, atau (4) M(t) ≥ e^{t M'(0)} (Jensen) gagal, fungsi tersebut pasti bukan MGF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi f(t) = e^{-t^2/2} memenuhi f(0) = 1 dan f(t) &gt; 0, tetapi f''(0) = -1 &lt; 0 (sehingga variansnya akan negatif). Itu adalah fungsi karakteristik Normal baku phi_Z(t), bukan MGF! Contoh lain: f(t) = cos(t) tidak mungkin MGF karena bernilai negatif di t = pi dan f''(0) = -1. Latihan: apakah g(t) = 1 + t + 0,4 t^2 mungkin MGF? (Tidak, karena Var = 0,8 - 1 = -0,2 &lt; 0).</p>
  <h4>Batas Cakupan</h4><p>Kriteria perlu-dan-cukup Bernstein untuk MGF positif tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melindungi pembaca dari kesalahan konseptual yang diuji pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara fungsi karakteristik e^{-t^2/2} dan MGF Normal baku e^{+t^2/2}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan referensi ringkas terpadu seluruh MGF baku, CGF, domain konvergensi, mean, dan varians sebagai pegangan cepat saat mengerjakan Bab 13–18.</p>
  <details>
  <summary><h3>A. Tabel MGF sebaran diskrit utama</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus MGF, domain konvergensi, mean, dan varians untuk Bernoulli, Binomial, Geometrik, Binomial Negatif, Poisson, dan Diskrit Uniform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melihat dan membandingkan seluruh rumus MGF diskrit dalam satu tabel terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Kolom: Nama Sebaran &amp; Dukungan; M_X(t); Domain t; E[X]; Var(X); konvensi eksplisit Geometrik dan Binomial Negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh entri tabel dirangkum dari penurunan Bab 4 dan sesuai dengan referensi buku teks standar [S1, Sec. 7.7; S2, Sec. 6.4; S5, Appendix].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel ini sebagai lembar contekan legal saat menyusun bukti penjumlahan atau menjawab soal cerita Bab 15.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pembacaan: Poisson(lambda) | M(t) = exp(lambda(e^t - 1)) | t real | E=lambda | Var=lambda. Binomial(n,p) | M(t) = (1-p+pe^t)^n | t real | E=np | Var=np(1-p). Geometrik(p) pada {1,2,...} | M(t) = pe^t/(1-(1-p)e^t) | t &lt; -ln(1-p) | E=1/p | Var=(1-p)/p^2. Latihan: cek nilai M_X(0) untuk keempat entri tersebut (semua bernilai 1).</p>
  <h4>Batas Cakupan</h4><p>Tabel hanya memuat sebaran diskrit univariat standar; distribusi multivariat Multinomial dirujuk sebagai catatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi latihan diskrit Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membaca kolom Geometrik {0, 1, ...} saat soal mendefinisikan banyak percobaan sampai sukses pertama.</p>
  </details>
  <details>
  <summary><h3>B. Tabel MGF sebaran kontinu utama</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus MGF, domain konvergensi, mean, dan varians untuk Uniform, Eksponensial, Gamma (laju &amp; skala), Chi-kuadrat, Normal, dan Laplace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan parameter laju versus skala secara langsung dalam tabel kontinu.</p>
  <h4>Poin bahasan</h4><p>Uniform(a,b); Eksponensial(lambda); Gamma(alpha, beta laju); Gamma(alpha, theta skala); Chi-kuadrat(k); Normal(mu, sigma^2); Laplace(mu, b).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh entri tabel dirangkum dari penurunan Bab 5 dengan konvensi parameter ditandai jelas [S1, Sec. 7.7; S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: setiap kali mengambil baris Gamma dari tabel, baca dulu apakah parameter kedua berupa laju atau skala sebelum substitusi angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pembacaan: Normal(mu, sigma^2) | exp(mu t + 0,5 sigma^2 t^2) | t real | E=mu | Var=sigma^2. Eksponensial(lambda) | lambda/(lambda-t) | t &lt; lambda | E=1/lambda | Var=1/lambda^2. Chi-kuadrat(k) | (1-2t)^{-k/2} | t &lt; 0,5 | E=k | Var=2k. Laplace(mu,b) | e^{mu t}/(1-b^2 t^2) | |t| &lt; 1/b | E=mu | Var=2b^2. Latihan: verifikasi bahwa Gamma(k/2, skala=2) memberi baris Chi-kuadrat(k) (benar).</p>
  <h4>Batas Cakupan</h4><p>Distribusi Beta, Weibull, dan Lognormal tidak memiliki rumus aljabar tertutup/berhingga sehingga dicatat terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi latihan kontinu Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai simpangan baku sigma ke tempat varians sigma^2 pada baris Normal.</p>
  </details>
  <details>
  <summary><h3>C. Tabel sifat operasional MGF dan CGF</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar sifat aljabar MGF dan CGF berdampingan: linier, pergeseran, skala, jumlah bebas, rata-rata sampel, selisih, dan campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan secara langsung mengapa CGF lebih sederhana untuk operasi penjumlahan bebas.</p>
  <h4>Poin bahasan</h4><p>Baris: Y=aX+b; Y=X+b; Y=aX; S=X+Y bebas; S_n i.i.d.; X-bar i.i.d.; D=X-Y bebas; Campuran w F_1+(1-w)F_2.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat operasional: M_{aX+b}(t) = e^{bt} M_X(at) dan K_{aX+b}(t) = bt + K_X(at); untuk X, Y bebas, M_{X+Y}(t) = M_X(t) M_Y(t) dan K_{X+Y}(t) = K_X(t) + K_Y(t) [S2, Sec. 6.4; S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari momen penjumlahan banyak peubah bebas, konversikan seluruh faktor ke K_X(t) = ln M_X(t) agar perkalian berubah menjadi penjumlahan biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk S_n = sum X_i i.i.d., M_{S_n}(t) = [M_X(t)]^n sedangkan K_{S_n}(t) = n K_X(t). Untuk rata-rata sampel, M_{X-bar}(t) = [M_X(t/n)]^n sedangkan K_{X-bar}(t) = n K_X(t/n). Latihan: tuliskan rumus CGF untuk selisih bebas X - Y (hasil: K_X(t) + K_Y(-t)).</p>
  <h4>Batas Cakupan</h4><p>Campuran tidak memiliki penyederhanaan logaritma sederhana karena berupa jumlah, bukan hasil kali.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6–7 ke pengerjaan cepat Bab 15–17.</p>
  <h4>Kesalahan umum</h4><p>Menulis K_{X+Y}(t) = K_X(t) * K_Y(t) karena terbawa kebiasaan perkalian MGF.</p>
  </details>
  <details>
  <summary><h3>D. Tabel kumulan, skewness, dan excess kurtosis sebaran klasik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus kemiringan (gamma_1) dan kurtosis berlebih (gamma_2) dari turunan CGF untuk perbandingan bentuk ekor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan ketebalan ekor sebaran secara kuantitatif saat menilai kualitas pendekatan Normal.</p>
  <h4>Poin bahasan</h4><p>Normal: (0, 0); Poisson(lambda): (1/akar(lambda), 1/lambda); Eksponensial(lambda): (2, 6); Gamma(alpha, beta): (2/akar(alpha), 6/alpha); Chi-kuadrat(k): (akar(8/k), 12/k); Laplace: (0, 3); Uniform: (0, -1,2).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus umum: gamma_1 = K'''(0) / [K''(0)]^{3/2} dan gamma_2 = K^{(4)}(0) / [K''(0)]^2 [S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda kurtosis berlebih: γ_2 &gt; 0 berarti ekor lebih berat dari Normal (leptokurtik); γ_2 &lt; 0 berarti ekor lebih ringan/mendatar (platikurtik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Poisson(100), skewness = 1/10 = 0,10 dan excess kurtosis = 1/100 = 0,01 , keduanya sudah sangat dekat dengan (0, 0) milik Normal. Sebaliknya, Eksponensial selalu memiliki skewness 2 dan excess kurtosis 6 berapa pun lambdanya. Latihan: berapa alpha minimum agar skewness Gamma(alpha, beta) ≤ 0,5? (hasil: alpha ≥ 16).</p>
  <h4>Batas Cakupan</h4><p>Skema perbandingan ini hanya memakai dua metrik bentuk pertama (momen orde 3 dan 4).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 16 (menaksir sebaran jumlah) dan Bab 17 (syarat kecepatan konvergensi CLT).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kurtosis murni (3 untuk Normal) alih-alih excess kurtosis (0 untuk Normal) secara tak konsisten.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa konversi dan pemakaian tabel tanpa galat</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan 5 langkah singkat agar pembaca tidak salah mengambil baris atau parameter dari tabel rangkuman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencegah kesalahan konvensi pada soal ujian atau pemodelan produksi buku.</p>
  <h4>Poin bahasan</h4><p>Cek jenis peubah (diskrit vs kontinu); cek batas bawah dukungan (0 vs 1 untuk Geometrik); cek laju vs skala (Eksponensial/Gamma); cek varians vs simpangan baku (Normal); cek domain irisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Validitas penggunaan tabel selalu diakhiri dengan uji M(0) = 1 dan uji E[X] = M'(0) [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: (1) pastikan diskrit atau kontinu; (2) pastikan dukungan awal; (3) pastikan parameter laju/skala; (4) pastikan sigma vs sigma^2; (5) hitung irisan domain t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal menyebut waktu antar kedatangan rata-rata 4 menit (mean = 4). Parameter laju lambda = 1/4 = 0,25 per menit. Dari tabel laju, M_X(t) = 0,25/(0,25 - t) = 1/(1 - 4t) untuk t &lt; 0,25. Salah memasukkan 4 sebagai laju akan membuat M_X(t) = 4/(4-t) dengan mean 0,25 menit (16 kali lebih kecil!). Latihan: bila Var(X) = 25 pada Normal(0, 25), berapa koefisien t^2 pada M_X(t)? (hasil: 12,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman skrip; fokus pada ketepatan simbolik.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional sebelum masuk ke audit kesalahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalin rumus dari tabel tanpa mencocokkan definisi parameternya dengan soal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis 5 kelompok jebakan tersering dalam penggunaan MGF lengkap dengan contoh salah, perbaikan, dan cara mendeteksinya.</p>
  <details>
  <summary><h3>A. Mengabaikan domain konvergensi dan syarat eksistensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak fatal dari lupa menuliskan domain t atau memperlakukan MGF tak eksis seolah ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki penyelesaian soal yang salah akibat mengabaikan selang konvergensi (-h, h).</p>
  <h4>Poin bahasan</h4><p>Rumus lambda/(lambda - t) yang divergen untuk t ≥ lambda; batas atas t &lt; -ln q pada Geometrik; domain irisan pada jumlah bebas; pembalikan tanda domain saat skala negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua fungsi rasional yang identik pada suatu subselang belum tentu valid sebagai MGF jika titik t = 0 tidak berada di interior domain konvergensi [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perbaikan: setiap kali menuliskan M_X(t), wajib menambahkan koma dan syarat domainnya (misalnya 'untuk t &lt; lambda').</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: M_X(t) = 1/(1 - t) untuk Eksponensial(1) lalu menghitung M_X(2) = -1. Perbaikan: t = 2 berada di luar domain t &lt; 1, sehingga M_X(2) sebenarnya = +inf (bukan -1, karena MGF tidak pernah negatif!). Latihan: temukan galat jika seseorang menyatakan M_{X+Y}(t) valid pada t &lt; 5 untuk X ~ Eks(2) dan Y ~ Eks(5) bebas (seharusnya t &lt; 2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan praktis kalkulus domain.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan yang dibahas sejak Bab 1C dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi rumus MGF di luar domain konvergensinya dan menerima hasil negatif.</p>
  </details>
  <details>
  <summary><h3>B. Galat faktor n! dan substitusi t = 0 terlalu dini</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kebingungan umum antara mengambil turunan M^{(n)}_X(0) dan membaca koefisien deret Maclaurin c_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan E[X^n] = M^{(n)}_X(0) dari E[X^n] = n! * c_n secara akurat.</p>
  <h4>Poin bahasan</h4><p>Mengalikan turunan dengan n! (berlebihan); lupa mengalikan koefisien Maclaurin c_n dengan n! (kurang); memasukkan t = 0 di tengah penurunan produk/rantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam deret Maclaurin M_X(t) = sum c_n t^n, berlaku c_n = M^{(n)}_X(0) / n! = E[X^n] / n!, sehingga E[X^n] = M^{(n)}_X(0) = n! * c_n [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara ingat: bila Anda MENURUNKAN, pangkat n! sudah turun otomatis dari aturan pangkat d^n(t^n)/dt^n = n!, jadi TIDAK perlu dikali n! lagi. Bila Anda MEMBACA koefisien deret, Anda WAJIB mengalikan dengan n!.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: dari M_Z(t) = 1 + t^2/2 + t^4/8 + ..., siswa menulis E[Z^4] = 1/8. Perbaikan: 1/8 adalah koefisien c_4, jadi E[Z^4] = 4! * (1/8) = 24/8 = 3. Sebaliknya, jika siswa menurunkan 4 kali hingga mendapat 3, jangan dikali 24 lagi! Latihan: dari M(t) = 1 + 2t + 3t^2 + ..., hitung E[X] dan E[X^2] (hasil: 2 dan 6).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada momen mentah; momen pusat tetap memerlukan koreksi pergeseran mu.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan galat paling sering pada Bab 3 dan latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai koefisien t^2 langsung sebagai E[X^2] tanpa mengalikan 2!.</p>
  </details>
  <details>
  <summary><h3>C. Mengalikan MGF peubah yang tidak saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya menerapkan M_{X+Y}(t) = M_X(t) M_Y(t) pada kasus berkorelasi atau tidak bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendeteksi asumsi kebebasan yang hilang pada contoh penjumlahan, pengulangan peubah, atau pengambilan tanpa pengembalian.</p>
  <h4>Poin bahasan</h4><p>Kasus Y = X menghasilkan 2X (harus M_X(2t), bukan M_X(t)^2); kasus pengambilan tanpa pengembalian; kasus dua peubah tidak berkorelasi tetapi tidak bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas M_{X+Y}(t) = M_X(t) M_Y(t) menuntut independensi penuh (atau faktorisasi khusus), bukan sekadar Cov(X, Y) = 0 [S4, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji: sebelum mengalikan MGF, tuliskan secara eksplisit 'karena X dan Y saling bebas'. Jika tidak bisa dibenarkan, gunakan MGF bersama atau metode CDF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: untuk X ~ N(0, 1), menghitung M_{2X}(t) = M_{X+X}(t) = [M_X(t)]^2 = e^{t^2} (varians 2). Perbaikan: X tidak bebas dari dirinya sendiri; gunakan sifat skala M_{2X}(t) = M_X(2t) = e^{2t^2} (varians 4). Latihan: mengapa M_{X+Y}(t) untuk dua kartu berturut-turut tanpa pengembalian tidak bisa memakai perkalian? (Karena hasil kartu kedua bergantung pada kartu pertama).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus khusus peubah bergantung dengan MGF tetap terfaktorisasi (eksotik).</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali pelajaran dari Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengira M_{X+X}(t) sama dengan M_{X_1+X_2}(t) untuk dua salinan bebas X_1, X_2.</p>
  </details>
  <details>
  <summary><h3>D. Salah menempatkan konstanta pada transformasi linier Y = aX + b</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kesalahan menempatkan b di dalam argumen MGF atau lupa mengalikan a pada t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membetulkan rumus transformasi linier dan memverifikasinya memakai E[aX + b] = a E[X] + b dan Var(aX + b) = a^2 Var(X).</p>
  <h4>Poin bahasan</h4><p>Salah: M_{aX+b}(t) = b + M_X(at); salah: M_{aX+b}(t) = M_X(at + b); salah: M_{aX+b}(t) = a e^{bt} M_X(t); benar: e^{bt} M_X(at).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tepat satu-satunya: M_{aX+b}(t) = E[e^{t(aX+b)}] = E[e^{bt} e^{(at)X}] = e^{bt} M_X(at) [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat di t = 0: M_Y(0) = e^0 M_X(0) = 1. Jika Anda keliru menulis b + M_X(at), maka di t = 0 nilainya b + 1 ≠ 1 sehingga langsung ketahuan salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: untuk Y = 3X + 2 dengan X ~ Poisson(4), siswa menulis M_Y(t) = e^{2t} e^{12(e^t - 1)}. Perbaikan: argumen di dalam e^t juga harus diganti t -&gt; 3t, sehingga benar menjadi M_Y(t) = e^{2t} e^{4(e^{3t} - 1)}. Uji mean: 2 + 4*3 = 14 = 3*4 + 2 (cocok!). Latihan: betulkan M_{2X-5}(t) yang ditulis 2 e^{-5t} M_X(t) (hasil: e^{-5t} M_X(2t)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada transformasi satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali teknik Bab 6 sebelum latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan MGF dengan konstanta a di luar fungsi alih-alih di dalam argumen t.</p>
  </details>
  <details>
  <summary><h3>E. Tertukar antara MGF, PGF, dan fungsi karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesalahan substitusi s = t atau lupa faktor bilangan imajiner i saat berpindah antara tiga fungsi pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ketiga rumus fungsi pembangkit secara tegas dan mengonversi antar ketiganya tanpa galat.</p>
  <h4>Poin bahasan</h4><p>PGF G_X(s) = E[s^X]; MGF M_X(t) = E[e^{tX}]; CF phi_X(t) = E[e^{itX}]; tanda negatif di eksponen CF Normal e^{-t^2/2} vs positif di MGF Normal e^{+t^2/2}.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan tepat: M_X(t) = G_X(e^t) untuk peubah bulat tak-negatif, dan secara formal phi_X(t) = M_X(it) bila MGF ada [S4, Sec. 5.1, 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan cepat: untuk Normal baku, M''_Z(0) = +1 (tanda + pada e^{+t^2/2}), sedangkan phi''_Z(0) = -1 (tanda - pada e^{-t^2/2}, karena i^2 = -1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: siswa menemukan rumus e^{lambda(t - 1)} lalu menyebutnya MGF Poisson. Perbaikan: itu adalah PGF G_X(t) milik Poisson! MGF-nya diperoleh dengan mengganti t -&gt; e^t, menjadi e^{lambda(e^t - 1)}. Latihan: jika G_X(s) = (0,3 + 0,7 s)^3, tuliskan M_X(t) (hasil: (0,3 + 0,7 e^t)^3).</p>
  <h4>Batas Cakupan</h4><p>Analisis bilangan kompleks lanjutan untuk inversi CF berada di luar buku.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh potensi kebingungan terminologi antar buku teks.</p>
  <h4>Kesalahan umum</h4><p>Menulis M_Z(t) = e^{-t^2/2} untuk Normal baku karena tertukar dengan PDF atau fungsi karakteristik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan fungsi pembangkit diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi 5 kelompok latihan terhitung bertahap untuk menguasai MGF sebaran diskrit dari dasar hingga penjumlahan dan pengenalan sebaran.</p>
  <details>
  <summary><h3>A. Latihan menentukan MGF dari tabel PMF berhingga</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan langsung MGF, perhitungan momen mentah, dan pembacaan balik PMF dari ekspansi eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengerjakan soal MGF tabel diskrit bolak-balik secara lancar tanpa kesalahan hitung.</p>
  <h4>Poin bahasan</h4><p>Konstruksi sum p_k e^{t x_k}; uji M(0) = 1; turunan pertama dan kedua; baca balik nilai X dan peluang dari MGF yang diberikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk PMF berhingga {(x_k, p_k)}, M_X(t) = sum_k p_k e^{t x_k} dengan seluruh momen dijamin berhingga pada seluruh t real [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan secara urut: (1) tulis M_X(t); (2) hitung E[X] dan E[X^2] lewat turunan; (3) verifikasi hasilnya memakai rumus definisi sigma x_k p_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: P(X = -1) = 0,2; P(X = 0) = 0,3; P(X = 2) = 0,5. Diperoleh M_X(t) = 0,2 e^{-t} + 0,3 + 0,5 e^{2t}. Turunan: M'_X(0) = -0,2 + 1,0 = 0,8; M''_X(0) = 0,2 + 2,0 = 2,2; sehingga Var(X) = 2,2 - 0,64 = 1,56. Verifikasi langsung: E[X] = 0,8 dan E[X^2] = 0,2(1) + 0,5(4) = 2,2 (cocok!). Latihan: bila M_Y(t) = (0,6 + 0,4 e^t)^3, hitung P(Y = 2) (hasil: C(3,2)*(0,4)^2*(0,6) = 0,288).</p>
  <h4>Batas Cakupan</h4><p>Soal dibatasi hingga 5 titik nilai diskrit.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1, 2A, 3A, dan 8C secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan konstanta 0,3 (suku X = 0) atau keliru memangkatkan tanda negatif pada turunan kedua.</p>
  </details>
  <details>
  <summary><h3>B. Latihan momen Binomial dan Geometrik via MGF dan CGF</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi perhitungan mean, varians, dan momen ketiga melalui MGF langsung versus CGF K_X(t) = ln M_X(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan tiga momen pertama Binomial(n, p) dan Geometrik(p) dengan akurat.</p>
  <h4>Poin bahasan</h4><p>Binomial(8; 0,25); Geometrik(0,4) pada dukungan {1, 2, ...}; perbandingan langkah M''_X(0) vs K''_X(0); perhitungan skewness.</p>
  <h4>Definisi &amp; notasi</h4><p>CGF K_X(t) = ln M_X(t) memenuhi K'(0) = E[X], K''(0) = Var(X), dan K'''(0) = E[(X - mu)^3] [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan memakai CGF dulu agar cepat, lalu periksa silang dengan rumus klasik np, npq, 1/p, dan q/p^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: X ~ Binomial(8; 0,25), K_X(t) = 8 ln(0,75 + 0,25 e^t). Maka K'_X(0) = 8*(0,25) = 2; K''_X(0) = 8*(0,25)*(0,75) = 1,5; K'''_X(0) = 8*(0,25)*(0,75)*(0,5) = 0,75. Jadi skewness = 0,75 / (1,5)^{3/2} ≈ 0,4082. Latihan: hitung E[X] dan Var(X) untuk Geometrik(0,4) dukungan {0, 1, ...} via CGF K_X(t) = ln(0,4) - ln(1 - 0,6 e^t) (hasil: E=1,5; Var=3,75).</p>
  <h4>Batas Cakupan</h4><p>Hitung sampai momen ketiga pusat saja.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3B–C dan Bab 4A–B.</p>
  <h4>Kesalahan umum</h4><p>Mengira skewness Binomial(8; 0,25) bernilai 0.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Poisson dan sifat penjumlahan bebas</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah jumlah peubah Poisson bebas, transformasi linier, dan probabilitas dari sebaran hasil identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan MGF untuk membuktikan sebaran jumlah Poisson lalu menghitung peluang akhirnya.</p>
  <h4>Poin bahasan</h4><p>Tiga peubah Poisson bebas X_1(2), X_2(3), X_3(1); kombinasi linier Y = 2 X_1 + 5; identifikasi sebaran S = X_1 + X_2 + X_3; perhitungan P(S = 0) dan P(S ≤ 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_i ~ Poisson(lambda_i) bebas, maka sum X_i ~ Poisson(sum lambda_i) dengan M_S(t) = exp((sum lambda_i)(e^t - 1)) [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kalikan ketiga MGF; (2) cocokkan dengan tabel Poisson; (3) gunakan PMF Poisson(6) untuk menghitung peluang.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: S = X_1 + X_2 + X_3 dengan lambda masing-masing 2, 3, dan 1 saling bebas. Maka M_S(t) = e^{2(e^t-1)} e^{3(e^t-1)} e^{1(e^t-1)} = e^{6(e^t-1)}, sehingga S ~ Poisson(6). Peluang P(S = 0) = e^{-6} ≈ 0,002479 dan P(S ≤ 1) = 7 e^{-6} ≈ 0,01735. Latihan: tentukan MGF dan varians dari Y = 2 X_1 + 5 (hasil: e^{5t + 2(e^{2t}-1)}, Var(Y) = 8).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji hipotesis dua rata-rata Poisson.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 4C, 6A, dan 7C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan koefisien 2 pada Var(2 X_1 + 5) sehingga menulis 4 alih-alih 8.</p>
  </details>
  <details>
  <summary><h3>D. Latihan transformasi linier dan selisih diskrit</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan MGF, mean, dan varians untuk Y = aX + b serta D = X - Y pada peubah diskrit bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani pangkat negatif e^{-t} dan mengekstrak peluang dari sebaran selisih sederhana.</p>
  <h4>Poin bahasan</h4><p>D = X - Y untuk dua peubah Bernoulli/Binomial kecil; penyesuaian tanda pada domain Geometrik; pengecekan M_D(0) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X, Y bebas, M_{X-Y}(t) = M_X(t) M_Y(-t) pada irisan domain t dalam D_X dan -t dalam D_Y [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis M_X(t) dan M_Y(-t); (2) kalikan dan ekspansi suku-suku e^{kt}; (3) baca peluang tiap nilai selisih k.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: X ~ Bernoulli(0,6) dan Y ~ Bernoulli(0,3) bebas. M_{X-Y}(t) = (0,4 + 0,6 e^t)(0,7 + 0,3 e^{-t}) = 0,12 e^{-t} + 0,46 + 0,42 e^t. Langsung terbaca P(D = -1) = 0,12; P(D = 0) = 0,46; P(D = 1) = 0,42. Mean E[D] = 0,42 - 0,12 = 0,30 = 0,6 - 0,3; Var(D) = 0,45 = 0,24 + 0,21 (cocok!). Latihan: tentukan M_{X-Y}(t) bila X ~ Binomial(2; 0,5) dan Y ~ Binomial(2; 0,5) bebas (hasil: 0,0625 e^{-2t} + 0,25 e^{-t} + 0,375 + 0,25 e^t + 0,0625 e^{2t}).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada selisih diskrit berhingga agar hasil ekspansi mudah diperiksa.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman Bab 6C, 7D, dan 8C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan P(D = 0) = 0 hanya karena mean berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Latihan campuran (mixture) dan identifikasi MGF diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan membedakan MGF campuran w M_1 + (1-w) M_2 dari MGF penjumlahan M_1 M_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi struktur campuran dan menghitung mean serta variansnya dengan benar.</p>
  <h4>Poin bahasan</h4><p>Zero-inflated Poisson; campuran dua Binomial; penggunaan rumus E[X^2] - (E[X])^2 pada campuran; perbandingan dengan hukum varians total.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk campuran X dari F_1 (bobot w) dan F_2 (bobot 1 - w), M_X(t) = w M_1(t) + (1 - w) M_2(t) [S3, Sec. 4.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E[X] = w M'_1(0) + (1-w) M'_2(0) dan E[X^2] = w M''_1(0) + (1-w) M''_2(0), lalu Var(X) = E[X^2] - (E[X])^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: suatu polis bernilai 0 dengan peluang 0,6 dan mengikuti Poisson(3) dengan peluang 0,4. Maka M_X(t) = 0,6 + 0,4 e^{3(e^t - 1)}. Didapat E[X] = 0,4*3 = 1,2 dan E[X^2] = 0,4*(3 + 9) = 4,8. Sehingga Var(X) = 4,8 - 1,44 = 3,36 (lebih besar dari mean 1,2 -&gt; overdispersi!). Latihan: hitung P(X = 0) dari sebaran tersebut (hasil: 0,6 + 0,4 e^{-3} ≈ 0,6199).</p>
  <h4>Batas Cakupan</h4><p>Model regresi zero-inflated masuk ke ranah Statistika Lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca langsung untuk soal cerita klaim pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung varians campuran sebagai 0,4 * Var(Poisson(3)) = 1,2 dan lupa komponen varians antar-kelompok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan fungsi pembangkit kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi 5 kelompok latihan terhitung bertahap untuk menguasai MGF sebaran kontinu: Uniform, Eksponensial, Gamma, Chi-kuadrat, Normal, dan Laplace.</p>
  <details>
  <summary><h3>A. Latihan integrasi langsung MGF kontinu non-baku</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan MGF dari PDF polinomial atau segitiga sepotong-sepotong beserta uji validitas di t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan M_X(t) PDF kontinu baru, menghitung limit t -&gt; 0, dan memverifikasi mean.</p>
  <h4>Poin bahasan</h4><p>PDF f_X(x) = 2x pada (0, 1); integrasi parsial u = 2x, dv = e^{tx} dx; definisi M_X(0) = 1; uji limit L'Hopital dua kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan integrasi parsial, integral_0^1 2x e^{tx} dx = 2[(t - 1)e^t + 1] / t^2 untuk t ≠ 0, dan M_X(0) = 1 [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi hasil dengan deret Taylor: substitusi e^t = 1 + t + t^2/2 + t^3/6 + t^4/24 ke pembilang, bagi t^2, dan pastikan suku konstan 1, koefisien t = E[X], dan koefisien t^2 = E[X^2]/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: f_X(x) = 2x pada (0, 1). Ekspansi pembilang: 2[(t-1)(1 + t + t^2/2 + t^3/6 + ...) + 1] = 2[t^2/2 + t^3/3 + t^4/8 + ...] = t^2 + (2/3)t^3 + (1/4)t^4 + ... . Dibagi t^2 memberi M_X(t) = 1 + (2/3)t + (1/4)t^2 + ... . Langsung terbaca E[X] = 2/3 dan E[X^2] = 2!*(1/4) = 1/2, sehingga Var(X) = 1/2 - 4/9 = 1/18. Latihan: cek E[X^2] = integral_0^1 2x^3 dx (hasil: 1/2, cocok!).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi hingga polinomial derajat 2 agar tidak membebani hitungan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2B, 2E, dan 3D sekaligus.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan t^2 pada t = 0 tanpa mengecek limit Taylor-nya.</p>
  </details>
  <details>
  <summary><h3>B. Latihan keluarga Eksponensial, Gamma, dan Chi-kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi, penjumlahan, dan konversi laju-skala pada keluarga Gamma dan Chi-kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sebaran jumlah peubah Eksponensial i.i.d. dan kombinasi Chi-kuadrat bebas.</p>
  <h4>Poin bahasan</h4><p>Jumlah 4 Eksponensial(0,5) i.i.d. -&gt; Gamma(4, 0,5); konversi ke Chi-kuadrat(8); menghitung momen orde tinggi Gamma; domain konvergensi irisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_1, ..., X_n i.i.d. Eksponensial(lambda), maka S_n = sum X_i ~ Gamma(n, lambda) dengan M_{S_n}(t) = (lambda/(lambda - t))^n untuk t &lt; lambda [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengonversi ke Chi-kuadrat: samakan bentuk MGF dengan (1 - 2t)^{-k/2} melalui penskalaan Y = 2 lambda S_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: X_1, ..., X_4 i.i.d. Eksponensial(lambda = 0,5). M_{S_4}(t) = (0,5/(0,5 - t))^4 = (1 - 2t)^{-4} untuk t &lt; 0,5. Mencocokkan dengan (1 - 2t)^{-k/2} memberi k/2 = 4 -&gt; k = 8, sehingga S_4 ~ chi^2(8)! Didapat E[S_4] = 8 dan Var(S_4) = 16. Latihan: jika Y ~ chi^2(5) dan W ~ chi^2(7) bebas, tentukan M_{Y+W}(t) dan E[(Y+W)^2] (hasil: (1-2t)^{-6}, E=12, Var=24, E[S^2]=168).</p>
  <h4>Batas Cakupan</h4><p>Distribusi Gamma dengan parameter alpha tak bulat memiliki sifat penjumlahan sama.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 5B, 7C, dan 10B [S1, Sec. 7.7].</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah 4 Eksponensial(0,5) adalah Eksponensial(2).</p>
  </details>
  <details>
  <summary><h3>C. Latihan kombinasi linier peubah Normal bebas</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan sebaran dan peluang untuk Y = a_1 X_1 + a_2 X_2 + b dengan X_1, X_2 Normal bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan kenormalan kombinasi linier peubah Normal bebas memakai MGF dan menghitung peluang z-score.</p>
  <h4>Poin bahasan</h4><p>Y = 2 X_1 - 3 X_2 + 5 dengan X_1 ~ N(10, 4) dan X_2 ~ N(6, 1) bebas; penyederhanaan eksponen kuadrat; penentuan parameter Normal baru; perhitungan P(Y &gt; 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_i ~ N(mu_i, sigma_i^2) bebas dan Y = b + sum a_i X_i, maka M_Y(t) = exp((b + sum a_i mu_i)t + 0,5(sum a_i^2 sigma_i^2)t^2), jadi Y ~ N(b + sum a_i mu_i, sum a_i^2 sigma_i^2) [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis M_{a_i X_i}(t) untuk tiap suku; (2) kalikan bersama e^{bt}; (3) baca mean dan varians total dari eksponen; (4) ubah ke skor-Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: X_1 ~ N(10, 4) dan X_2 ~ N(6, 1) bebas; Y = 2 X_1 - 3 X_2 + 5. Mean = 2(10) - 3(6) + 5 = 7. Varians = 4(4) + 9(1) = 25 (sigma = 5). Jadi Y ~ N(7, 25). Maka P(Y &gt; 10) = P(Z &gt; (10 - 7)/5) = P(Z &gt; 0,6) ≈ 0,2743. Latihan: tentukan MGF dan sebaran dari selisih X_1 - X_2 (hasil: N(4, 5), M(t) = e^{4t + 2,5t^2}).</p>
  <h4>Batas Cakupan</h4><p>Kombinasi linier Normal berkorelasi memerlukan kovariansi (dibahas singkat di Buku 13).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5C, 6A, dan 7A–D.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan varians ketika koefisien -3 muncul sehingga salah menulis 16 - 9 = 7 alih-alih 25.</p>
  </details>
  <details>
  <summary><h3>D. Latihan momen tinggi Normal dan Laplace dari deret Maclaurin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung E[X^4] dan E[X^6] menggunakan ekspansi deret Maclaurin tanpa melakukan 6 kali penurunan berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengekstrak momen genap dan kurtosis sebaran simetris dalam tiga baris aljabar.</p>
  <h4>Poin bahasan</h4><p>M_Z(t) = e^{t^2/2} untuk Normal baku; M_X(t) = 1/(1 - b^2 t^2) untuk Laplace(0, b); ekstraksi c_4 dan c_6; perbandingan excess kurtosis 0 vs 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk deret fungsi genap M_X(t) = sum_{k=0}^{inf} c_{2k} t^{2k}, semua momen ganjil bernilai 0 dan E[X^{2k}] = (2k)! * c_{2k} [S2, Sec. 6.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi sampai orde t^6 saja, baca koefisien t^4 dan t^6, kalikan masing-masing dengan 4! = 24 dan 6! = 720.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: untuk X ~ Laplace(0, 2), M_X(t) = 1/(1 - 4t^2) = 1 + 4t^2 + 16t^4 + 64t^6 + ... pada |t| &lt; 0,5. Maka E[X^2] = 2!*4 = 8; E[X^4] = 4!*16 = 384; E[X^6] = 6!*64 = 46080. Cek kurtosis: 384 / 8^2 = 384 / 64 = 6, sehingga excess kurtosis = 6 - 3 = 3. Latihan: hitung E[X^4] untuk Z ~ N(0, 2^2) (hasil: 2^4 * 3 = 48).</p>
  <h4>Batas Cakupan</h4><p>Untuk momen terpusat peubah tak simetris, pakai CGF agar lebih ringkas.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3D dan Bab 5C–D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memangkatkan b = 2 dengan 2 pada rumus 1/(1 - b^2 t^2) sehingga menulis 1/(1 - 2t^2).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji apakah sebaran kontinu baru memiliki MGF</h3></summary>
  <p><strong>Catatan:</strong> Menguji konvergensi integral e^{tx} f_X(x) dx untuk membedakan PDF ber-MGF dari PDF berekor berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas t konvergensi atau membuktikan divergensi dengan uji perbandingan ekor.</p>
  <h4>Poin bahasan</h4><p>PDF f(x) = 3 x^{-4} pada [1, inf) (Pareto); f(x) = c e^{-x^2/2} pada [0, inf) (Half-Normal); f(x) = c e^{-|x|^3}; uji dominasi eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f_X(x) ≥ C x^{-alpha} untuk x besar, maka untuk setiap t &gt; 0 berlaku e^{tx} x^{-alpha} -&gt; +inf sehingga M_X(t) = +inf [S4, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji: bandingkan laju peluruhan ln f_X(x) terhadap -t x saat x -&gt; +inf. Jika ln f_X(x) lebih lambat dari fungsi linier (misal -alpha ln x), MGF divergen untuk t &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: untuk Pareto f_X(x) = 3 x^{-4} pada x ≥ 1, E[X] = 3/2 = 1,5 dan E[X^2] = 3/1 = 3 (keduanya berhingga). Namun untuk sebarang t &gt; 0, integral_1^{inf} 3 e^{tx} x^{-4} dx = +inf karena e^{tx} mendominasi x^4 saat x -&gt; +inf. Jadi MGF Pareto tidak eksis meskipun mean dan varians ada! Latihan: apakah f(x) = c e^{-x^2} pada [0, inf) punya MGF untuk seluruh t real? (Ya, karena e^{-x^2} meluruh lebih cepat dari e^{tx}).</p>
  <h4>Batas Cakupan</h4><p>Bukti integrabilitas Lebesgue tidak diperlukan; cukup uji perbandingan kalkulus dasar.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 1C, 3E, dan 5E dengan latihan konkret.</p>
  <h4>Kesalahan umum</h4><p>Mengira eksistensi E[X] dan Var(X) sudah menjamin MGF ada pada (-h, h).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita jumlah klaim</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan MGF ke masalah klasik aktuaria dan operasional: jumlah acak klaim (compound sum) S = X_1 + ... + X_N.</p>
  <details>
  <summary><h3>A. MGF jumlah acak S = X_1 + ... + X_N (hukum total ekspektasi)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus elegan M_S(t) = M_N(ln M_X(t)) untuk jumlah acak N peubah i.i.d. X_i yang saling bebas dari N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan dan menggunakan identitas komposisi M_S(t) = M_N(ln M_X(t)) = G_N(M_X(t)).</p>
  <h4>Poin bahasan</h4><p>Pengondisian pada N = n; E[e^{tS} | N = n] = [M_X(t)]^n; penulisan [M_X(t)]^n = e^{n ln M_X(t)}; pengambilan ekspektasi terhadap N; asumsi independensi N dan X_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N peubah bulat tak-negatif bebas dari i.i.d. X_1, X_2, ... dan S = sum_{i=1}^N X_i (dengan S = 0 bila N = 0), maka M_S(t) = G_N(M_X(t)) = M_N(ln M_X(t)) [S1, Sec. 7.7; S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan N bebas dari semua X_i; (2) hitung M_X(t) besar klaim dan PGF G_N(s) banyaknya klaim; (3) substitusikan s = M_X(t) ke G_N(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak klaim N ~ Poisson(lambda) dengan G_N(s) = e^{lambda(s - 1)}, sehingga M_S(t) = e^{lambda(M_X(t) - 1)}. Ini adalah bentuk kanonik Poisson majemuk (Compound Poisson). Latihan: tuliskan M_S(t) bila N ~ Bernoulli(p) (hasil: 1 - p + p M_X(t)).</p>
  <h4>Batas Cakupan</h4><p>Koreksi kasus klaim berkorelasi atau batas polis (deductible/cap) berada di ilmu aktuaria lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penerapan sifat ekspektasi bersyarat dan MGF dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mengira M_S(t) = M_N(t) M_X(t) (perkalian langsung) alih-alih komposisi fungsi M_N(ln M_X(t)).</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan mean dan varians jumlah klaim (identitas Wald &amp; Eve)</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak E[S] = E[N] E[X] dan Var(S) = E[N] Var(X) + Var(N) [E[X]]^2 langsung dari turunan M_S(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus mean dan varians total klaim dengan aturan rantai pada K_S(t) = K_N(K_X(t)).</p>
  <h4>Poin bahasan</h4><p>CGF majemuk K_S(t) = K_N(K_X(t)); turunan pertama K'_S(0) = K'_N(0) K'_X(0); turunan kedua aturan rantai &amp; produk; penafsiran dua sumber ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari K_S(t) = ln M_S(t) = K_N(ln M_X(t)) = K_N(K_X(t)), diperoleh E[S] = E[N] E[X] dan Var(S) = E[N] Var(X) + Var(N) [E[X]]^2 [S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Compound Poisson(lambda), karena E[N] = Var(N) = lambda, rumus menyederhana menjadi E[S] = lambda E[X] dan Var(S) = lambda E[X^2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah asuransi menerima rata-rata lambda = 5 klaim/hari (Poisson) dengan besar klaim X ~ Eksponensial(mean 2 juta rupiah, jadi E[X] = 2, Var(X) = 4, E[X^2] = 8). Diperoleh E[S] = 5*2 = 10 juta dan Var(S) = 5*8 = 40 juta^2 (SD = akar(40) ≈ 6,32 juta). Latihan: hitung E[S] dan Var(S) jika N ~ Binomial(10; 0,4) dan besar klaim konstan X = 3 juta (hasil: E=12 juta, Var=2,4*9 = 21,6 juta^2).</p>
  <h4>Batas Cakupan</h4><p>Satuan uang dipakai konsisten (juta rupiah) agar angka ringkas dan mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kekuatan CGF dari Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Var(S) sebagai E[N] Var(X) saja sehingga melupakan suku Var(N) [E[X]]^2.</p>
  </details>
  <details>
  <summary><h3>C. Compound Poisson dengan klaim Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menyusun MGF lengkap total klaim S ketika N ~ Poisson(lambda) dan X_i ~ Eksponensial(beta), termasuk perhitungan peluang tidak ada klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan M_S(t) = exp(lambda t / (beta - t)) dan mengidentifikasi sifat massa titik di S = 0.</p>
  <h4>Poin bahasan</h4><p>Substitusi M_X(t) = beta/(beta - t) ke G_N(s) = e^{lambda(s-1)}; penyederhanaan beta/(beta-t) - 1 = t/(beta-t); massa atomik P(S = 0) = e^{-lambda}; skewness positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N ~ Poisson(lambda) dan X_i ~ Eksponensial(beta) bebas, M_S(t) = exp(lambda t / (beta - t)) untuk t &lt; beta, dengan P(S = 0) = e^{-lambda} [S1, Sec. 7.7; S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi cepat: cek M_S(0) = e^0 = 1 dan lim_{t -&gt; -inf} M_S(t) = e^{-lambda} = P(S = 0) (fakta penting tentang massa titik di 0!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika lambda = 2 dan beta = 0,5 (mean klaim 2 juta), maka M_S(t) = exp(2t/(0,5 - t)) untuk t &lt; 0,5. Peluang hari tanpa klaim P(S = 0) = e^{-2} ≈ 0,1353. Mean total klaim E[S] = 2/0,5 = 4 juta; Var(S) = 2 * (2/0,25) = 16 juta^2; SD = 4 juta. Latihan: hitung lim_{t -&gt; -inf} M_S(t) untuk lambda = 3 (hasil: e^{-3} ≈ 0,04979).</p>
  <h4>Batas Cakupan</h4><p>Rumus densitas kontinu untuk S &gt; 0 memerlukan fungsi Bessel termodifikasi sehingga tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi model acuan pada kajian kasus kerusakan harian Bab 18 [S1, Sec. 7.7; S2, Sec. 9.5].</p>
  <h4>Kesalahan umum</h4><p>Mengira S memiliki densitas kontinu murni di seluruh [0, inf) dan melupakan atom peluang e^{-lambda} di S = 0.</p>
  </details>
  <details>
  <summary><h3>D. Compound Binomial dan penipisan klaim (thinning)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal cerita di mana dari sejumlah n polis tetap, setiap polis mengajukan klaim bebas dengan peluang p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan M_S(t) = (1 - p + p M_X(t))^n dan membuktikan penipisan Poisson.</p>
  <h4>Poin bahasan</h4><p>S = sum_{i=1}^n I_i X_i dengan I_i ~ Bernoulli(p); kesamaan dengan Compound Binomial; kasus khusus X_i ~ Bernoulli(q) menghasilkan Binomial(n, pq); penipisan Poisson.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika setiap kejadian dari N ~ Poisson(lambda) lolos dengan peluang p secara bebas, maka banyak kejadian lolos M memiliki MGF M_M(t) = e^{lambda(1 - p + p e^t - 1)} = e^{lambda p (e^t - 1)}, jadi M ~ Poisson(lambda p) [S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang: penipisan (thinning) hanyalah kasus khusus Compound sum saat peubah isi X_i ~ Bernoulli(p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pusat layanan menerima N ~ Poisson(20) telepon per jam; 30% di antaranya adalah komplain kerusakan (p = 0,3). Dengan MGF komposisi, banyak komplain M ~ Poisson(20*0,3 = 6) per jam. Mean = 6, varians = 6. Latihan: bila terdapat n = 50 polis bebas dengan peluang klaim p = 0,04 dan besar klaim konstan 5 juta, hitung E[S] dan Var(S) (hasil: E=10 juta, Var=48 juta^2).</p>
  <h4>Batas Cakupan</h4><p>Kasus p bergantung pada waktu (Poisson tak homogen) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan diskrit Bab 4 dengan soal cerita klaim.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan varians dengan p^2 alih-alih p saat melakukan penipisan Poisson.</p>
  </details>
  <details>
  <summary><h3>E. Compound Geometrik pada risiko kebangkrutan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan jumlah acak dengan N ~ Geometrik (jumlah kejadian sebelum berhenti) untuk melihat struktur eksponensial tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa jumlah Geometrik(p) dari peubah Eksponensial(beta) bersebaran kembali Eksponensial(p beta)!</p>
  <h4>Poin bahasan</h4><p>N ~ Geometrik(p) pada {1, 2, ...}; M_X(t) = beta/(beta - t); substitusi aljabar menghasilkan p beta / (p beta - t); interpretasi berhenti acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N ~ Geometrik(p) pada {1, 2, ...} bebas dari X_i ~ Eksponensial(beta), maka M_S(t) = [p * beta/(beta-t)] / [1 - q * beta/(beta-t)] = (p beta) / (p beta - t) untuk t &lt; p beta, jadi S ~ Eksponensial(p beta) [S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aljabar: kalikan pembilang dan penyebut dengan (beta - t), lalu gunakan 1 - q = p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap komponen mesin tahan Eksponensial(0,2 jam^{-1}) (rata-rata 5 jam). Setelah tiap kerusakan, teknisi memutuskan apakah mesin dibuang total (peluang p = 0,25) atau diperbaiki. Total umur operasi S ~ Eksponensial(0,25 * 0,2 = 0,05 jam^{-1}), yaitu rata-rata 20 jam (4 kali rata-rata 1 komponen). Latihan: hitung P(S &gt; 20) pada contoh tersebut (hasil: e^{-1} ≈ 0,3679).</p>
  <h4>Batas Cakupan</h4><p>Untuk N pada dukungan {0, 1, ...}, S berupa campuran atom p di nol dan (1-p) Eksponensial(p beta).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keindahan Teorema Keunikan Bab 8 dalam aplikasi stokastik nyata [S2, Sec. 9.5].</p>
  <h4>Kesalahan umum</h4><p>Salah memakai konvensi Geometrik sehingga melupakan apakah S mencakup minimal satu klaim atau boleh nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir sebaran jumlah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas situasi saat MGF jumlah peubah bebas tidak cocok dengan satu baris tabel baku, sehingga kita perlu menaksir sebaran dan peluang ekornya.</p>
  <details>
  <summary><h3>A. Batas ekor Chernoff dari MGF</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketaksamaan Chernoff P(X ≥ a) ≤ e^{-ta} M_X(t) (t &gt; 0) melalui Markov pada e^{tX} dan mengoptimalkan parameter t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas peluang ekor kanan menggunakan MGF tanpa harus mengetahui rumus CDF eksaknya.</p>
  <h4>Poin bahasan</h4><p>Penerapan Markov pada peubah positif e^{tX}; pemilihan t &gt; 0 terbaik dengan menurunkan t*a - K_X(t); perbandingan ketajaman dengan Markov biasa; batas ekor kiri (t &lt; 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap t &gt; 0 dalam domain MGF berlaku batas Chernoff: P(X ≥ a) ≤ inf_{t &gt; 0} e^{-ta} M_X(t) = exp(-sup_{t &gt; 0}[t a - K_X(t)]) [S2, Sec. 10.1; S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi: (1) tulis fungsi g(t) = K_X(t) - ta; (2) pecahkan g'(t) = 0 untuk mencari t* &gt; 0; (3) pastikan t* dalam domain MGF; (4) evaluasi exp(g(t*)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Z ~ N(0, 1) dan a &gt; 0, g(t) = t^2/2 - ta mencapai minimum di t* = a, memberi P(Z ≥ a) ≤ e^{-a^2/2}. Untuk a = 3, batas Chernoff = e^{-4,5} ≈ 0,0111 (dibandingkan peluang eksak 0,00135 dan Chebyshev satu sisi ~ 1/10 = 0,10). Latihan: hitung batas Chernoff P(X ≥ 3) untuk X ~ Eksponensial(1) (g'(t)=1/(1-t)-3=0 -&gt; t*=2/3, hasil: 3 e^{-2} ≈ 0,4060).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teori deviasi besar (large deviations / Cramer's theorem) berada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju Rumpun 04 (Buku 17: Ketidaksetaraan Markov dan Chebyshev).</p>
  <h4>Kesalahan umum</h4><p>Mengambil t &lt; 0 untuk batas ekor kanan P(X ≥ a) sehingga arah pertidaksamaan terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir sebaran jumlah dengan pencocokan momen (moment matching)</h3></summary>
  <p><strong>Catatan:</strong> Menghampiri jumlah Gamma berlaju berbeda atau Compound Poisson dengan satu Gamma atau Normal menggunakan kecocokan mean dan varians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih parameter hampiran (mu, sigma^2) atau (alpha, beta) dari turunan pertama dan kedua CGF jumlah eksak.</p>
  <h4>Poin bahasan</h4><p>K_S(t) = sum K_i(t); pencocokan mean mu = K'_S(0) dan varians sigma^2 = K''_S(0); hampiran Gamma untuk peubah positif miring kanan; hampiran Normal untuk simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Hampiran Gamma Welch-Satterthwaite untuk S ≥ 0 memakai alpha = mu^2 / sigma^2 dan laju beta = mu / sigma^2 sehingga dua momen pertamanya cocok persis dengan S [S5, Sec. 5.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung mu dan sigma^2 eksak dari CGF S; (2) bila S ≥ 0 dan skewness &gt; 0,5, gunakan hampiran Gamma(alpha, beta); (3) bila |skewness| ≤ 0,3, hampiran Normal sudah baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S = X_1 + X_2 dengan X_1 ~ Eksponensial(1) (mean 1, var 1) dan X_2 ~ Eksponensial(0,5) (mean 2, var 4) bebas. Maka mu = 3, sigma^2 = 5. Hampiran Gamma memberi alpha = 9/5 = 1,8 dan laju beta = 3/5 = 0,6 (mean = 3, var = 5 cocok persis!). Skewness eksak S = 2(1 + 8)/5^{3/2} ≈ 1,610 vs Gamma(1,8) = 2/akar(1,8) ≈ 1,491. Latihan: tentukan parameter hampiran Gamma untuk mu = 10, sigma^2 = 20 (hasil: alpha = 5, beta = 0,5).</p>
  <h4>Batas Cakupan</h4><p>Hampiran Saddlepoint yang lebih maju hanya disebutkan sebagai pengembangan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis praktis pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hampiran Normal pada jumlah kecil peubah miring tajam sehingga menghasilkan peluang negatif.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur kedekatan ke Normal lewat skewness dan kurtosis jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana skewness dan excess kurtosis jumlah n peubah i.i.d. menyusut menurut 1/akar(n) dan 1/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran sampel n minimum agar bentuk sebaran jumlah S_n cukup dekat dengan Normal.</p>
  <h4>Poin bahasan</h4><p>K^{(r)}_{S_n}(0) = n K^{(r)}_X(0); gamma_1(S_n) = gamma_1(X) / akar(n); gamma_2(S_n) = gamma_2(X) / n; aturan praktis ambang |gamma_1| ≤ 0,5.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jumlah n peubah i.i.d. X_i, skewness menyusut sebesar gamma_1(S_n) = gamma_1(X) / akar(n), dan excess kurtosis menyusut sebesar gamma_2(S_n) = gamma_2(X) / n [S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus n ≥ (gamma_1(X) / 0,5)^2 = 4 [gamma_1(X)]^2 sebagai panduan kasar agar kemiringan turun di bawah 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(lambda), gamma_1(X) = 2 dan gamma_2(X) = 6. Saat n = 16, gamma_1(S_{16}) = 2/4 = 0,50 dan gamma_2(S_{16}) = 6/16 = 0,375. Saat n = 64, gamma_1 = 0,25 dan gamma_2 = 0,094 , kurva sudah sangat menyerupai lonceng Normal. Latihan: jika gamma_1(X) = 3, berapa n minimum agar |gamma_1(S_n)| ≤ 0,5? (hasil: n ≥ 36).</p>
  <h4>Batas Cakupan</h4><p>Aturan ini adalah heuristik visual; akurasi ekor jauh tetap lebih baik dicek lewat Chernoff.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi kuantitatif kecepatan konvergensi CLT di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira skewness menyusut seperti 1/n alih-alih 1/akar(n).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan MGF eksak vs hampiran di sekitar titik asal</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa baik MGF hampiran meniru MGF eksak pada rentang t kecil melalui evaluasi numerik di beberapa titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat tabel uji numerik perbandingan M_S(t) eksak vs hampiran dan menafsirkan galat relatifnya.</p>
  <h4>Poin bahasan</h4><p>Uji t = -0,2; -0,1; 0; 0,1; 0,2; galat relatif |M_hampiran - M_eksak| / M_eksak; pengamatan galat membesar saat t mendekati batas domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat log-MGF orde terendah antara dua sebaran yang mean dan variansnya cocok adalah selisih suku kubik (1/6)[K'''_eksak(0) - K'''_hampiran(0)] t^3 [S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi CGF kedua sebaran di t yang sama (misal t = ±0,1), lalu hitung persentase galat pada M(t) = exp(K(t)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S = X_1 + X_2 (Eks(1) + Eks(0,5)), M_eksak(t) = 1/((1-t)(1-2t)) vs hampiran Gamma(1,8; 0,6): M_gam(t) = (0,6/(0,6-t))^{1,8}. Pada t = 0,1: M_eksak(0,1) = 1/(0,9*0,8) = 1,3889; M_gam(0,1) = (1,2)^{1,8} ≈ 1,3884 (galat relatif hanya 0,036%!). Pada t = -0,2: M_eksak = 1/(1,2*1,4) = 0,5952; M_gam = (0,75)^{1,8} ≈ 0,5959 (galat 0,11%). Latihan: mengapa galat membesar tajam saat t mendekati 0,5? (Karena batas domain eksak t &lt; 0,5 sedangkan Gamma t &lt; 0,6).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi dilakukan secara analitik/kalkulator tanpa mewajibkan pustaka komputasi khusus.</p>
  <h4>Keterkaitan</h4><p>Mendemonstrasikan akurasi luar biasa pencocokan momen Gamma untuk sebaran positif.</p>
  <h4>Kesalahan umum</h4><p>Menilai kualitas hampiran hanya di t = 0 (tempat semua MGF pasti sama dengan 1).</p>
  </details>
  <details>
  <summary><h3>E. Hampiran koreksi kontinuitas dan peringatan ekor jauh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan hampiran Normal gagal pada nilai ekstrem dan kapan koreksi kontinuitas ±0,5 perlu dipakai untuk jumlah diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami batas akurasi hampiran Normal pada ekor (|z| &gt; 3) dan pentingnya koreksi ±0,5 untuk peubah bulat.</p>
  <h4>Poin bahasan</h4><p>Koreksi kontinuitas P(S ≤ k) ≈ P(S_N ≤ k + 0,5); kegagalan ekor untuk distribusi miring kanan; perbandingan peluang eksak vs Normal vs Chernoff.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jumlah peubah bulat S yang dihampiri oleh Normal(mu, sigma^2), koreksi kontinuitas menetapkan P(S = k) ≈ P(k - 0,5 ≤ Y ≤ k + 0,5) [S1, Sec. 5.4; S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koreksi ±0,5 selalu bila jumlah S bernilai bilangan bulat dan variansnya kecil hingga sedang (misal np(1-p) &lt; 50).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S ~ Binomial(20; 0,5), mu = 10, sigma = akar(5) ≈ 2,236. Peluang P(S ≤ 10) eksak ≈ 0,5881. Tanpa koreksi: P(Z ≤ 0) = 0,5000 (galat 8,8%!). Dengan koreksi: P(Z ≤ 0,5/2,236 = 0,2236) ≈ 0,5885 (galat hanya 0,04%!). Latihan: tuliskan batas z dengan koreksi kontinuitas untuk P(S ≥ 12) pada contoh ini (hasil: z = (11,5 - 10)/2,236 ≈ 0,6708).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ekspansi Edgeworth formal.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan transisi mulus ke teorema limit (Bab 17) dan kajian kasus (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melupakan koreksi kontinuitas saat menghampiri Binomial kecil dengan Normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Fungsi pembangkit dan teorema batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup pembahasan teoretis dengan pembuktian klasik Teorema Limit Pusat (CLT) dan Hukum Bilangan Besar Lemah (WLLN) memakai MGF.</p>
  <details>
  <summary><h3>A. Bukti Teorema Limit Pusat (CLT) melalui MGF</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa rata-rata terstandardisasi Z_n = (S_n - n mu) / (sigma akar(n)) konvergen dalam distribusi ke N(0, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang dan menjelaskan setiap baris bukti CLT memakai ekspansi Taylor MGF dan Teorema Kekontinuan.</p>
  <h4>Poin bahasan</h4><p>Peubah terpusat Y_i = (X_i - mu)/sigma; Z_n = sum Y_i / akar(n); M_{Z_n}(t) = [M_Y(t/akar(n))]^n; ekspansi Taylor orde 2 M_Y(u) = 1 + u^2/2 + o(u^2); limit [1 + t^2/(2n) + o(1/n)]^n -&gt; e^{t^2/2}.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_1, X_2, ... i.i.d. dengan MGF eksis pada (-h, h), mean mu, dan varians sigma^2 &gt; 0, maka Z_n = (S_n - n mu)/(sigma akar(n)) memenuhi lim_{n-&gt;inf} M_{Z_n}(t) = e^{t^2/2}, sehingga Z_n -&gt;_d N(0, 1) [S1, Sec. 8.3; S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lima langkah bukti: (1) pusatkan dan bakukan tiap suku Y_i = (X_i - mu)/sigma sehingga M_Y(0)=1, M'_Y(0)=0, M''_Y(0)=1; (2) pakai sifat skala &amp; perkalian M_{Z_n}(t) = [M_Y(t/akar(n))]^n; (3) ekspansi Taylor M_Y(t/akar(n)) = 1 + t^2/(2n) + o(1/n); (4) ambil limit n -&gt; inf memakai Bab 9C; (5) kenali e^{t^2/2} sebagai MGF N(0, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X_i i.i.d. Eksponensial(1), mu = 1, sigma = 1, M_Y(u) = e^{-u}/(1-u). Ekspansi: (1 - u + u^2/2 - ...)(1 + u + u^2 + ...) = 1 + u^2/2 + u^3/3 + ... . Substitusi u = t/akar(n) memberi [1 + t^2/(2n) + t^3/(3 n^{3/2}) + ...]^n -&gt; e^{t^2/2}. Latihan: tentukan suku orde u^3 dari M_Y(u) jika skewness X adalah gamma_1 (hasil: gamma_1 u^3 / 6).</p>
  <h4>Batas Cakupan</h4><p>Versi umum CLT Lindeberg-Levy (hanya butuh varians berhingga tanpa MGF) dibuktikan lewat fungsi karakteristik di Rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi mahkota dari seluruh konsep Bab 3, 6, 7, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan pemusatan X_i - mu sehingga M'_Y(0) ≠ 0 dan limitnya divergen.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Hukum Bilangan Besar Lemah (WLLN) via MGF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana MGF rata-rata sampel X-bar_n konvergen menuju MGF konstanta mu, yaitu e^{mu t}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa X-bar_n -&gt;_d mu (dan karenanya X-bar_n -&gt;_p mu) memakai limit MGF.</p>
  <h4>Poin bahasan</h4><p>M_{X-bar_n}(t) = [M_X(t/n)]^n; ekspansi orde 1 M_X(t/n) = 1 + mu t/n + o(1/n); limit [1 + mu t/n + o(1/n)]^n -&gt; e^{mu t}; ekuivalensi konvergensi distribusi ke konstanta dengan konvergensi peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_1, X_2, ... i.i.d. dengan MGF eksis pada (-h, h) dan mean mu, maka lim_{n-&gt;inf} M_{X-bar_n}(t) = e^{mu t} = M_mu(t), sehingga X-bar_n konvergen dalam peluang ke mu [S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan penskalaan: WLLN membagi dengan n (ekspansi cukup sampai orde 1, menyisakan mu); CLT membagi dengan akar(n) setelah dikurangi mu (ekspansi sampai orde 2, menyisakan sigma^2/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X_i i.i.d. Bernoulli(p), M_{X-bar_n}(t) = (1 - p + p e^{t/n})^n = [1 + p(e^{t/n} - 1)]^n = [1 + pt/n + O(1/n^2)]^n -&gt; e^{pt}, yaitu MGF konstanta p. Latihan: tuliskan limit M_{X-bar_n}(t) untuk X_i i.i.d. Poisson(4) (hasil: e^{4t}, yaitu konstanta 4).</p>
  <h4>Batas Cakupan</h4><p>Hukum Bilangan Besar Kuat (hampir pasti / a.s.) berada di ranah teori ukuran.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke pembahasan WLLN dengan Chebyshev di Rumpun 04 (Buku 17–18).</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara penskalaan n (menghasilkan e^{mu t}) dan akar(n) (menghasilkan e^{t^2/2}).</p>
  </details>
  <details>
  <summary><h3>C. Hampiran Normal untuk Poisson(lambda) saat lambda besar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa Z_lambda = (X - lambda) / akar(lambda) konvergen ke N(0, 1) saat lambda -&gt; inf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan limit Poisson ke Normal langsung dari CGF K_Z(t) tanpa membatasi lambda pada bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>CGF K_Z(t) = lambda[e^{t/akar(lambda)} - 1 - t/akar(lambda)]; ekspansi e^u = 1 + u + u^2/2 + O(u^3); penyederhanaan menjadi t^2/2 + O(lambda^{-1/2}); limit lambda -&gt; inf.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Poisson(lambda), K_Z(t) = t^2/2 + t^3/(6 akar(lambda)) + O(lambda^{-1}) -&gt; t^2/2 saat lambda -&gt; inf, sehingga (X - lambda)/akar(lambda) -&gt;_d N(0, 1) [S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis K_Z(t) dari sifat pembakuan Bab 6E; (2) masukkan deret Taylor e^u sampai orde 3; (3) batalkan suku konstan 1 dan suku linier u; (4) ambil limit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk lambda = 25, P(X ≤ 20) dengan koreksi kontinuitas dihampiri P(Z ≤ (20,5 - 25)/5) = P(Z ≤ -0,9) ≈ 0,1841 (nilai eksak Poisson(25) adalah 0,1855, galat sangat kecil 0,0014!). Latihan: hitung z-score dengan koreksi kontinuitas untuk P(X ≥ 30) pada Poisson(25) (hasil: (29,5 - 25)/5 = 0,9).</p>
  <h4>Batas Cakupan</h4><p>Bisa diperluas persis sama untuk Gamma(alpha, beta) saat alpha -&gt; inf.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke studi kasus kerusakan harian Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa apakah lambda cukup besar (umumnya lambda ≥ 15 untuk akurasi praktis).</p>
  </details>
  <details>
  <summary><h3>D. Hampiran Normal untuk Gamma(alpha, beta) dan Chi-kuadrat(k)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa saat derajat bebas k (atau parameter bentuk alpha) membesar, Chi-kuadrat dan Gamma mendekati distribusi Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan (chi^2(k) - k)/akar(2k) -&gt;_d N(0, 1) memakai ekspansi -k/2 * ln(1 - 2t/akar(2k)).</p>
  <h4>Poin bahasan</h4><p>CGF chi^2(k): -(k/2) ln(1 - 2u); pembakuan u = t/akar(2k); ekspansi -ln(1 - x) = x + x^2/2 + x^3/3 + ...; penyederhanaan limit ke t^2/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk W ~ chi^2(k) dan Z_k = (W - k)/akar(2k), berlaku K_{Z_k}(t) = -t akar(k/2) - (k/2) ln(1 - t akar(2/k)) = t^2/2 + O(k^{-1/2}) -&gt; t^2/2 saat k -&gt; inf [S5, Sec. 5.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan x = t akar(2/k) ke deret -ln(1 - x) = x + x^2/2 + O(x^3), kalikan dengan k/2, lalu batalkan suku linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk k = 50, mean = 50 dan sigma = akar(100) = 10. Hampiran Normal memberi P(chi^2(50) &gt; 65) ≈ P(Z &gt; 1,5) ≈ 0,0668. (Suku skewness eksak adalah akar(8/50) = 0,40, masih sedikit miring kanan sehingga ekor kanan eksak ~ 0,075.) Latihan: hitung skewness chi^2(200) (hasil: akar(8/200) = 0,20).</p>
  <h4>Batas Cakupan</h4><p>Transformasi akar kuadrat Fisher (akar(2W) - akar(2k-1)) melampaui cakupan MGF dasar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsistensi sifat aditif dan limitasi keluarga kontinu Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simpangan baku akar(k) alih-alih akar(2k) saat membakukan chi^2(k).</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan pembuktian CLT lewat MGF dan peran fungsi karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Menutup pembahasan teori dengan jujur: apa yang terjadi jika peubah asal i.i.d. memiliki varians berhingga tetapi tidak memiliki MGF?</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa CLT tetap berlaku untuk Student-t(df=5) atau Pareto(alpha=3) meski bukti MGF gagal.</p>
  <h4>Poin bahasan</h4><p>Contoh peubah acak bervarians berhingga tanpa MGF; peran fungsi karakteristik phi_X(t) = E[e^{itX}] yang selalu ada; transisi konsep ke buku/referensi teori peluang lanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Limit Pusat Lindeberg-Levy hanya mensyaratkan E[X_i^2] &lt; inf; bukti MGF adalah versi cepat yang menuntut syarat tambahan MGF eksis pada (-h, h) [S4, Sec. 5.10].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemahaman: syarat MGF adalah syarat CUKUP (mempermudah bukti menjadi 5 baris), bukan syarat PERLU berlakunya CLT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X_i i.i.d. Student-t(df = 5), mu = 0 dan sigma^2 = 5/3 ≈ 1,667 (berhingga), tetapi MGF-nya = +inf untuk semua t ≠ 0. Meski demikian, berdasarkan teorema Lindeberg-Levy (dibuktikan dengan fungsi karakteristik), Z_n = S_n / akar(5n/3) tetap konvergen dalam distribusi ke N(0, 1). Sebaliknya, untuk Cauchy(0, 1) varians tidak ada, sehingga rata-rata sampel X-bar_n tetap bersebaran Cauchy(0, 1) dan CLT tidak berlaku! Latihan: apakah CLT berlaku untuk Lognormal(0, 1)? (Ya, karena mean dan variansnya berhingga meski MGF-nya tidak eksis).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan bukti analitik Fourier dari teorema Lindeberg-Levy.</p>
  <h4>Keterkaitan</h4><p>Memberi jembatan wawasan ke Rumpun 04 (Buku 18–20) [S4, Sec. 5.10].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan CLT tidak berlaku untuk Lognormal atau Student-t hanya karena MGF-nya tidak eksis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus jumlah kerusakan harian</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alat buku dalam satu studi kasus produksi nyata: pemodelan jumlah dan total biaya kerusakan harian pada sebuah pabrik pengemasan.</p>
  <details>
  <summary><h3>A. Merumuskan masalah dan asumsi model majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan data operasional harian (rata-rata kejadian kerusakan dan distribusi biaya perbaikan per kejadian) ke model Compound Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan asumsi kebebasan, stasioneritas, dan batasan model dari deskripsi kasus nyata.</p>
  <h4>Poin bahasan</h4><p>Skenario pabrik dengan dua lini produksi (Lini A dan Lini B); banyaknya kerusakan harian N_A ~ Poisson(3) dan N_B ~ Poisson(2) bebas; biaya perbaikan tiap kerusakan X ~ Gamma(alpha=2, skala=1 juta rupiah) bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Total kerusakan harian N = N_A + N_B dan total biaya harian S = sum_{i=1}^N X_i membentuk model Poisson majemuk dengan asumsi N_A, N_B, dan seluruh X_i saling bebas [S1, Sec. 7.7; S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perumusan: (1) identifikasi peubah frekuensi N_A, N_B beserta parameternya; (2) identifikasi peubah keparahan (severity) X beserta satuannya; (3) catat asumsi kebebasan yang perlu diuji secara operasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus: Lini A mengalami rata-rata 3 kerusakan/hari (Poisson) dan Lini B 2 kerusakan/hari (Poisson). Setiap kerusakan memerlukan biaya perbaikan X ~ Gamma(alpha = 2, skala theta = 1 juta rupiah), sehingga E[X] = 2 juta dan Var(X) = 2 juta^2. Pertanyaan utama manajemen: berapa rata-rata, simpangan baku, peluang hari bebas kerusakan, dan cadangan dana harian agar risiko defisit terkendali? Latihan: tuliskan satu alasan praktis mengapa asumsi kebebasan antar kerusakan bisa dilanggar (misal lonjakan listrik merusak kedua lini sekaligus).</p>
  <h4>Batas Cakupan</h4><p>Kasus diasumsikan dalam kondisi stasioner harian tanpa efek musiman atau inflasi biaya.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konteks pemodelan dari Bab 4C, 7C, dan 15A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung tanpa memeriksa apakah parameter biaya dalam satuan juta rupiah atau ribuan.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan MGF total kejadian N dan total biaya harian S</h3></summary>
  <p><strong>Catatan:</strong> Menyusun MGF eksak dari N = N_A + N_B serta komposisi M_S(t) = G_N(M_X(t)) beserta domain konvergensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan M_N(t) = e^{5(e^t - 1)} dan M_S(t) = exp(5[(1 - t)^{-2} - 1]) untuk t &lt; 1.</p>
  <h4>Poin bahasan</h4><p>Perkalian M_{N_A}(t) M_{N_B}(t) -&gt; Poisson(5); MGF keparahan M_X(t) = (1 - t)^{-2} (t &lt; 1); komposisi MGF majemuk; pembacaan massa titik P(S = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan N ~ Poisson(5) dan X ~ Gamma(2, skala=1), diperoleh M_S(t) = exp(5 [(1 - t)^{-2} - 1]) untuk t &lt; 1 [S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan dua uji wajib: (1) M_S(0) = exp(5[1 - 1]) = 1; (2) lim_{t -&gt; -inf} M_S(t) = exp(5[0 - 1]) = e^{-5} ≈ 0,00674 (peluang hari tanpa kerusakan sama sekali).</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan: N = N_A + N_B memberi M_N(t) = e^{3(e^t-1)} e^{2(e^t-1)} = e^{5(e^t-1)}, sehingga N ~ Poisson(5). Substitusi M_X(t) = (1 - t)^{-2} untuk t &lt; 1 ke G_N(s) = e^{5(s-1)} menghasilkan M_S(t) = exp(5[(1 - t)^{-2} - 1]). Peluang nol kerusakan: P(S = 0) = e^{-5} ≈ 0,006738 (kurang dari 1% hari kerja, sekitar 2 hari per tahun). Latihan: verifikasi domain t agar M_X(t) berhingga (hasil: t &lt; 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya sampai bentuk MGF/CGF; inversi FFT untuk densitas eksak di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7C, 15A, dan 15C secara utuh [S2, Sec. 9.5].</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa (1 - t)^{-2} meledak saat t -&gt; 1^- sehingga melupakan batas domain t &lt; 1.</p>
  </details>
  <details>
  <summary><h3>C. Mengekstrak mean, varians, skewness, dan kurtosis total biaya via CGF</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keempat karakteristik bentuk sebaran biaya harian langsung dari turunan CGF K_S(t) = 5[(1 - t)^{-2} - 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan seluruh empat kumulan pertama K^{(r)}_S(0) dalam empat baris turunan bersih.</p>
  <h4>Poin bahasan</h4><p>K_S(t) = 5(1 - t)^{-2} - 5; K'_S(t) = 10(1 - t)^{-3}; K''_S(t) = 30(1 - t)^{-4}; K'''_S(t) = 120(1 - t)^{-5}; K^{(4)}_S(t) = 600(1 - t)^{-6}; verifikasi E[S]=lambda E[X] dan Var(S)=lambda E[X^2].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Compound Poisson(lambda), berlaku kumulan ke-r: K^{(r)}_S(0) = lambda E[X^r]. Pada X ~ Gamma(2, skala=1), E[X^r] = (r + 1)! [S2, Sec. 9.5; S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) turunkan K_S(t) sampai orde 4; (2) evaluasi di t = 0; (3) periksa silang K^{(r)}_S(0) = 5 * (r+1)!; (4) hitung SD, skewness, dan excess kurtosis.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan eksak: K'_S(0) = 10 juta rupiah (E[S] = 10); K''_S(0) = 30 juta^2 (Var(S) = 30, SD = akar(30) ≈ 5,477 juta); K'''_S(0) = 120 juta^3; K^{(4)}_S(0) = 600 juta^4. Didapat skewness = 120 / 30^{3/2} = 120 / 164,3168 ≈ 0,7303 dan excess kurtosis = 600 / 900 ≈ 0,6667. Terlihat sebaran harian masih miring kanan sedang! Latihan: hitung K'_S(0) dan K''_S(0) bila rata-rata kerusakan Lini A turun menjadi 1 (sehingga lambda = 3) (hasil: E=6 juta, Var=18 juta^2).</p>
  <h4>Batas Cakupan</h4><p>Angka dibulatkan 4 desimal dengan pemeriksaan konsistensi rumus umum.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3B–C dan Bab 15B secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengira Var(S) = lambda Var(X) = 10 alih-alih lambda E[X^2] = 30 (kesalahan meremehkan risiko sebesar faktor 3!).</p>
  </details>
  <details>
  <summary><h3>D. Menentukan batas risiko ekor via Chernoff dan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan cadangan dana harian untuk target batas P(S ≥ 25 juta) menggunakan Chernoff, Chebyshev, Gamma, dan Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan 4 metode batas/hampiran risiko secara objektif.</p>
  <h4>Poin bahasan</h4><p>Target ambang a = 25 juta; optimasi Chernoff 10(1 - t)^{-3} = 25 -&gt; t* = 1 - (0,4)^{1/3}; perbandingan dengan Chebyshev satu sisi dan Normal; rekomendasi hampiran Gamma.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Chernoff P(S ≥ a) ≤ inf_{t dalam (0,1)} exp(K_S(t) - ta) dicapai saat K'_S(t*) = a [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah optimasi: (1) pecahkan 10/(1 - t)^3 = 25; (2) peroleh 1 - t* = (0,4)^{1/3} ≈ 0,73681, jadi t* ≈ 0,26319 (sah dalam (0, 1)); (3) evaluasi exp(5[(0,4)^{-2/3} - 1] - 25*0,26319).</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan P(S ≥ 25 juta): (1) Chernoff: K_S(t*) = 5*(1,84202 - 1) = 4,2101; ta = 6,5798; batas = exp(4,2101 - 6,5798) = exp(-2,3697) ≈ 0,0935 (9,35%); (2) Chebyshev satu sisi (Cantelli): sigma^2 / (sigma^2 + (25-10)^2) = 30 / (30 + 225) = 30/255 ≈ 0,1176 (11,76%); (3) Hampiran Normal: z = (25 - 10)/5,4772 ≈ 2,7386 -&gt; P(Z ≥ 2,7386) ≈ 0,0031 (TERLALU OPTIMISTIS karena mengabaikan skewness 0,73!); (4) Hampiran Gamma (alpha = 10^2/30 = 3,333; beta = 10/30 = 1/3) memiliki skewness 2/akar(3,333) ≈ 1,095 yang jauh lebih berhati-hati. Latihan: cek apakah t* = 0,26319 memenuhi batas domain t &lt; 1 (Ya).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan nilai eksak P(S ≥ a) memerlukan simulasi Monte Carlo atau algoritma Panjer.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 16A–B ke keputusan cadangan dana nyata.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai bulat-bulat angka 0,31% dari hampiran Normal pada sebaran biaya yang miring kanan.</p>
  </details>
  <details>
  <summary><h3>E. Ekstensi mingguan (7 hari) dan konvergensi menuju Normal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis total biaya mingguan W = S_1 + ... + S_7 (7 hari bebas identik) dan mengevaluasi penurunan skewness serta validitas CLT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan penurunan skewness dari 0,7303 menjadi 0,2760 dan mengevaluasi cadangan mingguan yang lebih efisien secara relatif.</p>
  <h4>Poin bahasan</h4><p>M_W(t) = [M_S(t)]^7 = exp(35[(1-t)^{-2} - 1]); E[W] = 70 juta; Var(W) = 210 juta^2 (SD ≈ 14,49 juta); skewness menyusut oleh 1/akar(7); koefisien variasi turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jumlah 7 hari bebas identik W = sum_{j=1}^7 S_j, berlaku K_W(t) = 7 K_S(t), sehingga gamma_1(W) = gamma_1(S) / akar(7) dan gamma_2(W) = gamma_2(S) / 7 [S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung metrik mingguan lalu bandingkan rasio SD/Mean (koefisien variasi) harian vs mingguan untuk melihat manfaat penggabungan risiko (risk pooling).</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan mingguan: E[W] = 70 juta, Var(W) = 210 juta^2, SD(W) = akar(210) ≈ 14,491 juta. Rasio SD/Mean harian = 5,477/10 = 54,8%; rasio mingguan = 14,491/70 = 20,7% (risiko relatif turun drastis!). Skewness mingguan = 0,7303/akar(7) ≈ 0,2760 dan excess kurtosis = 0,6667/7 ≈ 0,0952. Karena skewness sudah di bawah 0,3, hampiran Normal untuk total mingguan jauh lebih layak: ambang 95% (z = 1,645) memberi 70 + 1,645*14,491 ≈ 93,8 juta (dibanding 7 x 25 = 175 juta bila mencadangkan per hari!). Latihan: hitung skewness untuk agregasi bulanan 30 hari (hasil: 0,7303/akar(30) ≈ 0,1333).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tidak ada ketergantungan antar-hari tetap harus dipantau pada praktik nyata.</p>
  <h4>Keterkaitan</h4><p>Membuktikan kekuatan praktis CLT dari Bab 17 pada perencanaan operasional.</p>
  <h4>Kesalahan umum</h4><p>Mengira cadangan mingguan cukup 7 kali simpangan baku harian (SD tidak bersifat aditif, hanya varians yang aditif!).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan audit model dan verifikasi silang rumus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan checklist verifikasi akhir atas seluruh angka kajian kasus beserta rekomendasi praktis bagi pembaca yang melanjutkan ke Rumpun 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi konsistensi seluruh perhitungan kajian kasus dan mengidentifikasi batas yang akan diperketat pada Buku 17.</p>
  <h4>Poin bahasan</h4><p>Cek M_S(0) = 1 dan M_W(0) = 1; cek E[S] = E[N]E[X] = 10; cek Var(S) = E[N]E[X^2] = 30; cek batas domain t &lt; 1; catatan keterbatasan jika asumsi kebebasan dilanggar; jembatan ke Rumpun 04.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh besaran pada model majemuk wajib lolos verifikasi silang antara metode CGF (K^{(r)}_S(0)) dan identitas momen kondisional (hukum ekspektasi dan varians total) [S1, Sec. 7.7; S2, Sec. 9.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit 4 langkah: (1) uji silang E[S] dan Var(S) harian &amp; mingguan; (2) pastikan semua t* optimasi di dalam domain konvergensi; (3) periksa apakah batas Chernoff lebih ketat dari Chebyshev; (4) catat sensitivitas terhadap korelasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan terverifikasi: N ~ Poisson(5), X ~ Gamma(2, skala=1), E[S] = 10 juta, Var(S) = 30 juta^2, P(S=0) = e^{-5} ≈ 0,67%, batas Chernoff P(S ≥ 25) ≤ 9,35% (lebih ketat dari Chebyshev satu sisi 11,76%). Total mingguan E[W] = 70 juta, Var(W) = 210 juta^2, SD = 14,49 juta, skewness = 0,2760. Batas peluang yang lebih umum tanpa menuntut keberadaan MGF akan dipelajari secara mendalam di Buku 17 (Rumpun 04: Ketidaksetaraan Markov, Chebyshev, dan Jensen). Latihan penutup: uji silang E[S] dan Var(S) dengan hukum varians total (E[N]Var(X) + Var(N)[E[X]]^2 = 5*2 + 5*4 = 30, cocok!).</p>
  <h4>Batas Cakupan</h4><p>Sebagai penutup Rumpun 03 (Variabel Acak Kontinu dan Bersama), seluruh rujukan lanjutan diarahkan ke Rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 16 sekaligus menuntaskan Rumpun 03 dan mengantar pembaca ke Buku 17 (Rumpun 04).</p>
  <h4>Kesalahan umum</h4><p>Melupakan tahap verifikasi silang antara metode CGF dan rumus hukum ekspektasi/varians total.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>[S1] Ross, S. M. (2020). <em>A First Course in Probability</em> (10th ed., Global Edition). Pearson Education Limited. Chapter 5 (Sec. 5.4), Chapter 7 (Sec. 7.7), Chapter 8 (Sec. 8.3). ISBN 978-1-292-26920-7; eBook ISBN 978-1-292-26923-8.</li>
  <li>[S2] Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC. Chapter 6 (Sec. 6.4–6.5), Chapter 9 (Sec. 9.5), Chapter 10 (Sec. 10.1–10.2). ISBN 978-1-138-36991-7.</li>
  <li>[S3] Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific. Chapter 4 (Sec. 4.4). ISBN 978-1-886529-23-6.</li>
  <li>[S4] Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press. Chapter 5 (Sec. 5.1, 5.7, 5.9–5.10), Chapter 7 (Sec. 7.3). ISBN 978-0-19-884759-5 (pbk); 978-0-19-884760-1 (hbk).</li>
  <li>[S5] Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (2nd ed.). Duxbury. Chapter 2 (Sec. 2.3), Chapter 5 (Sec. 5.2, 5.5), Appendix Table. ISBN 0-534-24312-6.</li>
</ol>
