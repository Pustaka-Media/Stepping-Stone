<h1>Kendali Modern: LQR, Robust, dan Adaptif — Pengantar</h1>

<h2>Daftar Bab Buku 78</h2>

<p><strong>Identitas Buku:</strong> Bidang 02 (Teknik Mesin) &rsaquo; Cabang 02 (Kontrol Mekatronika dan Robotika) &rsaquo; Rumpun Teori Sistem Kendali &rsaquo; Blueprint Buku 78 (No. 159).<br>
<strong>Sasaran Pembaca:</strong> Mahasiswa teknik mesin, mekatronika, dan otomasi tingkat lanjut serta insinyur kendali praktisi yang telah menguasai fungsi alih, PID, dan analisis domain frekuensi dasar.<br>
<strong>Tujuan Utama:</strong> Membekali pembaca pemahaman konseptual dan komputasional tentang keterbatasan kendali klasik, perancangan kendali optimal LQR beserta pemilihan matriks bobot $Q, R$ dan aturan Bryson, perbandingan <em>pole placement</em> versus LQR, prinsip kendali robust berbasis fungsi sensitivitas $S/T$ dan orientasi $H_\infty$, serta <em>gain scheduling</em> dan pengantar kendali adaptif model-reference (MRAC).</p>

<p><strong>Batas Cakupan:</strong> Keterbatasan kendali klasik pada sistem MIMO dan multi-sasaran; model ruang keadaan untuk kendali modern; keterkendalian dan keteramatan; <em>pole placement</em> dan pengamat keadaan; formulasi LQR, persamaan Riccati aljabar (ARE), aturan Bryson, dan margin kestabilan terjamin; perbandingan kinerja dan energi antara <em>pole placement</em> dan LQR; pelacakan referensi dengan aksi integral; ketidakpastian model, fungsi sensitivitas $S$ dan $T$, syarat kestabilan robust multiplikatif, dan orientasi $H_\infty$; <em>gain scheduling</em> dan pengantar MRAC serta STR; perbandingan kompleksitas implementasi dan arah lanjutan. <strong>TIDAK</strong> membahas derivasi matematis penuh $H_\infty$ dan optimasi konveks LMI, teori identifikasi rekursif RLS mendalam, kendali prediktif model (MPC) dan sistem nonlinier/cerdas penuh (milik Buku 80), maupun struktur loop proses industri seperti kaskade dan <em>feedforward</em> (milik Buku 79).</p>

<p><strong>Daftar Pustaka Kunci (Terverifikasi):</strong><br>
[S1] Ogata, K. (2010). <em>Modern Control Engineering</em> (5th ed.). Prentice Hall / Pearson. ISBN 978-0-13-615673-4.<br>
[S2] &Aring;str&ouml;m, K. J., &amp; Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press. ISBN 978-0-691-19398-4.<br>
[S3] Skogestad, S., &amp; Postlethwaite, I. (2005). <em>Multivariable Feedback Control: Analysis and Design</em> (2nd ed.). Wiley. ISBN 978-0-470-01168-3.<br>
[S4] &Aring;str&ouml;m, K. J., &amp; Wittenmark, B. (2008). <em>Adaptive Control</em> (2nd Dover ed.). Dover Publications. ISBN 978-0-486-46278-3.</p>

<details>
<summary><h2>Bab 1: Batas Kendali Klasik dan Motivasi Kendali Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan titik jenuh pendekatan fungsi alih SISO klasik pada masalah rekayasa mekanik modern dan menetapkan alasan peralihan ke ruang keadaan, LQR, robust, dan adaptif [S1][S2].</p>
  <details>
  <summary><h3>A. Kendali SISO versus sistem mekanik MIMO berkopling</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi interaksi silang antar-kanal masukan dan keluaran pada plant mekanik multimasuk-multikeluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sistem SISO terisolasi dari sistem MIMO berkopling dan mengidentifikasi mengapa desain loop tunggal independen gagal menjaga kestabilan.</p>
  <h4>Poin bahasan</h4><p>Ciri plant SISO dibandingkan MIMO; matriks fungsi alih $G(s)$ berukuran $p \times m$; contoh kopling mekanik lengan robot dua-derajat-kebebasan dan suspensi aktif kendaraan; keterbatasan metode Bode dan <em>root locus</em> tunggal [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor masukan $u(t) \in \mathbb{R}^m$; vektor keluaran $y(t) \in \mathbb{R}^p$; matriks transfer $G(s)$ dengan elemen silang $G_{ij}(s) \neq 0$ untuk $i \neq j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun persamaan gerak linierisasi untuk tiap aktuator dan sensor. 2. Kelompokkan dalam matriks $G(s)$ dan periksa besar elemen luar-diagonal terhadap diagonal utama. 3. Simulasikan efek gangguan pada kanal 1 terhadap respons kanal 2 untuk menilai kebutuhan kendali multivariabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada platform dua-poros dengan $|G_{12}(j1)| = 0{,}6$ dan $|G_{11}(j1)| = 1{,}0$, rasio kopling mencapai $0{,}60$. Latihan: bila elemen silang $G_{21}$ memiliki magnitudo $0{,}4$ terhadap $G_{22}=1{,}0$, tentukan rasio kopling pada kanal 2. (Kunci: $0{,}40$, sehingga loop tunggal berisiko saling mengganggu.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan <em>Relative Gain Array</em> (RGA) lengkap untuk kendali proses (dirujuk ke Buku 79).</p>
  <h4>Keterkaitan</h4><p>Membangun fondasi kebutuhan ruang keadaan pada Bab 2 dan LQR multivariabel pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dua pengendali PID terpisah selalu stabil ketika masing-masing loop terisolasi stabil.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan spesifikasi domain frekuensi tunggal terhadap optimasi energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa PID dan kompensator klasik tidak secara eksplisit meminimalkan konsumsi daya aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan ketegangan antara kecepatan respons dan usaha kendali $u(t)$ yang tidak terkelola langsung pada perancangan klasik.</p>
  <h4>Poin bahasan</h4><p>Kaitan overshoot dan waktu mantap dengan puncak torsi motor; fenomena saturasi aktuator akibat penguatan tinggi; ketiadaan fungsi biaya eksplisit pada <em>root locus</em> klasik; motivasi indeks kinerja kuadratik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Usaha kendali $u(t)$ (V atau N&middot;m); batas saturasi $u_{\max}$; energi kendali terintegrasi $E_u = \int_0^T u^2(t)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan target waktu mantap $t_s$ pada plant motor DC. 2. Naikkan penguatan proporsional hingga $t_s$ tercapai lalu ukur puncak $u(t)$. 3. Bandingkan nilai puncak terhadap $u_{\max}$ untuk mengidentifikasi kebutuhan fungsi biaya optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah aktuator $u_{\max} = 10\text{ V}$ yang diberi sinyal perintah puncak $18\text{ V}$ mengalami saturasi sebesar $8\text{ V}$ ($80\%$ di atas batas). Latihan: hitung kelebihan persentase bila perintah puncak mencapai $12{,}5\text{ V}$. (Kunci: $25\%$ di atas batas $10\text{ V}$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan <em>anti-windup</em> terperinci untuk PID (dibahas pada Buku 74).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke formulasi biaya kuadratik $J$ pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan bandwidth loop secara agresif di atas kertas tanpa memeriksa batas tegangan dan arus aktuator fisik.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpekaan klasik terhadap pembatalan pole-zero tidak stabil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperlihatkan bahaya mode internal tersembunyi akibat penyederhanaan aljabar pada fungsi alih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi mode internal tidak stabil yang tidak tampak pada peta masukan-keluaran $G(s)$.</p>
  <h4>Poin bahasan</h4><p>Asumsi kondisi awal nol pada transformasi Laplace; pembatalan pole-zero di paruh kanan bidang-$s$; kestabilan internal dibandingkan kestabilan BIBO; keunggulan representasi ruang keadaan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pole $p$ dengan $\operatorname{Re}(p) \gt 0$ (tidak stabil); zero $z = p$; mode internal $e^{pt}$ yang tumbuh tanpa batas meski keluaran $y(t)$ tampak terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis fungsi alih pengendali $C(s)$ dan plant $P(s)$ secara terpisah tanpa pembatalan. 2. Hitung keempat fungsi transfer loop tertutup ($T, CS, PS, S$). 3. Pastikan seluruh pole dari keempat fungsi transfer berada di paruh kiri bidang-$s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $P(s) = \frac{1}{s-1}$ dan $C(s) = \frac{s-1}{s+2}$, produk loop terbuka $P(s)C(s) = \frac{1}{s+2}$ serta $T(s) = \frac{1}{s+3}$ dan $C(s)S(s) = \frac{s-1}{s+3}$ tampak stabil, namun fungsi transfer gangguan masukan $P(s)S(s) = \frac{s+2}{(s-1)(s+3)}$ tetap memiliki kutub tidak stabil di $s=1$ sehingga sistem tidak stabil secara internal. Latihan: sebutkan syarat kestabilan internal untuk pasangan $P(s)$ dan $C(s)$. (Kunci: tidak boleh ada pembatalan pole-zero di $\operatorname{Re}(s) \ge 0$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi koprim penuh pada domain frekuensi.</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep keterkendalian dan keteramatan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan faktor $(s-a)/(s-a)$ sebelum memeriksa lokasi kutub terhadap sumbu imajiner.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan ketahanan terhadap ketidakpastian parameter mekanik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan mengapa model nominal tunggal sering meleset di lapangan akibat perubahan massa, gesekan, dan kekakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan sumber ketidakpastian parameter mekanik yang menuntut pendekatan kendali robust atau adaptif.</p>
  <h4>Poin bahasan</h4><p>Variasi beban payload robot; degradasi bantalan dan perubahan redaman viskos; mode fleksibel frekuensi tinggi yang tidak dimodelkan; perbedaan robust (pengendali tetap) versus adaptif (pengendali berubah) [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter nominal $\theta_0$; rentang ketidakpastian $\theta \in [\theta_{\min}, \theta_{\max}]$; deviasi relatif $\delta = (\theta - \theta_0)/\theta_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi parameter fisik utama (massa $m$, redaman $b$, kekakuan $k$). 2. Ukur atau perkirakan rentang variasi operasi sepanjang umur pakai. 3. Pilih antara kendali robust (jika variasi cepat/kecil-menengah) atau adaptif (jika variasi besar dan lambat).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika massa payload bervariasi dari $2\text{ kg}$ (nominal) hingga $3\text{ kg}$, deviasi relatifnya adalah $+50\%$. Latihan: hitung deviasi relatif jika kekakuan pegas turun dari $400\text{ N/m}$ menjadi $300\text{ N/m}$. (Kunci: $-25\%$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas identifikasi sistem eksperimental berbasis FFT (dirujuk ke disiplin pemodelan).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12 (ketidakpastian model) dengan Bab 16–18 (<em>gain scheduling</em> dan adaptif).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu simulasi nominal tanpa menguji kondisi ekstrem beban minimum dan maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan buku dan pembagian peran paradigma modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memosisikan LQR, robust, dan adaptif pada satu kerangka keputusan teknik yang utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan setiap paradigma kendali pada kebutuhan masalah yang tepat berdasarkan dinamika plant dan ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Posisi LQR untuk optimasi trade-off keadaan-energi; posisi <em>robust</em> ($S/T$, $H_\infty$) untuk jaminan kestabilan di bawah ketidakpastian; posisi <em>gain scheduling</em> dan MRAC untuk perubahan titik kerja; batas menuju MPC/Buku 80 [S1][S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Paradigma: Klasik (PID/Lead-Lag), Optimal (LQR), Robust ($H_\infty$), Adaptif (MRAC/STR), Prediktif (MPC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah model linear nominal akurat dan apakah batasan energi ketat (arahkan ke LQR). 2. Periksa besar ketidakpastian tak terukur (arahkan ke robust). 3. Periksa perubahan titik kerja yang dapat diukur atau lambat (arahkan ke <em>gain scheduling</em>/adaptif).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kendaraan otonom dengan kecepatan berubah dari $10\text{ m/s}$ ke $30\text{ m/s}$ dan kecepatan terukur, pendekatan paling praktis adalah <em>gain scheduling</em>. Latihan: pilih paradigma utama untuk plant linier nominal presisi tinggi yang harus meminimalkan energi baterai. (Kunci: LQR.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur kendali berlapis pabrik maupun kecerdasan buatan (Buku 80).</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan navigasi menuju Bab 6–10 (LQR), Bab 12–15 (robust), dan Bab 16–18 (adaptif).</p>
  <h4>Kesalahan umum</h4><p>Memilih metode paling rumit (misalnya adaptif penuh) padahal variasi plant kecil dan dapat diatasi LQR atau PID robust.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Ruang Keadaan untuk Analisis Desain Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan representasi matriks $A, B, C, D$ sebagai bahasa kerja utama untuk seluruh perancangan LQR, pengamat, dan kendali robust [S1][S2].</p>
  <details>
  <summary><h3>A. Persamaan keadaan dan keluaran linear invarian waktu (LTI)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menulis ulang dinamika mekanik ke bentuk standar $\dot{x} = Ax + Bu$ dan $y = Cx + Du$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan matriks $A, B, C, D$ beserta dimensi masing-masing untuk sistem mekanik linier.</p>
  <h4>Poin bahasan</h4><p>Vektor keadaan $x(t)$ (posisi, kecepatan, arus); matriks dinamika $A$, masukan $B$, keluaran $C$, umpan langsung $D$; arti fisik dimensi tiap matriks [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$x \in \mathbb{R}^n$, $u \in \mathbb{R}^m$, $y \in \mathbb{R}^p$; $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n \times m}$, $C \in \mathbb{R}^{p \times n}$, $D \in \mathbb{R}^{p \times m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih variabel keadaan yang mewakili penyimpan energi bebas. 2. Nyatakan turunan orde satu setiap keadaan sebagai kombinasi linear keadaan dan masukan. 3. Susun koefisien ke matriks $A, B, C, D$ lalu verifikasi dimensi perkalian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk integrator ganda $\ddot{q} = u$ dengan $x = [q, \dot{q}]^T$ dan $y = q$, diperoleh $A = \begin{bmatrix}0 & 1\\0 & 0\end{bmatrix}$, $B = \begin{bmatrix}0\\1\end{bmatrix}$, $C = [1\; 0]$, $D = 0$. Latihan: sebutkan ukuran matriks $B$ jika ada $n=4$ keadaan dan $m=2$ aktuator. (Kunci: $4 \times 2$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem waktu-diskrit $x[k+1] = A_d x[k] + B_d u[k]$ secara rinci (fokus buku ini waktu-kontinu).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk Bab 3 (keterkendalian) dan Bab 6 (LQR).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan variabel dependen sebagai keadaan sehingga dimensi $n$ membesar tidak perlu dan menyebabkan singularitas.</p>
  </details>
  <details>
  <summary><h3>B. Konversi dari fungsi alih ke ruang keadaan dan sebaliknya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan representasi domain frekuensi klasik dengan matriks ruang keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi $G(s)$ ke bentuk kanonik terkendali dan menghitung $G(s) = C(sI - A)^{-1}B + D$.</p>
  <h4>Poin bahasan</h4><p>Hubungan fungsi alih dengan resolven $(sI-A)^{-1}$; bentuk kanonik terkendali (<em>controllable canonical form</em>); tidak uniknya realisasi ruang keadaan akibat transformasi keserupaan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$G(s) = C(sI - A)^{-1}B + D$; transformasi keserupaan $\bar{x} = Tx$ dengan $T$ non-singular menghasilkan $\bar{A}=TAT^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan persamaan karakteristik penyebut $G(s)$ untuk mengisi baris terakhir matriks $A$ kanonik. 2. Isi $B = [0,\dots,0,1]^T$ dan koefisien pembilang pada $C$. 3. Verifikasi kembali dengan menghitung $C(sI-A)^{-1}B + D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A = [-1], B = [1], C = [1], D = [0]$, diperoleh $G(s) = (s+1)^{-1}$. Latihan: hitung $G(s)$ bila $A = [-2], B = [3], C = [1], D = [0]$. (Kunci: $G(s) = \frac{3}{s+2}$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritme reduksi keseimbangan terpotong (<em>balanced truncation</em>) orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membandingkan margin frekuensi LQR pada Bab 8 dan fungsi sensitivitas $S/T$ pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa mengubah basis keadaan tidak mengubah nilai eigen $A$ maupun fungsi alih masukan-keluaran.</p>
  </details>
  <details>
  <summary><h3>C. Nilai eigen, mode alami, dan kestabilan asimtotik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan lokasi nilai eigen matriks $A$ terhadap perilaku respons transien sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kestabilan internal sistem LTI berdasarkan bagian riil seluruh nilai eigen matriks $A$.</p>
  <h4>Poin bahasan</h4><p>Persamaan karakteristik $\det(\lambda I - A) = 0$; hubungan nilai eigen dengan pole loop terbuka; syarat kestabilan asimtotik $\operatorname{Re}(\lambda_i) \lt 0$; kasus nilai eigen kembar dan imajiner murni [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen $\lambda_i \in \mathbb{C}$; matriks transisi keadaan $e^{At}$; frekuensi alami $\omega_n = |\lambda_i|$ dan rasio redaman $\zeta = -\operatorname{Re}(\lambda_i)/|\lambda_i|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk polinomial karakteristik $\det(\lambda I - A) = 0$. 2. Hitung akar-akar $\lambda_1,\dots,\lambda_n$. 3. Periksa tanda $\operatorname{Re}(\lambda_i)$ untuk mengklasifikasikan stabil asimtotik, marginal, atau tidak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada LQR integrator ganda dengan $k_1 = 1{,}0000, k_2 = 1{,}4142$, diperoleh polinomial $\lambda^2 + 1{,}4142\lambda + 1 = 0$ dengan $\omega_n = 1{,}0000\text{ rad/s}$ dan $\zeta = 0{,}7071$. Latihan: hitung $\omega_n$ jika polinomial karakteristik $\lambda^2 + 2{,}8284\lambda + 4 = 0$. (Kunci: $\omega_n = 2{,}0000\text{ rad/s}$ dan $\zeta = 0{,}7071$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriteria kestabilan Lyapunov nonlinier penuh (hanya pengantar Lyapunov linear untuk LQR dan MRAC).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi kutub loop tertutup $A - BK$ pada Bab 4, 7, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem stabil hanya karena semua elemen diagonal matriks $A$ bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>D. Linierisasi lokal di sekitar titik kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah dinamika mekanik nonlinier di sekitar titik kerja menjadi model LTI lokal melalui matriks Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks Jacobian $A$ dan $B$ pada titik kesetimbangan $(x_e, u_e)$.</p>
  <h4>Poin bahasan</h4><p>Definisi titik kesetimbangan $f(x_e, u_e) = 0$; ekspansi deret Taylor orde pertama; contoh pendulum terbalik dan suspensi nonlinier; batas keabsahan model linear lokal [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi keadaan $\delta x = x - x_e$; deviasi masukan $\delta u = u - u_e$; $A = \left.\frac{\partial f}{\partial x}\right|_{x_e,u_e}$ dan $B = \left.\frac{\partial f}{\partial u}\right|_{x_e,u_e}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari $(x_e, u_e)$ yang membuat $\dot{x} = 0$. 2. Hitung turunan parsial fungsi $f$ terhadap setiap komponen $x$ dan $u$. 3. Evaluasi Jacobian di $(x_e, u_e)$ dan nyatakan daerah operasi validitasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk persamaan $\dot{x} = -x^2 + u$ di titik kesetimbangan $x_e = 1, u_e = 1$, diperoleh $A = -2x_e = -2$ dan $B = 1$. Latihan: hitung nilai $A$ bila titik kerja berpindah ke $x_e = 3, u_e = 9$. (Kunci: $A = -6$, $B = 1$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol umpan balik linierisasi eksak (<em>feedback linearization</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembuatan tabel model lokal untuk <em>gain scheduling</em> pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan matriks Jacobian di satu titik kerja untuk simpangan sudut besar tempat suku $\sin\theta \approx \theta$ tidak lagi akurat.</p>
  </details>
  <details>
  <summary><h3>E. Penskalaan variabel keadaan dan satuan fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyeragamkan magnitudo variabel keadaan agar perhitungan numerik Riccati dan aturan Bryson tidak bias satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menormalkan variabel keadaan terhadap nilai operasi maksimumnya sehingga setiap elemen berorde $O(1)$.</p>
  <h4>Poin bahasan</h4><p>Bahaya perbedaan satuan (mm vs m, rad vs der); dampak pada kondisi numerik matriks; hubungan langsung penskalaan dengan aturan Bryson pada matriks $Q$ dan $R$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor skala $x_{i,\max}$ dan $u_{j,\max}$; keadaan ternormalisasi $\tilde{x}_i = x_i / x_{i,\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan batas operasi wajar $x_{i,\max}$ untuk setiap keadaan dan $u_{j,\max}$ untuk tiap aktuator. 2. Definisikan matriks diagonal skala $D_x = \operatorname{diag}(x_{i,\max})$. 3. Transformasikan model menjadi $\tilde{A} = D_x^{-1}AD_x$ dan $\tilde{B} = D_x^{-1}BD_u$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batas posisi $x_{1,\max} = 0{,}05\text{ m}$ dan kecepatan $x_{2,\max} = 0{,}5\text{ m/s}$, rasio bobot alami $(x_{2,\max}/x_{1,\max})^2 = 100$. Latihan: hitung rasio bobot yang sama jika posisi dinyatakan dalam milimeter ($50\text{ mm}$) dan kecepatan tetap $\text{m/s}$. (Kunci: $(0{,}5/50)^2 = 10^{-4}$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi angka kondisi (<em>condition number</em>) skala-SVD penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung ke aturan Bryson pada Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $Q = I$ secara membabi buta pada vektor keadaan yang mencampur posisi dalam meter dan sudut dalam miliradian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Keterkendalian, Keteramatan, dan Realisasi Minimal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan syarat struktural apakah seluruh keadaan dapat dikendalikan oleh aktuator dan direkonstruksi oleh sensor sebelum merancang pengendali modern [S1][S2].</p>
  <details>
  <summary><h3>A. Matriks keterkendalian dan uji peringkat Kalman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan secara aljabar apakah masukan $u(t)$ dapat mengarahkan vektor keadaan $x(t)$ ke nilai tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks keterkendalian $\mathcal{C}$ dan menilai keterkendalian penuh pasangan $(A, B)$.</p>
  <h4>Poin bahasan</h4><p>Arti fisik keterkendalian; susunan matriks Kalman $\mathcal{C}$; syarat peringkat penuh $\operatorname{rank}(\mathcal{C}) = n$; interpretasi determinan saat $m=1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{C} = [B \; AB \; A^2B \; \dots \; A^{n-1}B] \in \mathbb{R}^{n \times nm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung perkalian matriks $AB, A^2B,\dots, A^{n-1}B$. 2. Susun berdampingan membentuk $\mathcal{C}$. 3. Uji apakah $\operatorname{rank}(\mathcal{C}) = n$ (untuk $m=1$, cukup periksa $\det(\mathcal{C}) \neq 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk integrator ganda $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}, B=\begin{bmatrix}0\\1\end{bmatrix}$, diperoleh $\mathcal{C}=\begin{bmatrix}0&1\\1&0\end{bmatrix}$ dengan $\det(\mathcal{C})=-1 \neq 0$ (terkendali penuh). Latihan: uji keterkendalian jika $A=\begin{bmatrix}-1&0\\0&-2\end{bmatrix}, B=\begin{bmatrix}1\\0\end{bmatrix}$. (Kunci: $\mathcal{C}=\begin{bmatrix}1&-1\\0&0\end{bmatrix}$, peringkat 1 &lt; 2, tidak terkendali.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks Gramian keterkendalian kontinu $W_c$ untuk sistem berdimensi sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat cukup keberadaan solusi <em>pole placement</em> pada Bab 4 dan solusi ARE LQR pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan nilai determinan numerik kecil seperti $10^{-14}$ tanpa memeriksa nilai singular matriks $\mathcal{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Matriks keteramatan dan uji dualitas sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan apakah riwayat keluaran sensor $y(t)$ cukup untuk memulihkan seluruh keadaan internal $x(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk matriks keteramatan $\mathcal{O}$ dan mengevaluasi kecukupan penempatan sensor.</p>
  <h4>Poin bahasan</h4><p>Arti fisik keteramatan; susunan matriks $\mathcal{O}$; prinsip dualitas $(A, C)$ dengan $(A^T, C^T)$; contoh mekanik ketika hanya kecepatan yang diukur [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{O} = [C^T \; (CA)^T \; \dots \; (CA^{n-1})^T]^T \in \mathbb{R}^{pn \times n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $CA, CA^2,\dots, CA^{n-1}$. 2. Tumpuk baris-baris tersebut membentuk $\mathcal{O}$. 3. Verifikasi $\operatorname{rank}(\mathcal{O}) = n$ untuk memastikan seluruh keadaan dapat diamati.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk integrator ganda dengan sensor posisi $C=[1\;0]$, $\mathcal{O}=\begin{bmatrix}1&0\\0&1\end{bmatrix}$ (peringkat 2, teramati). Jika hanya kecepatan yang diukur $C=[0\;1]$, $CA=[0\;0]$ sehingga $\operatorname{rank}(\mathcal{O})=1$ (posisi tidak teramati). Latihan: tentukan apakah pasangan $A=[-1], C=[2]$ teramati. (Kunci: $\mathcal{O}=[2]$, peringkat 1, teramati.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi lokasi sensor berbasis Gramian keteramatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perancangan pengamat keadaan (<em>observer</em>) pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membeli sensor lebih sedikit untuk menghemat biaya tanpa menguji keteramatan posisi awal sistem.</p>
  </details>
  <details>
  <summary><h3>C. Keterstabilan (<em>stabilizability</em>) dan keterdeteksian (<em>detectability</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melonggarkan syarat keterkendalian dan keteramatan penuh pada mode yang sudah stabil secara alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan syarat ketat (terkendali/teramati) dari syarat longgar (terstabilkan/terdeteksi) yang cukup bagi LQR.</p>
  <h4>Poin bahasan</h4><p>Definisi mode tak terkendali stabil vs tak stabil; syarat PBH (<em>Popov-Belevitch-Hautus</em>) konseptual; ketercukupan keterstabilan dan keterdeteksian untuk solusi ARE unik [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan $(A,B)$ terstabilkan jika seluruh mode tak terkendali memiliki $\operatorname{Re}(\lambda_i) \lt 0$; pasangan $(A,C)$ terdeteksi jika seluruh mode tak teramati memiliki $\operatorname{Re}(\lambda_i) \lt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dekomposisi nilai eigen $A$ menjadi mode terkendali dan tak terkendali. 2. Periksa lokasi bagian riil setiap mode yang tak terkendali. 3. Jika seluruhnya di paruh kiri bidang-$s$, nyatakan $(A,B)$ terstabilkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem dengan $A=\operatorname{diag}(-1, -2)$, $B=[1, 0]^T$ tidak terkendali penuh, tetapi mode tak terkendalinya berada di $\lambda=-2 \lt 0$ sehingga tetap terstabilkan. Latihan: apakah sistem dengan mode tak terkendali di $\lambda=+1$ terstabilkan? (Kunci: tidak, karena mode tak terkendali berada di paruh kanan bidang-$s$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian formal lema Lyapunov untuk keterstabilan.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada syarat eksistensi solusi ARE di Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menolak model yang memuat mode stabil tak teramati padahal LQR dengan $Q=C^TC$ tetap memiliki solusi stabil unik.</p>
  </details>
  <details>
  <summary><h3>D. Realisasi minimal dan penghapusan mode redundan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami hubungan antara pembatalan pole-zero dan dimensi keadaan terkecil yang merepresentasikan $G(s)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan suatu model ruang keadaan bukan realisasi minimal berdasarkan uji Kalman.</p>
  <h4>Poin bahasan</h4><p>Syarat realisasi minimal (terkendali sekaligus teramati); kaitan dengan derajat McMillan; bahaya mode tidak stabil tersembunyi akibat model berlebih [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Realisasi $(A,B,C,D)$ minimal jika dan hanya jika $\operatorname{rank}(\mathcal{C}) = \operatorname{rank}(\mathcal{O}) = n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan uji peringkat $\mathcal{C}$ dan $\mathcal{O}$ pada model awal. 2. Identifikasi subruang yang tidak terkendali atau tidak teramati. 3. Pangkas hanya jika yakin mode tersebut stabil dan tidak relevan secara fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Model $G(s)=\frac{s+2}{(s+2)(s+5)}$ memiliki orde 2 jika tidak disederhanakan, namun realisasi minimalnya hanya berorde 1 ($A=-5, B=1, C=1$). Latihan: berapa orde realisasi minimal dari $G(s)=\frac{1}{s+3}$? (Kunci: orde 1.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritme dekomposisi Kalman 4-blok secara simbolik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan pembatalan pole-zero pada Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan model secara otomatis tanpa memeriksa apakah mode yang terbuang memiliki eksitasi awal atau gangguan eksternal.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi praktis pada pemilihan aktuator dan sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan uji peringkat aljabar ke keputusan tata letak perangkat keras mekatronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kualitas keterkendalian/keteramatan secara kuantitatif menggunakan nilai singular, bukan sekadar ya/tidak.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan uji biner <em>rank</em>; derajat keterkendalian melalui nilai singular terkecil $\sigma_{\min}(\mathcal{C})$; contoh praktis pemilihan encoder vs takometer pada poros transmisi [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kondisi $\kappa(\mathcal{C}) = \sigma_{\max}(\mathcal{C}) / \sigma_{\min}(\mathcal{C})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung nilai singular dari $\mathcal{C}$ dan $\mathcal{O}$ setelah penskalaan keadaan. 2. Periksa rasio $\kappa$; nilai yang sangat besar menandakan mode hampir tidak terkendali/teramati. 3. Evaluasi ulang posisi atau kapasitas aktuator/sensor sebelum mendesain LQR.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\sigma_{\max}(\mathcal{C})=10$ dan $\sigma_{\min}(\mathcal{C})=0{,}01$, maka $\kappa=1000$ yang menandakan satu arah keadaan membutuhkan energi aktuasi sangat besar. Latihan: hitung $\kappa$ bila $\sigma_{\max}=5$ dan $\sigma_{\min}=0{,}5$. (Kunci: $\kappa=10$, kondisi numerik jauh lebih baik.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanisme transmisi roda gigi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kewaspadaan pemilihan bobot $Q, R$ pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan uji peringkat pada matriks mentah belum terskala lalu salah mengira sistem tidak terkendali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penempatan Kutub (Pole Placement) dengan Umpan Balik Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun teknik klasik ruang keadaan untuk memindahkan kutub loop tertutup $A - BK$ ke lokasi sasaran yang diinginkan sebagai pembanding langsung LQR [S1][S2].</p>
  <details>
  <summary><h3>A. Hukum umpan balik keadaan penuh $u = -Kx$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis struktur loop tertutup ketika seluruh keadaan diukur dan dikalikan matriks penguatan $K$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan dinamika loop tertutup $\dot{x} = (A - BK)x$ dan menyatakan tujuan regulasi ke nol.</p>
  <h4>Poin bahasan</h4><p>Struktur regulator $u(t) = -Kx(t)$; efek pergeseran nilai eigen dari $A$ ke $A - BK$; perbedaan regulasi (ke nol) dengan pelacakan referensi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks penguatan umpan balik keadaan $K \in \mathbb{R}^{m \times n}$; matriks loop tertutup $A_{\text{cl}} = A - BK$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan $u = -Kx$ ke $\dot{x} = Ax + Bu$. 2. Kelompokkan suku menjadi $A_{\text{cl}} = A - BK$. 3. Hitung nilai eigen $A_{\text{cl}}$ untuk mengevaluasi kecepatan dan redaman respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem skalar $\dot{x} = -x + u$, jika $K = 1{,}0000$, maka $A_{\text{cl}} = -1 - 1 = -2{,}0000$. Latihan: hitung kutub loop tertutup bila $K = 2{,}3166$ pada sistem yang sama. (Kunci: $A_{\text{cl}} = -3{,}3166$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penambahan referensi $r(t)$ (dibahas pada Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi struktur dasar hukum kendali yang juga dipakai LQR pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda menjadi $u = +Kx$ sehingga memindahkan kutub ke arah tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan penguatan $K$ dengan formula Ackermann</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung vektor baris $K$ untuk sistem SISO secara langsung dari polinomial karakteristik sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan $K$ menggunakan formula Ackermann untuk plant orde dua dan orde tiga.</p>
  <h4>Poin bahasan</h4><p>Prasyarat keterkendalian $(A, B)$; pembentukan polinomial target $\alpha_c(s)$; evaluasi matriks $\alpha_c(A)$; implementasi cepat dengan <code>place</code>/<code>acker</code> [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Formula Ackermann: $K = [0\;0\;\dots\;1]\,\mathcal{C}^{-1}\,\alpha_c(A)$ dengan $\alpha_c(s) = \prod_{i=1}^n (s - p_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan lokasi kutub sasaran $p_1,\dots,p_n$ dari spesifikasi $\zeta$ dan $\omega_n$. 2. Susun polinomial $\alpha_c(s)$ dan hitung matriks $\alpha_c(A)$. 3. Kalikan $[0\;\dots\;1]\mathcal{C}^{-1}\alpha_c(A)$ untuk memperoleh $K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada integrator ganda, untuk kutub yang menghasilkan $\alpha_c(s) = s^2 + 2s + 2$ ($\omega_n=1{,}4142, \zeta=0{,}7071$), diperoleh $K = [2\;2]$. Latihan: tentukan $K = [k_1\; k_2]$ pada integrator ganda agar $\alpha_c(s) = s^2 + 2{,}8284s + 4$. (Kunci: $k_1 = 4{,}0000$, $k_2 = 2{,}8284$.)</p>
  <h4>Batas Cakupan</h4><p>Formula Ackermann tidak berlaku langsung untuk sistem MIMO ($m \gt 1$) dan rentan eror numerik untuk $n \gt 10$.</p>
  <h4>Keterkaitan</h4><p>Akan dibandingkan dengan penguatan optimal LQR untuk lokasi kutub yang sama pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai `acker` pada plant orde tinggi sehingga hasil numerik melenceng akibat invers matriks $\mathcal{C}$ yang buruk kondisinya.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan lokasi kutub sasaran dari spesifikasi transien</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan target waktu mantap dan overshoot ke pasangan kutub dominan di bidang-$s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pasangan kutub kompleks konjugat sasaran berdasarkan $M_p$ dan $t_s$ serta menempatkan kutub tambahan.</p>
  <h4>Poin bahasan</h4><p>Korelasi $\zeta$ dengan overshoot persen; korelasi $\sigma = \zeta\omega_n$ dengan $t_s$ ($2\%$); aturan kutub tak dominan 5–10 kali lebih cepat; konsekuensi energi bila kutub ditempatkan terlalu jauh ke kiri [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_s(2\%) \approx \frac{4}{\zeta\omega_n}$; $M_p = \exp\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversikan target $M_p$ menjadi rasio redaman $\zeta$. 2. Hitung $\omega_n$ dari target $t_s$. 3. Bentuk pasangan kutub $p_{1,2} = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$ dan periksa apakah $K$ yang dihasilkan tidak melampaui $u_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\zeta = 0{,}7071$ dan $\omega_n = 2{,}0000\text{ rad/s}$, bagian riil adalah $-1{,}4142$ sehingga estimasi $t_s(2\%) \approx 4 / 1{,}4142 = 2{,}83\text{ s}$. Latihan: hitung estimasi $t_s(2\%)$ jika $\omega_n$ diturunkan menjadi $1{,}0000\text{ rad/s}$ pada $\zeta$ yang sama. (Kunci: $t_s \approx 5{,}66\text{ s}$.)</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi orde dua tidak berlaku tepat bila terdapat zero dekat sumbu imajiner.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal diskusi subjektivitas pemilihan kutub versus optimalitas LQR pada Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Memilih kutub sangat jauh ke kiri demi waktu mantap milidetik tanpa menyadari besarnya lonjakan penguatan $K$.</p>
  </details>
  <details>
  <summary><h3>D. Kebebasan desain pada sistem MIMO (<em>eigenstructure assignment</em> pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa matriks $K$ pada sistem MIMO tidak unik meski seluruh kutub sudah ditentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali adanya derajat kebebasan tambahan pada sistem multimasuk yang dapat dimanfaatkan untuk memilih arah vektor eigen atau meminimalkan energi.</p>
  <h4>Poin bahasan</h4><p>Non-keunikan $K$ saat $m \gt 1$; konsep umum penetapan nilai dan vektor eigen; alasan LQR sangat populer untuk sistem MIMO karena memilih $K$ secara unik [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m$ masukan dan $n$ keadaan, jumlah elemen $K$ adalah $mn$, sedangkan syarat kutub hanya menentukan $n$ persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan jumlah derajat kebebasan $mn$ terhadap jumlah nilai eigen $n$. 2. Identifikasi sisa parameter $(m-1)n$ yang bebas dipilih. 3. Manfaatkan optimasi LQR untuk menentukan seluruh $mn$ parameter secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem dengan $n=4$ keadaan dan $m=2$ aktuator, terdapat $8$ elemen di $K$ tetapi hanya $4$ nilai eigen sehingga ada $4$ derajat kebebasan tambahan. Latihan: berapa derajat kebebasan tambahan bila $n=6, m=3$? (Kunci: $6\times 3 - 6 = 12$ parameter.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritme numerik penempatan vektor eigen secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan konseptual LQR dibanding <em>pole placement</em> untuk robotika MIMO pada Bab 6 dan 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi fungsi `place` MIMO adalah satu-satunya pengendali yang mungkin untuk sekumpulan kutub tertentu.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan margin kestabilan pada <em>pole placement</em> sembarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperingatkan bahwa penempatan kutub yang tampak cepat tidak otomatis menjamin margin fasa dan margin penguatan yang baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji margin fasa (PM) dan margin penguatan (GM) hasil <em>pole placement</em> pada domain frekuensi.</p>
  <h4>Poin bahasan</h4><p>Tidak adanya jaminan PM/GM bawaan pada <em>pole placement</em>; kemungkinan kutub terlalu dekat dengan sumbu imajiner untuk nilai eigen tertentu atau sensitivitas puncak $S$ tinggi; kontras dengan jaminan LQR [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Loop terbuka kendali keadaan $L(s) = K(sI - A)^{-1}B$; syarat margin baik umumnya $\text{PM} \ge 45^\circ$–$60^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $K$ dengan <em>pole placement</em>. 2. Bentuk fungsi transfer loop terbuka $L(s) = K(sI-A)^{-1}B$. 3. Periksa Bode plot untuk membaca GM dan PM aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun seluruh kutub ditempatkan di $\operatorname{Re}(s) \le -2$, pembatalan tak sengaja dengan zero dekat dapat menurunkan PM di bawah $30^\circ$. Latihan: mengapa jaminan PM $\ge 60^\circ$ pada LQR penting dibanding <em>pole placement</em>? (Kunci: karena menjamin ketahanan terhadap keterlambatan fasa dan variasi gain hingga faktor 2 atau 0,5 secara teoretis.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan margin dengan <em>loop transfer recovery</em> (LTR) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung menuju Bab 7E (margin kestabilan LQR) dan Bab 13 (fungsi sensitivitas).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem otomatis robust hanya karena seluruh kutub tertutup berada jauh di paruh kiri bidang-$s$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengamat Keadaan (Observer) dan Prinsip Separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan kendala praktis ketika tidak semua variabel keadaan dapat diukur langsung oleh sensor fisik pada implementasi kendali modern [S1][S2].</p>
  <details>
  <summary><h3>A. Arsitektur pengamat Luenberger penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun estimasi keadaan $\hat{x}(t)$ secara daring dari sinyal masukan $u(t)$ dan keluaran terukur $y(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan dinamika kesalahan estimasi $\dot{e} = (A - LC)e$.</p>
  <h4>Poin bahasan</h4><p>Persamaan pengamat $\dot{\hat{x}} = A\hat{x} + Bu + L(y - C\hat{x})$; arti suku koreksi inovasi $y - C\hat{x}$; syarat keteramatan $(A, C)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi keadaan $\hat{x}(t)$; galat estimasi $e(t) = x(t) - \hat{x}(t)$; penguatan pengamat $L \in \mathbb{R}^{n \times p}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat salinan model plant di komputer dengan keadaan $\hat{x}$. 2. Tambahkan suku koreksi $L(y - C\hat{x})$. 3. Pilih matriks $L$ agar seluruh nilai eigen $A - LC$ berada di paruh kiri bidang-$s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem skalar $\dot{x} = -x + u, y = x$, jika $L = 4$, maka dinamika galat estimasi adalah $\dot{e} = (-1 - 4)e = -5e$ (meluruh 5 kali lebih cepat daripada plant). Latihan: tentukan $L$ agar galat estimasi memiliki kutub di $\lambda = -6$. (Kunci: $L = 5$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter Kalman (pengamat optimal stokastik) secara rinci; hanya dijelaskan sebagai dual stokastik LQR di pengantar.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan dualitas keteramatan dari Bab 3B untuk melengkapi umpan balik Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Memasang kutub pengamat terlalu lambat sehingga respons kendali tertunda oleh galat estimasi awal.</p>
  </details>
  <details>
  <summary><h3>B. Dualitas antara penempatan $K$ dan perancangan $L$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memakai ulang algoritme <em>pole placement</em> untuk merancang matriks pengamat $L$ melalui transpos matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah masalah penentuan $L$ pada $(A, C)$ menjadi masalah $K_o$ pada $(A^T, C^T)$.</p>
  <h4>Poin bahasan</h4><p>Kesamaan nilai eigen $A - LC$ dan $A^T - C^T L^T$; pemakaian fungsi `place(A.T, C.T, p_obs).T` di Python/MATLAB [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$L = K_o^T$ di mana $K_o$ menempatkan nilai eigen dari $A^T - C^T K_o$ pada lokasi kutub pengamat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Transpos pasangan matriks menjadi $(A^T, C^T)$. 2. Hitung $K_o$ agar nilai eigen $A^T - C^T K_o$ sesuai target. 3. Ambil $L = K_o^T$ sebagai penguatan pengamat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada integrator ganda dengan $C = [1\;0]$ dan polinomial galat $\lambda^2 + 6\lambda + 9$, diperoleh $L = [6\;9]^T$. Latihan: hitung $L$ jika target polinomial galat $\lambda^2 + 8\lambda + 16$. (Kunci: $L = [8\;16]^T$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengamat orde tereduksi (<em>reduced-order observer</em>).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konseptual ke pemakaian ARE ganda pada LQR/Kalman.</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan transpos balik $L = K_o^T$ sehingga dimensi perkalian $L(y - C\hat{x})$ gagal.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip separasi pada sistem LTI tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa kutub gabungan kendali dan pengamat terpisah menjadi dua himpunan yang saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks blok segitiga sistem gabungan $(x, e)$ dan mengonfirmasi nilai eigen gabungannya.</p>
  <h4>Poin bahasan</h4><p>Substitusi $u = -K\hat{x} = -K(x - e)$; bentuk matriks blok segitiga atas $2n \times 2n$; independensi nilai eigen $(A - BK)$ dan $(A - LC)$ untuk sistem LTI nominal [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\begin{bmatrix}\dot{x}\\\dot{e}\end{bmatrix} = \begin{bmatrix}A-BK & BK\\ 0 & A-LC\end{bmatrix} \begin{bmatrix}x\\e\end{bmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis persamaan tertutup dengan $u = -K\hat{x}$. 2. Kurangkan persamaan pengamat dari persamaan plant untuk memperoleh $\dot{e}$. 3. Verifikasi bahwa himpunan kutub gabungan adalah $\operatorname{eig}(A-BK) \cup \operatorname{eig}(A-LC)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kendali memiliki kutub $-1 \pm j1$ dan pengamat memiliki kutub $-5, -6$, maka sistem gabungan berorde 4 memiliki kutub $\{-1 \pm j1, -5, -6\}$. Latihan: sebutkan syarat model agar prinsip separasi berlaku eksak. (Kunci: model plant LTI nominal tanpa ketidakpastian parameter atau saturasi.)</p>
  <h4>Batas Cakupan</h4><p>Prinsip separasi tidak berlaku otomatis untuk sistem nonlinier atau saat saturasi aktuator terjadi.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi implementasi LQR berbasis pengamat (LQG) yang dibahas pada batas robust Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan margin kestabilan LQR tetap terjamin $60^\circ$ ketika digabungkan dengan pengamat sembarang.</p>
  </details>
  <details>
  <summary><h3>D. Kompromi kecepatan pengamat terhadap derau pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan biaya tersembunyi dari mempercepat pengamat terlalu tinggi ketika sinyal sensor mengandung derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rasio kecepatan kutub pengamat terhadap kutub kendali secara seimbang (umumnya $2\times$ hingga $5\times$).</p>
  <h4>Poin bahasan</h4><p>Penguatan $L$ yang besar memperkuat derau sensor $v(t)$ pada $\hat{x}$ dan $u$; trade-off kecepatan konvergensi galat awal vs kehalusan sinyal aktuator [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan $\rho = \frac{|\operatorname{Re}(\lambda_{\text{obs}})|}{|\operatorname{Re}(\lambda_{\text{ctrl}})|} \in [2, 5]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi frekuensi dan amplitudo derau sensor utama. 2. Atur kutub pengamat 2–5 kali lebih cepat dari kutub kendali dominan. 3. Simulasikan dengan injeksi derau putih pada $y$ untuk memeriksa riak sinyal $u$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kutub kendali berada di $-2\text{ rad/s}$, penempatan kutub pengamat pada $-6\text{ rad/s}$ memberikan rasio $\rho = 3$. Latihan: mengapa menempatkan pengamat pada $-100\text{ rad/s}$ ($\rho = 50$) buruk untuk aktuator servo? (Kunci: karena $L$ sangat besar akan memperkuat derau sensor frekuensi tinggi dan memicu panas/keausan aktuator.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi kovarians derau Gaussian $Q_n, R_n$ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke batasan fungsi sensitivitas komplementer $T$ pada frekuensi tinggi di Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengamat secepat mungkin tanpa menguji sinyal kendali $u(t)$ terhadap derau sensor nyata.</p>
  </details>
  <details>
  <summary><h3>E. Hilangnya jaminan margin LQR pada kombinasi LQG</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan peringatan terkenal Doyle (1978) bahwa LQR + filter Kalman tidak mewarisi margin kestabilan LQR penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa penempatan pengamat mengubah margin fasa loop terbuka aktual sistem LQG.</p>
  <h4>Poin bahasan</h4><p>Kontras jaminan margin LQR umpan balik keadaan penuh vs LQG; alasan historis lahirnya teori kendali robust $H_\infty$ dan LTR [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kendali keadaan penuh, $\text{PM} \ge 60^\circ$; pada LQG, margin dapat turun drastis tergantung plant dan bobot derau.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk fungsi transfer kompensator dinamis $K_{\text{obs}}(s) = K(sI - A + BK + LC)^{-1}L$. 2. Hitung loop terbuka $P(s)K_{\text{obs}}(s)$ di titik masukan plant. 3. Evaluasi GM dan PM aktual pada diagram Nyquist/Bode.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun LQR menjamin $\text{PM} \ge 60^\circ$, memasang pengamat tanpa memeriksa loop $P(s)K_{\text{obs}}(s)$ bisa menurunkan PM jauh di bawah $30^\circ$ pada plant non-minimum phase. Latihan: sebutkan pendekatan yang langsung mengoptimalkan ketidakpastian model sebagai jawaban atas kelemahan ini. (Kunci: kendali robust, misalnya $H_\infty$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur lengkap <em>Loop Transfer Recovery</em> (LTR).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi transisi dari Bab 6–10 (LQR) menuju Bab 12–15 (kendali robust).</p>
  <h4>Kesalahan umum</h4><p>Berasumsi bahwa kombinasi LQR dan pengamat Kalman otomatis selalu memiliki $\text{PM} \ge 60^\circ$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Formulasi Masalah Kendali Optimal Linear Kuadratik (LQR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun konsep optimasi kuadratik horizon tak hingga sebagai inti dari kendali optimal linear untuk sistem ruang keadaan [S1][S2].</p>
  <details>
  <summary><h3>A. Struktur fungsi biaya kuadratik horizon tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami makna fisik kedua suku integral dalam indeks kinerja $J$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis fungsi biaya LQR $J$ dan menafsirkan penalti keadaan terhadap penalti usaha kendali.</p>
  <h4>Poin bahasan</h4><p>Suku $x^TQx$ sebagai penalti energi simpangan keadaan; suku $u^TRu$ sebagai penalti energi aktuator; alasan pemakaian bentuk kuadratik (konveks, mulus, solusi analitik linear) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$J = \int_0^\infty \left(x^T(t)Qx(t) + u^T(t)Ru(t)\right)\,dt$ dengan $Q = Q^T \succeq 0$ dan $R = R^T \succ 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan vektor keadaan yang perlu diregulasi menuju nol. 2. Berikan matriks penalti $Q$ pada keadaan dan $R$ pada masukan. 3. Pastikan $Q$ simetris semidefinit positif dan $R$ simetris definit positif agar masalah terdefinisi baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem skalar $\dot{x} = -x + u$ dengan $q=1, r=1$ dan kondisi awal $x_0 = 2$, biaya optimal yang dicapai LQR adalah $J^* = p x_0^2 = 0{,}4142 \times 4 = 1{,}6569$. Latihan: hitung nilai $J^*$ untuk $x_0 = 3$ dengan $p = 0{,}4142$ yang sama. (Kunci: $J^* = 0{,}4142 \times 9 = 3{,}7278$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah horizon berhingga (LQR bergantung waktu $P(t)$).</p>
  <h4>Keterkaitan</h4><p>Meneruskan masalah efisiensi energi dari Bab 1B ke solusi Riccati pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan matriks $R$ yang semidefinit positif (singular) sehingga menuntut energi masukan tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Syarat definit positif pada matriks bobot $Q$ dan $R$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan alasan matematis dan fisik mengapa $Q \succeq 0$ cukup sedangkan $R \succ 0$ wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji sifat definit positif/semidefinit positif dari matriks $Q$ dan $R$ sebelum menyelesaikan ARE.</p>
  <h4>Poin bahasan</h4><p>Nilai eigen matriks simetris; risiko sinyal kendali tak terbatas jika $R$ tidak definit positif; hubungan $Q = C_q^TC_q$ dengan keterdeteksian pasangan $(A, C_q)$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q \succeq 0 \iff \lambda_i(Q) \ge 0$; $R \succ 0 \iff \lambda_i(R) \gt 0$ untuk seluruh $i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $Q$ dan $R$ simetris. 2. Hitung nilai eigen keduanya (atau uji minor utama untuk matriks kecil). 3. Verifikasi apakah $(A, Q^{1/2})$ terdeteksi agar seluruh mode tidak stabil benar-benar terhukum.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks $Q = \operatorname{diag}(1, 0)$ pada integrator ganda memiliki nilai eigen $1$ dan $0$ ($Q \succeq 0$), tetap sah karena posisi teramati dari $Q^{1/2} = [1\;0]$ dan pasangan $(A, Q^{1/2})$ teramati. Latihan: apakah $R = \operatorname{diag}(1, 0)$ sah untuk LQR dua masukan? (Kunci: tidak sah karena masukan kedua tidak dihukum dan $R^{-1}$ tidak ada.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas LQR dengan suku silang $2x^TNu$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat keterdeteksian Bab 3C dengan keunikan solusi pada Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Memilih $Q$ dengan elemen diagonal negatif untuk mencoba mempercepat respons sehingga merusak konveksitas fungsi biaya.</p>
  </details>
  <details>
  <summary><h3>C. Trade-off fundamental antara kinerja regulasi dan energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melihat bagaimana perbandingan $Q$ terhadap $R$ menggeser perilaku loop tertutup di antara respons lambat hemat energi dan respons cepat boros daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi arah pergeseran penguatan $K$ dan kutub tertutup ketika rasio $Q/R$ diubah.</p>
  <h4>Poin bahasan</h4><p>Sifat penskalaan homogen ($\alpha Q, \alpha R$ memberi $K$ sama); kasus limit <em>cheap control</em> ($R \to 0$) dan <em>expensive control</em> ($R \to \infty$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pengali skalar positif $\alpha \gt 0$: $K(\alpha Q, \alpha R) = K(Q, R)$; hanya rasio relatif $Q/R$ yang memengaruhi $K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan satu skala acuan (misalnya $r=1$). 2. Variasikan $q$ naik satu orde magnitudo untuk melihat kenaikan $|K|$. 3. Bandingkan waktu mantap terhadap puncak $u(0) = -Kx_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem skalar $\dot{x} = -x + u$, pasangan $(q=10, r=1)$ dan $(q=1, r=0{,}1)$ memiliki rasio $q/r = 10$ yang identik sehingga keduanya menghasilkan penguatan sama $K = 2{,}3166$ dan kutub $\lambda = -3{,}3166$. Latihan: tentukan $K$ untuk $(q=50, r=5)$. (Kunci: $K = 2{,}3166$ karena rasio $q/r = 10$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendala keras (<em>hard constraints</em>) seperti batas posisi fisik dinding yang membutuhkan MPC (Buku 80).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan tuning praktis pada Bab 8 dan studi kasus numerik Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $Q$ dan $R$ bersama-sama dengan faktor yang sama lalu heran mengapa respons sistem tidak berubah.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk hukum kendali optimal $u^*(t) = -K x(t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami keistimewaan bahwa solusi optimasi dinamis LQR ternyata berupa umpan balik keadaan linear stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks $K = R^{-1}B^TP$ jika matriks $P$ hasil Riccati telah diketahui.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan $K$ dengan $P, B, R$; sifat stasioner (penguatan $K$ tidak bergantung waktu maupun kondisi awal $x_0$); perbandingan langsung dengan $u = -Kx$ pada Bab 4 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$K = R^{-1}B^TP$, dengan $u^*(t) = -Kx(t)$ dan biaya minimum $J^* = x_0^T P x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan persamaan Riccati untuk memperoleh matriks $P \succ 0$. 2. Hitung $K = R^{-1}B^TP$. 3. Evaluasi $u^*(0) = -Kx_0$ untuk memeriksa keterpenuhan batas aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem skalar $\dot{x} = -x + u$ dengan $q=3, r=1$, solusi Riccati adalah $p = 1{,}0000$, sehingga $K = (1)^{-1}(1)(1{,}0000) = 1{,}0000$ dan kutub $\lambda = -2{,}0000$. Latihan: hitung $K$ bila $r=1, b=1, p=2{,}3166$. (Kunci: $K = 2{,}3166$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi penuh prinsip minimum Pontryagin atau persamaan Hamilton-Jacobi-Bellman (HJB).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan formulasi biaya ke persamaan aljabar pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira penguatan optimal $K$ bergantung pada besar simpangan awal $x_0$ pada kasus LQR tanpa saturasi.</p>
  </details>
  <details>
  <summary><h3>E. Contoh formulasi LQR pada sistem suspensi aktif dan motor DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan sasaran rekayasa mekanik nyata ke pilihan variabel yang masuk ke matriks $Q$ dan $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan vektor keadaan dan bobot awal $Q, R$ untuk dua aplikasi mekanik berbeda.</p>
  <h4>Poin bahasan</h4><p>Suspensi aktif (kenyamanan percepatan bodi, ruang kerja suspensi, gaya aktuator); kendali posisi motor DC (galat sudut, kecepatan sudut, arus/tegangan jangkar) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor keadaan motor DC: $x = [\theta, \dot{\theta}, i]^T$ dengan $u = V_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan sasaran performa utama (misalnya simpangan maksimum dan waktu mantap). 2. Daftarkan batasan energi/keausan pada aktuator. 3. Petakan masing-masing ke elemen diagonal matriks $Q$ dan $R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor DC dengan $x = [\theta, \dot{\theta}]^T$, jika sudut lebih diprioritaskan daripada kecepatan, digunakan struktur $Q = \operatorname{diag}(q_1, q_2)$ dengan $q_1 \gt q_2$, misalnya $q_1 = 400, q_2 = 4$ (sesuai aturan Bryson di Bab 8). Latihan: sebutkan dua komponen utama yang masuk ke fungsi biaya suspensi aktif. (Kunci: simpangan/percepatan bodi pada $Q$ dan gaya aktuator pada $R$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika ban nonlinier atau profil jalan stokastik.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh kontekstual yang diperdalam dengan hitungan Bryson pada Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan semua bobot penalti hanya pada kecepatan tanpa menghukum galat posisi sehingga terjadi simpangan statis besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persamaan Riccati Aljabar (ARE) dan Sifat Kestabilan LQR</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja persamaan Riccati aljabar (ARE) sebagai mesin matematika LQR serta membuktikan jaminan kestabilan dan margin fasa bawaannya [S1][S2][S3].</p>
  <details>
  <summary><h3>A. Bentuk dan eksistensi solusi ARE kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami struktur persamaan matriks kuadratik ARE serta syarat kapan solusi stabilisasi unik dijamin ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan Riccati aljabar kontinu dan memverifikasi syarat eksistensi solusi $P$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $A^TP + PA - PBR^{-1}B^TP + Q = 0$; syarat cukup $(A, B)$ terstabilkan dan $(A, Q^{1/2})$ terdeteksi; keunikan solusi simetris definit positif $P$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$A^TP + PA - PBR^{-1}B^TP + Q = 0$, $P = P^T \succeq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa keterstabilan pasangan $(A, B)$. 2. Periksa keterdeteksian pasangan $(A, Q^{1/2})$. 3. Selesaikan ARE untuk mendapatkan satu-satunya solusi penstabil $P$ (secara analitik untuk orde rendah atau dengan `scipy.linalg.solve_continuous_are`).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem skalar $\dot{x} = -x + u$ ($a=-1, b=1$), ARE tereduksi menjadi $-2p - p^2/r + q = 0$. Untuk $q=1, r=1$, akar positifnya adalah $p = -1 + \sqrt{2} = 0{,}4142$. Latihan: hitung akar positif $p$ untuk $q=3, r=1$. (Kunci: $p^2 + 2p - 3 = 0 \implies p = 1{,}0000$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian numerik dengan metode dekomposisi Schur pada matriks Hamilton.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi keterstabilan dan keterdeteksian dari Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil akar negatif dari persamaan kuadrat ARE sehingga menghasilkan kutub loop tertutup yang tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan ringkas stabilitas asimtotik melalui fungsi Lyapunov</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan $V(x) = x^TPx$ untuk memastikan seluruh trajektori loop tertutup LQR meluruh menuju nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa turunan waktu $\dot{V}(x)$ definit negatif sepanjang lintasan sistem LQR.</p>
  <h4>Poin bahasan</h4><p>Kandidat Lyapunov kuadratik $V(x) = x^TPx$; substitusi ARE ke $\dot{V}(x)$; pembuktian $\dot{V} = -x^T(Q + PBR^{-1}B^TP)x \lt 0$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$V(x) = x^TPx \gt 0$; $\dot{V}(x) = -x^T(Q + K^TRK)x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan $V(x) = x^TPx$. 2. Hitung $\dot{V} = x^T(A_{\text{cl}}^TP + PA_{\text{cl}})x$. 3. Substitusikan ARE untuk menunjukkan tanda negatif pasti atau semidefinit negatif yang terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus skalar $q=1, r=1, p=0{,}4142, K=0{,}4142$, diperoleh $Q + K^TRK = 1 + 0{,}1716 = 1{,}1716$, sehingga $\dot{V} = -1{,}1716 x^2 \lt 0$ untuk semua $x \neq 0$. Latihan: hitung koefisien $\dot{V}$ untuk $q=3, r=1, K=1$. (Kunci: $Q + K^TRK = 3 + 1 = 4$, sehingga $\dot{V} = -4x^2$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan kestabilan Lyapunov untuk sistem tak-otonom atau nonlinier umum.</p>
  <h4>Keterkaitan</h4><p>Akan dipakai kembali sebagai inspirasi struktur Lyapunov pada analisis MRAC di Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kestabilan tanpa memastikan $P$ benar-benar definit positif.</p>
  </details>
  <details>
  <summary><h3>C. Penyelesaian analitik orde satu sebagai intuisi dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih kepekaan hubungan aljabar antara $q, r, a, b$ dengan nilai $p, K$, dan kutub tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan ARE skalar secara tangan dan menganalisis batas $q/r$ besar maupun kecil.</p>
  <h4>Poin bahasan</h4><p>Rumus kuadrat untuk $p$; hubungan $\lambda_{\text{cl}} = a - bK = -\sqrt{a^2 + b^2q/r}$; pengamatan bahwa kutub tertutup tidak bergantung pada tanda $a$ (stabil atau tidak stabil) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{\text{cl}} = -\sqrt{a^2 + b^2\frac{q}{r}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun ARE skalar $2ap - (b^2/r)p^2 + q = 0$. 2. Ambil akar positif $p = \frac{r}{b^2}\left(a + \sqrt{a^2 + b^2q/r}\right)$. 3. Hitung $K = (b/r)p$ dan kutub $\lambda_{\text{cl}} = a - bK$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $a = -1, b = 1, q = 10, r = 1$, maka $\lambda_{\text{cl}} = -\sqrt{1 + 10} = -3{,}3166$ dan $K = 2{,}3166$. Latihan: hitung $\lambda_{\text{cl}}$ jika sistem awalnya tidak stabil ($a = +1$) dengan $b=1, q=10, r=1$. (Kunci: $\lambda_{\text{cl}} = -\sqrt{1+10} = -3{,}3166$, sama lokasi kutubnya namun $K$ menjadi $4{,}3166$.)</p>
  <h4>Batas Cakupan</h4><p>Rumus akar tunggal hanya berlaku untuk plant skalar orde satu.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi tabel numerik pada Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk plant tidak stabil ($a \gt 0$), penguatan $K$ harus lebih besar agar mengalahkan dinamika tak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan LQR numerik dengan Python dan MATLAB</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mempraktikkan penyelesaian ARE menggunakan pustaka numerik standar untuk sistem orde dua ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan fungsi <code>solve_continuous_are</code> atau <code>lqr</code> dan memverifikasi residual ARE.</p>
  <h4>Poin bahasan</h4><p>Sintaks Python (<code>scipy.linalg.solve_continuous_are</code>) dan MATLAB (<code>lqr(A,B,Q,R)</code>); pemeriksaan norm residual $\|A^TP + PA - PBR^{-1}B^TP + Q\|$; pemeriksaan nilai eigen $A-BK$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Residual ARE: $\varepsilon = \|A^TP + PA - PBR^{-1}B^TP + Q\|_F$ (target $\lt 10^{-10}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan matriks $A, B, Q, R$ yang sudah terskala. 2. Panggil solver ARE untuk memperoleh $P$ dan hitung $K = R^{-1}B^TP$. 3. Hitung residual $\varepsilon$ dan nilai eigen $A-BK$ untuk verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada integrator ganda dengan $q_1=1, q_2=0, r=1$, hasil solver memberi $P=\begin{bmatrix}1{,}4142&1{,}0000\\1{,}0000&1{,}4142\end{bmatrix}$ dan $K=[1{,}0000\;1{,}4142]$. Latihan: hitung $K=B^TP$ secara langsung dari matriks $P$ tersebut (dengan $R=1, B=[0,1]^T$). (Kunci: $[1{,}0000\;1{,}4142]$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi waktu-nyata pada mikrokontroler tertanam.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk seluruh simulasi numerik pada Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa residual ARE saat matriks $A$ dan $B$ memiliki selisih skala angka ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Jaminan margin kestabilan LQR (Kalman Inequality)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan salah satu sifat terbaik LQR: margin penguatan tak hingga ke atas dan margin fasa minimal $60^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan dan menafsirkan batas GM dan PM yang dijamin untuk LQR umpan balik keadaan penuh.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan Kalman $|1 + L(j\omega)| \ge 1$ untuk $R$ diagonal; geometri lingkaran satuan di sekitar titik $-1$ pada diagram Nyquist; margin penguatan $[0{,}5, \infty)$ dan $\text{PM} \ge 60^\circ$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{GM} \in [0{,}5,\; \infty)$ (atau $-6{,}02\text{ dB}$ ke $+\infty$); $\text{PM} \ge 60{,}00^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar lingkaran berjari-jari 1 berpusat di titik $(-1, 0)$ pada bidang Nyquist. 2. Pastikan kurva $L(j\omega)$ tidak masuk ke dalam lingkaran tersebut. 3. Baca perpotongan sumbu riil negatif paling kanan ($-0{,}5$) dan sudut perpotongan lingkaran satuan ($\pm 60^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jaminan $\text{GM}_{\text{lower}} = 0{,}5$ berarti loop terbuka LQR tetap stabil bahkan jika penguatan aktuator turun separuhnya ($-6{,}02\text{ dB}$) atau meningkat tanpa batas secara teoretis. Latihan: berapa batas sudut fasa minimum yang boleh hilang sebelum titik $-1$ tercapai? (Kunci: $60{,}00^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk umpan balik keadaan penuh tanpa pengamat dan tanpa saturasi aktuator.</p>
  <h4>Keterkaitan</h4><p>Menjawab kelemahan margin pada <em>pole placement</em> di Bab 4E dan kontras dengan LQG di Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Mengira margin $60^\circ$ berlaku untuk variasi fasa di luar kondisi ideal umpan balik keadaan penuh (misalnya saat ditambah pengamat lambat atau tunda waktu besar).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemilihan Matriks Bobot Q dan R serta Aturan Bryson</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah pemilihan $Q$ dan $R$ dari sekadar tebakan acak menjadi prosedur teknik yang terstruktur dan dapat diulang [S1][S2][S3].</p>
  <details>
  <summary><h3>A. Strategi matriks diagonal sebagai titik awal tuning</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memulai desain dengan $Q$ dan $R$ diagonal agar pengaruh tiap keadaan dan aktuator mudah dibaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih struktur diagonal awal yang masuk akal dan menafsirkan efek elemen luar-diagonal.</p>
  <h4>Poin bahasan</h4><p>Kesederhanaan $Q = \operatorname{diag}(q_1,\dots,q_n)$ dan $R = \operatorname{diag}(r_1,\dots,r_m)$; kapan elemen luar-diagonal dibutuhkan (misalnya menghukum kombinasi $x_1 - x_2$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = \operatorname{diag}(q_1, q_2, \dots, q_n)$, $R = \operatorname{diag}(r_1, \dots, r_m)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan $Q$ dan $R$ diagonal murni. 2. Amati respons tiap keadaan dan puncak masing-masing aktuator. 3. Tambahkan bobot silang hanya jika diperlukan untuk menekan kombinasi keadaan tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lengan fleksibel dengan sudut rotor $\theta_1$ dan ujung $\theta_2$, menghukum $(\theta_1 - \theta_2)^2$ memunculkan elemen luar-diagonal $-q_c$ pada baris 1 kolom 2 dan sebaliknya. Latihan: apakah matriks $Q = \begin{bmatrix}1 & -1\\-1 & 1\end{bmatrix}$ sah secara semidefinit positif? (Kunci: ya, karena $x^TQx = (x_1-x_2)^2 \ge 0$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan bobot $Q, R$ melalui <em>inverse optimal control</em>.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep penskalaan variabel dari Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah terlalu banyak elemen diagonal dan luar-diagonal secara bersamaan sehingga kehilangan intuisi sebab-akibat.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Bryson (Bryson's Rule) berbasis batas operasi fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung titik awal $Q$ dan $R$ langsung dari simpangan maksimum yang diizinkan dan kapasitas aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $q_i = 1/x_{i,\max}^2$ dan $r_j = 1/u_{j,\max}^2$ secara tepat dalam satuan konsisten.</p>
  <h4>Poin bahasan</h4><p>Makna menormalkan setiap kontribusi ke angka 1 saat batas tercapai; keharusan konsistensi satuan antara model $(A,B)$ dan batas $(x_{\max}, u_{\max})$; sifat aturan Bryson sebagai titik awal iterasi, bukan jawaban akhir [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$q_i = \frac{1}{x_{i,\max}^2}$, $r_j = \frac{1}{u_{j,\max}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan batas maksimum yang masih dapat diterima untuk setiap keadaan $x_{i,\max}$. 2. Tentukan batas jenuh aktuator $u_{j,\max}$. 3. Hitung kebalikan kuadrat masing-masing untuk mengisi diagonal $Q$ dan $R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $|x_{1,\max}| = 0{,}05\text{ m}$, $|x_{2,\max}| = 0{,}5\text{ m/s}$, dan $|u_{\max}| = 10\text{ V}$, aturan Bryson menghasilkan $q_1 = 1/0{,}05^2 = 400{,}0$, $q_2 = 1/0{,}5^2 = 4{,}0$, $r = 1/10^2 = 0{,}0100$, dengan rasio $q_1/r = 40000$. Latihan: hitung nilai $q_1$ jika batas posisi diperketat menjadi $0{,}02\text{ m}$. (Kunci: $q_1 = 1/0{,}02^2 = 2500{,}0$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi batas saturasi aktual pada plant.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung ke studi kasus integrator ganda pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan berbeda antara matriks $A, B$ dan batas $x_{\max}$ (misalnya $A$ dalam meter tetapi $x_{\max}$ dalam sentimeter).</p>
  </details>
  <details>
  <summary><h3>C. Prosedur iterasi tuning LQR berbasis metrik respons</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan bobot $Q$ dan $R$ dari titik awal Bryson agar memenuhi target waktu mantap, overshoot, dan usaha kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan siklus iterasi terarah untuk menaikkan kecepatan atau meredam osilasi tanpa merusak aktuator.</p>
  <h4>Poin bahasan</h4><p>Efek menaikkan bobot posisi terhadap $t_s$; efek menaikkan bobot kecepatan terhadap redaman $\zeta$; efek menaikkan $R$ terhadap penurunan puncak $u$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Arah perubahan: $\uparrow q_{\text{pos}} \Rightarrow \downarrow t_s, \uparrow u_{\max}$; $\uparrow q_{\text{vel}} \Rightarrow \uparrow \zeta$; $\uparrow r \Rightarrow \downarrow u_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari bobot Bryson dan simulasikan respons langkah atau kondisi awal. 2. Jika $u(t)$ jenuh, naikkan $r$ atau perbesar $x_{\max}$. 3. Jika osilasi berlebih, naikkan bobot kecepatan $q_{\text{vel}}$ secara bertahap (misalnya faktor 2–5).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika posisi cepat tetapi berosilasi keras, menaikkan $q_2$ dari $4{,}0$ menjadi $16{,}0$ sambil menahan $q_1 = 400{,}0$ akan menambah redaman efektif. Latihan: tindakan bobot apa yang pertama kali diambil bila aktuator motor memanas akibat puncak arus terlalu tinggi? (Kunci: naikkan nilai $r$ pada matriks $R$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi hyperparameter otomatis berbasis algoritma genetika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan iteratif terhadap penempatan kutub pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Terus menaikkan $q_1$ saat terjadi overshoot besar padahal seharusnya menambah redaman lewat $q_2$ atau melonggarkan $t_s$.</p>
  </details>
  <details>
  <summary><h3>D. Menghukum keluaran fisik $y^TQ_yy$ dengan $Q = C^TQ_yC$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun fungsi biaya langsung pada variabel yang benar-benar penting secara fungsional (keluaran $y$), bukan seluruh keadaan internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk $Q = C^TQ_yC$ dan memverifikasi syarat keterdeteksian $(A, C)$.</p>
  <h4>Poin bahasan</h4><p>Skenario saat hanya sebagian keadaan memengaruhi mutu produk; kesetaraan dengan $Q \succeq 0$; hubungan dengan <em>cheap control</em> pada sistem minimum-phase [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$J = \int_0^\infty (y^TQ_yy + u^TRu)\,dt \implies Q = C^TQ_yC$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi keluaran kinerja $y = Cx$. 2. Tetapkan matriks bobot positif $Q_y$ pada ruang keluaran. 3. Hitung $Q = C^TQ_yC$ dan pastikan pasangan $(A, Q_y^{1/2}C)$ terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada integrator ganda dengan $C = [1\;0]$ dan $Q_y = 16$, diperoleh $Q = \begin{bmatrix}16 & 0\\0 & 0\end{bmatrix}$, yang menghasilkan $k_1 = 4{,}0000, k_2 = 2{,}8284, \omega_n = 2{,}0000\text{ rad/s}$. Latihan: hitung matriks $Q$ bila $C = [1\;1]$ dan $Q_y = 2$. (Kunci: $Q = \begin{bmatrix}2 & 2\\2 & 2\end{bmatrix}$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalti keluaran dengan filter frekuensi dinamis.</p>
  <h4>Keterkaitan</h4><p>Berperan penting dalam perumusan <em>mixed sensitivity</em> $H_\infty$ pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan keterdeteksian $(A, C)$ saat memakai $Q = C^TQ_yC$.</p>
  </details>
  <details>
  <summary><h3>E. Penalti multivariabel saat aktuator berbeda kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengalokasikan beban kendali secara proporsional pada plant MIMO dengan aktuator besar dan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan rasio bobot $r_1/r_2$ sesuai kapasitas daya masing-masing aktuator.</p>
  <h4>Poin bahasan</h4><p>Kasus dua aktuator hibrida (motor besar torsi tinggi vs aktuator halus presisi); pengaruh $R$ terhadap pembagian spektrum kerja; pencegahan beban berlebih pada aktuator kecil [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika aktuator 1 berkapasitas $u_{1,\max} = 100\text{ N}$ dan aktuator 2 berkapasitas $u_{2,\max} = 10\text{ N}$, maka $r_2/r_1 = (100/10)^2 = 100$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat batas aman tiap aktuator $u_{j,\max}$. 2. Tetapkan $r_j = 1/u_{j,\max}^2$ untuk menyeimbangkan usaha relatif. 3. Verifikasi dalam simulasi bahwa tidak ada satu aktuator pun yang jenuh lebih dulu secara ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $u_{1,\max} = 100$ dan $u_{2,\max} = 10$, rasio penalti $r_2/r_1 = 100$ membuat LQR membebankan usaha absolut lebih banyak ke aktuator 1. Latihan: hitung rasio $r_2/r_1$ bila $u_{1,\max} = 40\text{ N}$ dan $u_{2,\max} = 20\text{ N}$. (Kunci: $(40/20)^2 = 4{,}00$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alokasi kontrol dinamis saat salah satu aktuator mengalami kerusakan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman sistem MIMO pada Bab 1A dan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R = I$ pada aktuator dengan kapasitas berbeda sepuluh kali lipat sehingga aktuator kecil langsung saturasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus Numerik LQR Orde Satu dan Integrator Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan serangkaian perhitungan numerik eksak yang terverifikasi untuk membangun intuisi kuat hubungan antara bobot $Q, R$ dan perilaku respons LQR [S1][S2].</p>
  <details>
  <summary><h3>A. Tabel perbandingan bobot pada sistem skalar $\dot{x} = -x + u$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis perubahan nilai $p$, penguatan $K$, dan kutub tertutup $\lambda$ untuk empat pasangan $(q, r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi secara kuantitatif dampak peningkatan $q$ atau penurunan $r$ pada sistem orde satu.</p>
  <h4>Poin bahasan</h4><p>Evaluasi sistematis empat titik desain: $(1,1)$, $(3,1)$, $(10,1)$, dan $(1,0{,}1)$; bukti numerik sifat invariansi skala $q/r$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ARE skalar: $-2p - p^2/r + q = 0$; $K = p/r$; $\lambda = -1 - K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan $(q, r)$ ke persamaan kuadrat ARE. 2. Hitung $p$ positif dan penguatan $K = p/r$. 3. Hitung kutub tertutup $\lambda = -1 - K$ dan bandingkan kecepatan peluruhan $\tau = -1/\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai terverifikasi: $q=1,r=1 \to p=0{,}4142, K=0{,}4142, \lambda=-1{,}4142$; $q=3,r=1 \to p=1{,}0000, K=1{,}0000, \lambda=-2{,}0000$; $q=10,r=1 \to p=2{,}3166, K=2{,}3166, \lambda=-3{,}3166$; $q=1,r=0{,}1 \to p=0{,}2317, K=2{,}3166, \lambda=-3{,}3166$. Latihan: hitung konstanta waktu $\tau$ untuk kasus $(q=3, r=1)$. (Kunci: $\tau = 1/2{,}0000 = 0{,}50\text{ s}$.)</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model skalar orde satu tanpa tunda waktu.</p>
  <h4>Keterkaitan</h4><p>Menggunakan rumus analitik Bab 7C dan memvalidasi prinsip invariansi Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan nilai $p$ pada $(q=1, r=0{,}1)$ berarti penguatan $K$ mengecil padahal $K = p/r$ tetap $2{,}3166$.</p>
  </details>
  <details>
  <summary><h3>B. Analisis lengkap LQR pada integrator ganda $\ddot{x} = u$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan solusi LQR orde dua yang sangat mewakili sistem translasi dan rotasi mekanik tanpa gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $k_1, k_2, \omega_n$, dan $\zeta$ untuk variasi bobot $q_1$ dan $r$ dengan $q_2 = 0$.</p>
  <h4>Poin bahasan</h4><p>Karakteristik redaman tetap $\zeta = 0{,}7071$ (Butterworth) ketika $Q = \operatorname{diag}(q_1, 0)$; pertumbuhan $\omega_n = (q_1/r)^{1/4}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$k_1 = \sqrt{q_1/r}$; $k_2 = \sqrt{2k_1}$; $\omega_n = k_1^{1/2}$; $\zeta = \frac{k_2}{2\omega_n} = 0{,}7071$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio $q_1/r$. 2. Ambil $k_1 = \sqrt{q_1/r}$ dan $k_2 = \sqrt{2k_1}$. 3. Tentukan $\omega_n = \sqrt{k_1}$ dan periksa apakah rasio redaman konstan di $0{,}7071$.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai terverifikasi: $q_1=1,r=1 \to k_1=1{,}0000, k_2=1{,}4142, \omega_n=1{,}0000, \zeta=0{,}7071$; $q_1=16,r=1 \to k_1=4{,}0000, k_2=2{,}8284, \omega_n=2{,}0000, \zeta=0{,}7071$; $q_1=1,r=0{,}25 \to k_1=2{,}0000, k_2=2{,}0000, \omega_n=1{,}4142, \zeta=0{,}7071$. Latihan: hitung $k_1, k_2$, dan $\omega_n$ bila $q_1 = 81, r = 1$. (Kunci: $k_1 = 9{,}0000, k_2 = 4{,}2426, \omega_n = 3{,}0000\text{ rad/s}, \zeta = 0{,}7071$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penambahan gesekan viskos $b \neq 0$ pada model.</p>
  <h4>Keterkaitan</h4><p>Memberikan benchmark kuantitatif untuk dibandingkan dengan <em>pole placement</em> di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Berharap menaikkan $q_1$ sendirian akan mengubah rasio redaman $\zeta$ (padahal $\zeta$ tetap $0{,}7071$ selama $q_2=0$).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh penambahan bobot kecepatan $q_2 \gt 0$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperlihatkan bagaimana $q_2$ menggeser rasio redaman $\zeta$ ke atas $0{,}7071$ menuju respons teredam kritis atau berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan $k_2$ dan $\zeta$ saat bobot kecepatan $q_2$ dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Hubungan aljabar $k_2 = \sqrt{2k_1 + q_2/r}$; pembandingan kurva respons untuk $q_2 = 0$ versus $q_2 \gt 0$; pengurangan overshoot dengan pengorbanan sedikit waktu naik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$k_1 = \sqrt{q_1/r}$ (tetap tidak bergantung $q_2$); $k_2 = \sqrt{2k_1 + q_2/r}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan $q_1$ dan $r$ untuk mengunci $\omega_n$. 2. Tambahkan $q_2 \gt 0$ untuk meningkatkan suku $k_2$. 3. Hitung ulang $\zeta = \frac{k_2}{2\sqrt{k_1}}$ hingga mencapai redaman sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada integrator ganda $q_1=1, r=1$ ($k_1=1$), jika $q_2$ diubah dari $0$ menjadi $2$, maka $k_2 = \sqrt{2 + 2} = 2{,}0000$ dan $\zeta = 2 / 2 = 1{,}0000$ (teredam kritis). Latihan: hitung $q_2$ yang dibutuhkan agar $\zeta = 1{,}0000$ saat $q_1 = 16, r = 1$ ($k_1=4$). (Kunci: $k_2 = 2\times 2 = 4$, sehingga $16 = 8 + q_2 \implies q_2 = 8{,}00$.)</p>
  <h4>Batas Cakupan</h4><p>Rumus sederhana ini khusus untuk integrator ganda murni.</p>
  <h4>Keterkaitan</h4><p>Mendukung panduan iterasi tuning pada Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $q_1$ untuk menghilangkan overshoot padahal cukup menambah $q_2$ tanpa memperlambat $\omega_n$.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi biaya optimal $J^*$ dan puncak usaha kendali $u(0)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan biaya total kuadratik dan lonjakan gaya awal untuk tiap desain LQR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $J^* = x_0^T P x_0$ dan membandingkan puncak gaya awal terhadap batas aktuator.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi biaya keadaan vs biaya energi; pertumbuhan $u(0)$ saat $q/r$ diperbesar; hubungan efisiensi energi dengan laju peluruhan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$J^* = x_0^T P x_0$; $u(0) = -K x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan kondisi awal uji $x_0$. 2. Hitung biaya optimal $J^*$ menggunakan matriks $P$. 3. Hitung puncak perintah $u(0) = -Kx_0$ dan bandingkan terhadap batas perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem skalar $x_0 = 2$: pada $(q=1,r=1)$, $J^* = 0{,}4142 \times 4 = 1{,}6569$ dan $|u(0)| = 0{,}8284$; pada $(q=10,r=1)$, $J^* = 2{,}3166 \times 4 = 9{,}2664$ dan $|u(0)| = 4{,}6332$. Latihan: hitung $|u(0)|$ untuk $x_0 = 2$ pada $(q=3, r=1)$ di mana $K = 1{,}0000$. (Kunci: $|u(0)| = 2{,}0000$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung penurunan performa akibat saturasi $u_{\max}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar uji kuantitatif perbandingan LQR vs <em>pole placement</em> di Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua nilai $J^*$ secara langsung padahal keduanya memakai matriks bobot $Q, R$ yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi numerik respons transien dan margin frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggabungkan hasil tabel numerik dengan pengecekan Bode/Nyquist untuk mengonfirmasi sifat teoretis LQR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan margin fasa aktual sistem contoh memenuhi $\text{PM} \ge 60^\circ$.</p>
  <h4>Poin bahasan</h4><p>Pembandingan teori vs grafik Bode untuk $L(s) = K(sI-A)^{-1}B$; verifikasi margin fasa integrator ganda ($\text{PM} = 65{,}5^\circ$ pada $\zeta=0{,}7071$); pengecekan lebar pita [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Loop terbuka integrator ganda LQR: $L(s) = \frac{k_2 s + k_1}{s^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk fungsi alih loop terbuka $L(s)$. 2. Cari frekuensi potong gain $\omega_{gc}$ tempat $|L(j\omega_{gc})| = 1$. 3. Hitung $\text{PM} = 180^\circ + \angle L(j\omega_{gc})$ dan konfirmasi $\ge 60^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem skalar $q=1, r=1, K=0{,}4142$, $L(s) = \frac{0{,}4142}{s+1}$ memiliki $|L(j\omega)| \lt 1$ untuk seluruh frekuensi sehingga $\text{PM} = \infty$ dan $\text{GM}_{\text{lower}} = 0{,}5$. Latihan: apakah loop terbuka skalar $L(s)=\frac{2{,}3166}{s+1}$ memiliki $\text{PM} \ge 60^\circ$? (Kunci: ya, karena sistem orde satu selalu memiliki fasa di atas $-90^\circ$ sehingga $\text{PM} \gt 90^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan pengaruh delay digital ZOH pada mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil numerik LQR ke domain frekuensi pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira LQR hanya bekerja di domain waktu dan tidak perlu diperiksa pada plot Bode/Nyquist.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perbandingan Langsung Pole Placement versus LQR</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara objektif kapan insinyur sebaiknya memilih <em>pole placement</em> yang lugas dan kapan beralih ke optimasi LQR [S1][S2].</p>
  <details>
  <summary><h3>A. Cara berpikir spesifikasi: lokasi kutub vs bobot energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan intuisi perancangan kedua metode dari sudut pandang insinyur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan parameter desain kedua paradigma dan menafsirkan kelebihan masing-masing.</p>
  <h4>Poin bahasan</h4><p><em>Pole placement</em> menetapkan perilaku langsung (\(\omega_n, \zeta\)); LQR menetapkan prioritas relatif antara error dan daya aktuator ($Q, R$); sifat <em>inverse optimal</em> saat $Q,R$ diterjemahkan ke kutub [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Input <em>pole placement</em>: $\{p_1,\dots,p_n\}$; input LQR: $(Q, R)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah spesifikasi proyek berupa batas waktu mantap kaku atau efisiensi daya ketat. 2. Uji kemudahan penetapan kutub untuk orde rendah vs kesulitan untuk orde tinggi. 3. Pilih metode yang paling transparan untuk verifikasi tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem orde 2, menetapkan $\omega_n = 2{,}0, \zeta = 0{,}7071$ melalui <em>pole placement</em> memberi $K = [4{,}0000\;2{,}8284]$ yang persis sama dengan LQR $(q_1=16, q_2=0, r=1)$. Latihan: pada sistem orde 6 dengan 3 aktuator, metode mana yang jauh lebih praktis? (Kunci: LQR, karena menetapkan 6 kutub sekaligus mengatur alokasi energi 3 aktuator.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan dengan metode sintesis $H_\infty$ (dibahas pada Bab 19).</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 4 dan Bab 6–9 dalam satu kerangka komparasi.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghafal atau menebak enam lokasi kutub kompleks secara manual pada robot multi-sendi.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan konsumsi energi dan puncak aktuator pada plant identik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji perbedaan biaya $J$ ketika <em>pole placement</em> dipaksa lebih cepat atau memiliki pola kutub tak optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio energi $E_u$ dan membuktikan efisiensi biaya optimal LQR.</p>
  <h4>Poin bahasan</h4><p>Perbandingan sinyal $u(t)$ pada dua pengendali dengan kondisi awal sama; konsekuensi penempatan kutub seragam yang jauh di kiri; bukti optimalitas global LQR untuk $(Q,R)$ yang sama [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks pembanding energi: $E_u = \int_0^\infty u^2(t)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan pasangan acuan $(Q, R)$ dan hitung $K_{\text{LQR}}$. 2. Hitung $K_{\text{PP}}$ dari pilihan kutub alternatif. 3. Bandingkan nilai biaya total $J_{\text{LQR}}$ terhadap $J_{\text{PP}}$ menggunakan bobot acuan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem skalar $\dot{x} = -x + u$, jika $x_0 = 2$ dan sasaran bobot $q=1, r=1$, LQR memberikan $K=0{,}4142$ dengan $J^*=1{,}6569$; bila <em>pole placement</em> memaksakan kutub $\lambda = -3{,}3166$ ($K=2{,}3166$), usaha kendali awal melonjak $5{,}59$ kali lebih besar ($4{,}6332$ vs $0{,}8284$). Latihan: hitung rasio lonjakan $u(0)$ antara $K=1{,}0000$ dan $K=0{,}4142$. (Kunci: $2{,}41$ kali.)</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kuantitatif berlaku pada sistem LTI tanpa batas keras.</p>
  <h4>Keterkaitan</h4><p>Meneruskan hasil tabel numerik Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi energi tanpa menyamakan kondisi awal $x_0$ atau gangguan uji.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan margin kestabilan dan ketahanan frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperlihatkan mengapa LQR lebih unggul pada ketahanan variasi gain dan tunda fasa untuk sistem MIMO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai perbedaan jaminan GM/PM antara kedua metode pada plant multivariabel.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan jaminan GM/PM pada <em>pole placement</em> umum; jaminan teoretis $\text{PM} \ge 60^\circ$ dan $\text{GM} \in [0{,}5, \infty)$ pada LQR umpan balik keadaan penuh; bahaya sensitivitas kutub berulang [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria robustness dasar: $\text{PM} \ge 60^\circ$ dan puncak sensitivitas $\|S\|_\infty \le 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $K_{\text{LQR}}$ dan $K_{\text{PP}}$. 2. Evaluasi margin fasa serta puncak fungsi sensitivitas keduanya. 3. Pilih pengendali dengan margin lebih besar jika parameter plant rentan berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada plant dua-masukan, dua solusi <em>pole placement</em> dengan nilai eigen identik dapat memiliki nilai singular minimum margin yang jauh berbeda, sedangkan LQR menjamin ketidakpastian multiplikatif loop hingga faktor $0{,}5$ sampai tak hingga di masukan. Latihan: berapa batas penurunan gain (dalam dB) yang dijamin tetap stabil oleh LQR? (Kunci: $-6{,}02\text{ dB}$.)</p>
  <h4>Batas Cakupan</h4><p>Jaminan ini dapat memudar apabila umpan balik keadaan digantikan pengamat tanpa pemulihan LTR.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4E dan Bab 7E dengan Bab 13 (fungsi sensitivitas).</p>
  <h4>Kesalahan umum</h4><p>Mengira lokasi kutub yang identik pada sistem MIMO menjamin ketahanan gangguan yang identik pula.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan kompleksitas komputasi dan pemeliharaan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi kemudahan implementasi, penjelasan ke tim non-spesialis, dan pemeliharaan parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai trade-off beban perhitungan dan transparansi parameter saat serah terima proyek.</p>
  <h4>Poin bahasan</h4><p>Beban komputasi `acker`/`place` vs `lqr` (keduanya luring sehingga beban daring sama-sama berupa perkalian matriks $u = -Kx$); kejelasan arti $\zeta, \omega_n$ bagi insinyur mesin vs kejelasan batas fisik $x_{\max}, u_{\max}$ pada Bryson [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas komputasi daring sama: $O(mn)$ perkalian-penjumlahan per langkah cuplik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan biaya komputasi luring (desain) dari daring (mikrokontroler). 2. Dokumentasikan alasan pemilihan kutub atau nilai Bryson $x_{\max}, u_{\max}$. 3. Pastikan tim operasi memahami parameter mana yang aman disetel ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem $n=4, m=2$, pelaksanaan daring hukum kendali $u = -Kx$ hanya membutuhkan $8$ perkalian dan $6$ penjumlahan per siklus cuplik, baik $K$ berasal dari <em>pole placement</em> maupun LQR. Latihan: hitung jumlah perkalian daring untuk $n=6, m=3$. (Kunci: $18$ perkalian.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalaan adaptif daring (dibahas di Bab 17–18).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan paradigma pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira LQR lebih berat dijalankan di mikrokontroler dibanding <em>pole placement</em> saat $K$ sudah dihitung luring.</p>
  </details>
  <details>
  <summary><h3>E. Matriks keputusan ringkas: kapan memilih <em>pole placement</em> vs LQR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum aturan pemilihan praktis untuk insinyur di tahap awal desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dengan tepat salah satu metode berdasarkan orde sistem, jumlah aktuator, dan target energi.</p>
  <h4>Poin bahasan</h4><p><em>Pole placement</em> untuk plant SISO orde rendah (2–3) dengan target waktu mantap kaku dan energi berlebih; LQR untuk sistem MIMO, orde tinggi, atau sistem baterai/aktuator terbatas [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: Orde $n$, Jumlah masukan $m$, Batas daya $u_{\max}$, Prioritas margin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa nilai $m$ dan $n$. 2. Periksa apakah daya aktuator merupakan kendala desain utama. 3. Pilih LQR secara bawaan untuk $m \gt 1$ atau $n \ge 4$, dan <em>pole placement</em> bila butuh penempatan kutub sederhana pada SISO kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendali kuadrotor ($n=12, m=4$, baterai terbatas) merupakan kandidat kuat LQR. Latihan: pilih metode yang paling sederhana untuk mengatur sudut servo SISO orde 2 dengan target eksak $\omega_n = 5\text{ rad/s}, \zeta = 0{,}7$. (Kunci: <em>pole placement</em>, atau LQR dengan bobot yang disetarakan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kriteria ketidakpastian tak terstruktur berat yang menuntut $H_\infty$ (Bab 14–15).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup segmen regulasi dan pembuka segmen pelacakan referensi (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu metode tunggal untuk seluruh masalah kendali tanpa memeriksa konteks fisik plant.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pelacakan Referensi dan Aksi Integral pada Kendali Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas regulator $u = -Kx$ agar sistem tidak hanya kembali ke nol, melainkan melacak sinyal acuan konstan tanpa galat keadaan tunak [S1][S2].</p>
  <details>
  <summary><h3>A. Penguatan umpan maju <em>precompensation</em> $N_{\text{bar}}$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghilangkan galat tunak terhadap input tangga dengan menskalakan referensi sebelum masuk ke loop tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor skala $N_{\text{bar}}$ agar keluaran tunak sama dengan referensi $r$.</p>
  <h4>Poin bahasan</h4><p>Hukum kendali $u = -Kx + N_{\text{bar}} r$; syarat $y(\infty) = r$ pada sistem SISO; kelemahan terhadap ketidakpastian parameter dan gangguan konstan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{\text{bar}} = -\left(C(A - BK)^{-1}B\right)^{-1}$ (untuk $D=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung matriks loop tertutup $A_{\text{cl}} = A - BK$. 2. Evaluasi penguatan DC tertutup $G_{\text{cl}}(0) = -CA_{\text{cl}}^{-1}B$. 3. Ambil kebalikannya sebagai $N_{\text{bar}} = 1/G_{\text{cl}}(0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem skalar $\dot{x} = -x + u, y = x$ dengan $K = 1{,}0000$, penguatan DC tertutup adalah $\frac{1}{1+1} = 0{,}5$, sehingga dibutuhkan $N_{\text{bar}} = 2{,}0000$ agar $y(\infty) = r$. Latihan: hitung $N_{\text{bar}}$ jika $K = 2{,}3166$ pada sistem yang sama. (Kunci: $G_{\text{cl}}(0) = \frac{1}{3{,}3166}$, sehingga $N_{\text{bar}} = 3{,}3166$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghilangkan galat keadaan tunak akibat gangguan beban konstan atau perubahan parameter plant.</p>
  <h4>Keterkaitan</h4><p>Memperluas hukum kendali regulasi Bab 4A dan Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $N_{\text{bar}}$ sendirian pada sistem yang mengalami gangguan beban konstan dan berharap galat tetap nol.</p>
  </details>
  <details>
  <summary><h3>B. Penambahan keadaan integral (<em>augmented system</em> LQI)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyisipkan integrator galat $\dot{x}_I = r - Cx$ ke dalam vektor keadaan untuk menjamin galat tunak nol secara robust.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks augmented $(A_a, B_a)$ dan menerapkan LQR pada sistem teraugmentasi tersebut.</p>
  <h4>Poin bahasan</h4><p>Definisi keadaan integral $x_I$; matriks blok $A_a, B_a$; hukum kendali $u = -K_x x - K_I x_I$; sifat tolak gangguan tangga secara otomatis [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$A_a = \begin{bmatrix}A & 0\\ -C & 0\end{bmatrix}$, $B_a = \begin{bmatrix}B\\ 0\end{bmatrix}$, $u = -[K_x\; K_I]\begin{bmatrix}x\\ x_I\end{bmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan $\dot{x}_I = r - y = r - Cx$. 2. Rangkai matriks blok $(A_a, B_a)$ berdimensi $(n+p)$. 3. Rancang matriks $K_a = [K_x\; K_I]$ memakai LQR dengan bobot tambahan $q_I$ pada $x_I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem skalar $n=1$ dengan keluaran $p=1$, matriks augmented berukuran $2 \times 2$ yaitu $A_a = \begin{bmatrix}-1 & 0\\ -1 & 0\end{bmatrix}$ dan $B_a = \begin{bmatrix}1\\ 0\end{bmatrix}$. Latihan: berapa dimensi matriks $A_a$ jika plant awal memiliki $n=4$ keadaan dan $p=2$ keluaran yang harus melacak referensi? (Kunci: $6 \times 6$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi rinci pencegahan <em>integrator windup</em> saat saturasi aktuator.</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan $N_{\text{bar}}$ pada subbab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan keadaan integral padahal plant sudah memiliki zero di titik asal ($s=0$) sehingga membuat $(A_a, B_a)$ tidak terkendali.</p>
  </details>
  <details>
  <summary><h3>C. Uji keterkendalian sistem teraugmentasi LQI</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa apakah penambahan integrator masih mempertahankan syarat keterkendalian untuk LQR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji syarat nol transmisi di $s=0$ agar LQI memiliki solusi penstabil.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu dan cukup bahwa $(A, B)$ terkendali dan matriks blok $\begin{bmatrix}A & B\\ -C & 0\end{bmatrix}$ berperingkat penuh $n + p$; contoh kegagalan bila $p \gt m$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\operatorname{rank}\begin{bmatrix}A & B\\ -C & 0\end{bmatrix} = n + p$ (memerlukan $m \ge p$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan jumlah masukan $m \ge$ jumlah keluaran yang dilacak $p$. 2. Bentuk matriks blok $(n+p) \times (n+m)$. 3. Hitung peringkatnya sebelum memanggil solver ARE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada integrator ganda $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}, B=\begin{bmatrix}0\\1\end{bmatrix}, C=[1\;0]$, matriks blok $\begin{bmatrix}0&1&0\\0&0&1\\-1&0&0\end{bmatrix}$ memiliki determinan $-1 \neq 0$ (peringkat 3 = $n+p$, terkendali). Latihan: bisakah kita memaksa 3 keluaran independen melacak referensi berbeda dengan hanya 2 aktuator? (Kunci: tidak bisa, karena $p=3 \gt m=2$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus pelacakan sinyal sinusoida atau ramp (prinsip model internal umum).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat Bab 3A dan Bab 7A ke sistem LQI.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat $m \ge p$ ketika menambahkan aksi integral pada sistem MIMO.</p>
  </details>
  <details>
  <summary><h3>D. Trade-off pemilihan bobot integral $q_I$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami bagaimana besar bobot $q_I$ mempercepat penghapusan galat tunak sekaligus berisiko memicu overshoot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyetel $q_I$ secara seimbang terhadap bobot keadaan $Q_x$ dan usaha kendali $R$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $q_I$ dengan frekuensi integrator dan margin fasa; risiko osilasi lambat bila $q_I$ terlalu besar; prosedur kenaikan bertahap dari nilai kecil [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_a = \operatorname{diag}(Q_x, q_I I_p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan $K_x$ yang baik atau $Q_x$ dari aturan Bryson. 2. Tetapkan $q_I$ kecil terlebih dahulu (misalnya $0{,}1$–$1{,}0$ kali bobot keluaran). 3. Naikkan $q_I$ bertahap hingga galat gangguan hilang dalam waktu sasaran tanpa overshoot berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batas galat terintegrasi yang diizinkan di bawah $0{,}2\text{ m&middot;s}$, aturan Bryson menyarankan $q_I = 1/0{,}2^2 = 25{,}0$. Latihan: apa efek yang muncul jika $q_I$ diperbesar 100 kali lipat sambil menahan $R$ tetap? (Kunci: penghilangan galat tunak lebih cepat tetapi overshoot meningkat dan margin fasa berkurang.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema <em>anti-windup back-calculation</em> (dirujuk ke Buku 74 untuk analogi PID).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip aturan Bryson dari Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $q_I$ sangat besar sejak awal sehingga sistem mengalami osilasi tajam saat menghadapi gangguan tangga.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi praktis LQI dengan <em>feedforward</em> untuk respons cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan mengapa sistem industri sering menggabungkan $N_{\text{bar}}$ (respons awal cepat) dengan aksi integral (galat tunak nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang struktur dua-derajat-kebebasan (2-DOF) sederhana pada kendali ruang keadaan.</p>
  <h4>Poin bahasan</h4><p>Peran masing-masing jalur: <em>feedforward</em> mempercepat tanggapan perubahan referensi, umpan balik+integral meredam gangguan; kontras singkat dengan kendali proses pada Buku 79 [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$u = -K_x x - K_I x_I + K_{ff} r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang loop umpan balik LQI untuk menolak gangguan secara memuaskan. 2. Tambahkan sinyal umpan maju terukur jika diperlukan percepatan transien terhadap perubahan referensi. 3. Uji keduanya secara terpisah (respons referensi vs respons gangguan).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan adanya jalur umpan maju $K_{ff}$, integrator $x_I$ tidak harus berakumulasi besar di awal langkah referensi sehingga overshoot dapat ditekan secara signifikan. Latihan: sebutkan manfaat utama menggabungkan aksi integral dan <em>feedforward</em>. (Kunci: respons awal cepat dari <em>feedforward</em> dan galat tunak nol terhadap gangguan dari integrator.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur kaskade, rasio, dan <em>feedforward</em> proses industri (cakupan Buku 79).</p>
  <h4>Keterkaitan</h4><p>Menutup blok kendali optimal LQR sebelum beralih ke kendali robust pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyetel satu loop LQI agresif semata-mata untuk mengejar kecepatan referensi padahal cukup menambah umpan maju lembut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Ketidakpastian Model dan Representasi Gangguan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan kesenjangan antara model nominal dan plant nyata sebagai prasyarat utama perancangan kendali robust [S2][S3].</p>
  <details>
  <summary><h3>A. Ketidakpastian parametrik versus dinamika tak termodelkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan variasi parameter fisik yang terstruktur dari fenomena frekuensi tinggi yang tidak terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan sumber galat model nyata ke kategori parametrik atau dinamis tak termodelkan.</p>
  <h4>Poin bahasan</h4><p>Variasi massa, kekakuan, dan gesekan (parametrik); mode getaran struktural frekuensi tinggi, saturasi, dan tunda waktu yang diabaikan (dinamika tak termodelkan) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Parametrik: $m = m_0 + \delta_m$; tak termodelkan: $\Delta(s)$ dengan $\|\Delta\|_\infty \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan parameter fisik yang dapat berubah selama operasi. 2. Identifikasi frekuensi di atas mana model linear tidak lagi cocok dengan data uji. 3. Petakan deviasi frekuensi tinggi ke bobot ketidakpastian $W_m(s)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lengan robot, perubahan beban ujung $2\text{ kg} \to 3\text{ kg}$ adalah ketidakpastian parametrik ($+50\%$), sedangkan resonansi lentur lengan di $40\text{ Hz}$ yang diabaikan adalah dinamika tak termodelkan. Latihan: masuk kategori mana keterlambatan komunikasi jaringan yang tidak dimodelkan? (Kunci: dinamika tak termodelkan / ketidakpastian fasa frekuensi tinggi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis nilai singular terstruktur ($\mu$-analysis) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi syarat kestabilan robust pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan ketidakpastian frekuensi tinggi hanya dengan mengubah satu angka massa pada simulasi nominal.</p>
  </details>
  <details>
  <summary><h3>B. Model ketidakpastian multiplikatif dan bobot $W_m(s)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatakan selubung galat relatif plant sebagai fungsi frekuensi $|W_m(j\omega)|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk batas relatif $l_m(\omega) = \left|\frac{P(j\omega) - P_0(j\omega)}{P_0(j\omega)}\right|$ dari sekumpulan plant yang mungkin.</p>
  <h4>Poin bahasan</h4><p>Definisi plant terganggu $P(s) = P_0(s)(1 + W_m(s)\Delta_m(s))$ dengan $|\Delta_m(j\omega)| \le 1$; ciri umum $W_m$ (kecil di frekuensi rendah, membesar melewati $1$ di frekuensi tinggi) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$P(s) = P_0(s)(1 + \Delta_m(s))$, $|\Delta_m(j\omega)| \le |W_m(j\omega)|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan keluarga kurva respons frekuensi plant ekstrem $P_i(j\omega)$ terhadap nominal $P_0(j\omega)$. 2. Hitung galat relatif $|(P_i - P_0)/P_0|$ di tiap frekuensi. 3. Pilih fungsi transfer sederhana $W_m(s)$ yang menyelubungi seluruh kurva galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh bobot ketidakpastian khas: $5\%$ di frekuensi rendah ($0{,}05$), $50\%$ di frekuensi menengah ($0{,}50$), dan $200\%$ di frekuensi tinggi ($2{,}00$). Latihan: hitung besar galat relatif jika pada $\omega = 10\text{ rad/s}$, $|P_0|=2{,}0$ dan $|P - P_0|=0{,}8$. (Kunci: $0{,}8/2{,}0 = 0{,}40$ atau $40\%$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model ketidakpastian aditif atau invers multiplikatif secara rinci.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada perhitungan batas $|T(j\omega)|$ di Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $W_m$ konstan kecil di seluruh frekuensi sehingga mengabaikan ketidakpastian besar pada frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian akibat tunda waktu (<em>time delay</em>) murni</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan mengapa delay murni $e^{-\tau s}$ menyebabkan ketidakpastian multiplikatif mencapai $200\%$ pada frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung magnitudo galat relatif akibat tunda waktu $\tau$ dan frekuensi di mana $|e^{-j\omega\tau}-1|=2$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fasa tanpa perubahan magnitudo; aproksimasi Padé orde satu; puncak $|e^{-j\omega\tau} - 1| = 2$ saat $\omega\tau = \pi$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$|\Delta_m(j\omega)| = |e^{-j\omega\tau} - 1| = 2\left|\sin\left(\frac{\omega\tau}{2}\right)\right|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur tunda waktu maksimum $\tau$ (komputasi, sensor, transportasi). 2. Evaluasi $|e^{-j\omega\tau} - 1|$ pada rentang frekuensi kerja. 3. Batasi bandwidth loop tertutup jauh di bawah $1/\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tunda $\tau = 0{,}05\text{ s}$, ketidakpastian mencapai $200\%$ ($|e^{-j\omega\tau}-1| = 2$) saat $\omega = \pi / 0{,}05 = 62{,}83\text{ rad/s}$. Latihan: hitung frekuensi pertama ketika ketidakpastian mencapai $200\%$ untuk $\tau = 0{,}1\text{ s}$. (Kunci: $\omega = \pi / 0{,}1 = 31{,}42\text{ rad/s}$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prediktor Smith untuk kompensasi delay panjang (dibahas dalam konteks loop proses di Buku 79).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa $|T(j\omega)|$ harus turun di bawah $0{,}50$ pada frekuensi tinggi (Bab 14A).</p>
  <h4>Kesalahan umum</h4><p>Menghitung bandwidth kendali seakan-akan sistem komputer dan sensor memiliki tunda nol.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi gangguan beban eksternal dan derau sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan rentang frekuensi gangguan beban (umumnya rendah) dari derau pengukuran sensor (umumnya tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan lokasi injeksi gangguan masukan, gangguan keluaran, dan derau sensor pada diagram blok.</p>
  <h4>Poin bahasan</h4><p>Gangguan beban $d(t)$ frekuensi rendah; derau sensor $n(t)$ frekuensi tinggi; perbedaan jalur masuk ke keluaran $y$ dan usaha kendali $u$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$y = S d_o + P S d_i - T n + T r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar diagram blok umpan balik standar dengan input $r, d_i, d_o, n$. 2. Turunkan kontribusi masing-masing ke keluaran $y$ dan sinyal kendali $u$. 3. Tentukan rentang frekuensi dominan tiap sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal getaran mesin $120\text{ Hz}$ yang terbaca oleh encoder adalah derau sensor $n$ frekuensi tinggi, sedangkan perubahan beban berat perlahan adalah gangguan $d_i$ frekuensi rendah. Latihan: fungsi transfer mana yang meneruskan derau sensor $n$ ke keluaran $y$? (Kunci: fungsi sensitivitas komplementer $T$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan spektrum rapat daya (PSD) stokastik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan pembentukan loop (<em>loop shaping</em>) pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menukar peran $S$ dan $T$ sehingga menekan derau sensor di frekuensi rendah dan mengabaikannya di frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan filosofi kendali robust versus kendali adaptif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kapan pengendali parameter-tetap (robust) cukup dan kapan parameter-berubah (adaptif) diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara strategi robust dan adaptif berdasarkan kecepatan dan besar variasi parameter plant.</p>
  <h4>Poin bahasan</h4><p>Kendali robust: satu pengendali tetap untuk seluruh himpunan ketidakpastian; kendali adaptif: pengendali memodifikasi parameter secara daring; trade-off konservatisme kinerja vs kerumitan stabilitas [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Robust: $K(s)$ tetap, menjamin stabil untuk $\forall P \in \mathcal{P}$; Adaptif: $K(s, \hat{\theta}(t))$ berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah variasi parameter terjadi sangat cepat atau lambat. 2. Uji apakah satu pengendali tetap masih memberi kinerja memadai di seluruh rentang ekstrem. 3. Pilih robust bila memadai; beralih ke <em>gain scheduling</em>/adaptif bila variasi terlalu besar bagi satu pengendali tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ketidakpastian massa hanya $\pm 20\%$, kendali robust satu-setelan biasanya jauh lebih aman dan sederhana. Jika daya dorong roket atau kecepatan pesawat berubah lintas beberapa orde, diperlukan <em>gain scheduling</em> atau adaptif. Latihan: mana yang lebih sesuai untuk menghadapi resonansi frekuensi tinggi tak termodelkan yang cepat? (Kunci: kendali robust, karena adaptif terlalu lambat mengikuti dinamika cepat tersebut.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali adaptif robust gabungan.</p>
  <h4>Keterkaitan</h4><p>Membuka jembatan dari Bab 12–15 menuju Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kendali adaptif untuk mengatasi ketidakpastian derau atau resonansi cepat yang seharusnya disaring secara robust.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fungsi Sensitivitas S, Komplementer T, dan Trade-off Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bahasa fundamental kendali robust—empat fungsi transfer loop tertutup, terutama $S$ dan $T$, beserta batas aljabar fundamental $S + T = 1$ [S2][S3].</p>
  <details>
  <summary><h3>A. Definisi fungsi sensitivitas $S(s)$ dan komplementer $T(s)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mendefinisikan $S$ dan $T$ dari loop terbuka $L(s) = P(s)K(s)$ dan mengaitkan artinya secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ekspresi $S(s)$ dan $T(s)$ serta menafsirkan makna besarnya di frekuensi rendah dan tinggi.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas $S = (1+L)^{-1}$ (ukuran penolakan gangguan dan sensitivitas terhadap variasi plant); komplementer $T = L(1+L)^{-1}$ (ukuran pelacakan referensi dan penolakan derau sensor) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$S(s) = \frac{1}{1 + L(s)}$, $T(s) = \frac{L(s)}{1 + L(s)}$, dengan $L(s) = P(s)K(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung loop terbuka $L(s) = P(s)K(s)$. 2. Bentuk $S = 1/(1+L)$ dan $T = L/(1+L)$. 3. Plot magnitudo $|S(j\omega)|$ dan $|T(j\omega)|$ terhadap frekuensi dalam satuan dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada frekuensi rendah $\omega = 0{,}1\text{ rad/s}$ berlaku $|L(j0{,}1)| = 20 \gg 1$ (untuk $L$ berfasa mendekati $0^\circ$, nilai $|1+L| \approx 21$), maka aproksimasi umumnya adalah $|S| \approx 1/|L| = 0{,}050$ (gangguan ditekan sekitar $95\%$) dan $|T| \approx 1{,}00$. Latihan: tentukan aproksimasi $|S|$ dan $|T|$ jika pada frekuensi tinggi berlaku $|L| = 0{,}1 \ll 1$ (asumsikan fasa sembarang). (Kunci: $|S| \approx 1{,}00$ dan $|T| \approx |L| = 0{,}10$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas generalisasi matriks $S = (I + L)^{-1}$ dengan nilai singular secara rinci (hanya pengantar di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep domain frekuensi yang menjadi bahasa standar kendali robust [S3].</p>
  <h4>Kesalahan umum</h4><p>Membuat $|L|$ sangat besar di frekuensi tinggi dengan harapan baik $S$ maupun $T$ sama-sama kecil.</p>
  </details>
  <details>
  <summary><h3>B. Identitas aljabar $S(s) + T(s) = 1$ dan batasan fundamental</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa seorang perancang tidak mungkin membuat $|S|$ dan $|T|$ keduanya kecil pada frekuensi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan identitas $S + T = 1$ untuk menjelaskan pembagian pita frekuensi desain kendali.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi $|S| + |T| \ge 1$ di setiap frekuensi; strategi <em>low frequency</em> ($|S| \ll 1, |T| \approx 1$) dan <em>high frequency</em> ($|T| \ll 1, |S| \approx 1$); daerah transisi di sekitar $\omega_{gc}$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$S(s) + T(s) = 1 \implies |S(j\omega)| + |T(j\omega)| \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi sumbu frekuensi menjadi pita rendah (gangguan/referensi), transisi (bandwidth), dan tinggi (derau/ketidakpastian). 2. Targetkan $|S| \ll 1$ pada pita rendah dan $|T| \ll 1$ pada pita tinggi. 3. Jaga agar puncak keduanya di daerah transisi tidak melonjak ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada frekuensi $1\text{ rad/s}$ perancang berhasil mencapai $|S(j1)| = 0{,}10$, maka menurut ketaksamaan segitiga $|T(j1)| \ge 1 - 0{,}10 = 0{,}90$. Latihan: dapatkah sebuah pengendali menghasilkan $|S(j5)| = 0{,}2$ sekaligus $|T(j5)| = 0{,}3$? (Kunci: tidak mungkin, karena $0{,}2 + 0{,}3 = 0{,}5 \lt 1$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integral sensitivitas Bode (<em>waterbed effect</em>) secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama perlunya pembobotan frekuensi pada Bab 15 ($H_\infty$ <em>mixed sensitivity</em>).</p>
  <h4>Kesalahan umum</h4><p>Menuntut spesifikasi penolakan gangguan dan penolakan derau pada frekuensi yang persis sama.</p>
  </details>
  <details>
  <summary><h3>C. Puncak sensitivitas $M_s$ dan kaitannya dengan margin kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan nilai maksimum $M_s = \|S\|_\infty$ sebagai ukuran tunggal kehandalan yang lebih kuat daripada GM/PM terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nilai puncak $M_s$ ke batas bawah margin fasa dan margin penguatan.</p>
  <h4>Poin bahasan</h4><p>Arti geometris $1/M_s$ sebagai jarak terdekat kurva Nyquist $L(j\omega)$ ke titik kritis $-1$; nilai aman rekayasa umumnya $M_s \le 2{,}0$ ($6{,}02\text{ dB}$) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_s = \max_\omega |S(j\omega)| = \frac{1}{\min_\omega |1 + L(j\omega)|}$; $\text{GM} \ge \frac{M_s}{M_s - 1}$ dan $\text{PM} \ge 2\arcsin\left(\frac{1}{2M_s}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari nilai puncak $M_s$ dari plot Bode $|S(j\omega)|$. 2. Hitung batas bawah GM dan PM yang dijamin oleh $M_s$. 3. Jika $M_s \gt 2{,}0$, kurangi bandwidth atau tambahkan peredam fasa (misalnya lead) di sekitar $\omega_{gc}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nilai target standar $M_s = 2{,}0$, dijamin $\text{GM} \ge 2{,}0$ ($6{,}02\text{ dB}$) dan $\text{PM} \ge 2\arcsin(0{,}25) \approx 28{,}96^\circ$. Latihan: hitung batas bawah GM yang dijamin apabila $M_s = 1{,}5$. (Kunci: $\text{GM} \ge 1{,}5 / 0{,}5 = 3{,}00$ atau $9{,}54\text{ dB}$.)</p>
  <h4>Batas Cakupan</h4><p>Nilai $M_s$ yang bagus tetap perlu diperiksa bersama puncak $M_t = \|T\|_\infty$.</p>
  <h4>Keterkaitan</h4><p>Menguatkan analisis margin LQR di Bab 7E dan margin <em>pole placement</em> di Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Merasa puas dengan PM $50^\circ$ padahal $M_s$ melonjak di atas $3{,}0$ karena titik $-1$ didekati dari arah lain pada diagram Nyquist.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas kendali $KS(s)$ dan risiko saturasi aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memantau fungsi transfer dari derau sensor dan referensi ke usaha kendali $u(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas atas $|K(j\omega)S(j\omega)|$ agar aktuator tidak mengalami saturasi akibat derau.</p>
  <h4>Poin bahasan</h4><p>Peran $KS$ sebagai penghubung $r, n \to u$; efek lonjakan $KS$ frekuensi tinggi akibat diferensiator murni; pemakaian filter roll-off [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$u = K S (r - d_o - n) - T d_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk fungsi transfer $KS(s) = \frac{K(s)}{1 + P(s)K(s)}$. 2. Plot $|KS(j\omega)|$ pada pita derau sensor. 3. Pastikan penguatan maksimum di pita derau tidak melampaui batas puncak $u_{\max}$ dibagi amplitudo derau.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika amplitudo derau sensor adalah $0{,}05\text{ V}$ dan puncak $|KS|$ di frekuensi derau mencapai $40$, maka fluktuasi sinyal kendali mencapai $2{,}0\text{ V}$ (berisiko memanaskan motor). Latihan: hitung batas $|KS|$ maksimum agar derau $0{,}02\text{ V}$ tidak menghasilkan riak $u$ di atas $0{,}5\text{ V}$. (Kunci: $|KS| \le 0{,}5 / 0{,}02 = 25{,}0$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kelelahan mekanis aktuator akibat getaran berulang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke pembobotan $W_u KS$ pada <em>mixed sensitivity</em> Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat plot keluaran $y(t)$ yang tampak mulus padahal sinyal $u(t)$ berayun liar antara batas saturasi.</p>
  </details>
  <details>
  <summary><h3>E. Efek <em>waterbed</em> secara kualitatif dan batas bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa menekan $|S|$ terlalu dalam di satu rentang frekuensi memaksa puncak $|S|$ naik di rentang frekuensi lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan intuisi trade-off luas area di bawah kurva $\ln|S(j\omega)|$ terhadap pemilihan bandwidth aman.</p>
  <h4>Poin bahasan</h4><p>Gambaran intuitif integral Bode $\int_0^\infty \ln|S(j\omega)|\,d\omega = 0$ untuk plant stabil relatif derajat $\ge 2$; dampak pole paruh kanan (RHP) atau zero RHP terhadap batas atas bandwidth [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Zero RHP di $z$ membatasi bandwidth $\omega_{bw} \lesssim z/2$; pole RHP di $p$ menuntut bandwidth $\omega_{bw} \gtrsim 2p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah plant memiliki tunda waktu, zero RHP, atau pole RHP. 2. Tetapkan bandwidth target di antara batas bawah (stabilisasi/penolakan gangguan) dan batas atas (derau/zero RHP). 3. Hindari memaksakan $|S|$ turun ekstrem di luar kebutuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Plant dengan zero paruh kanan di $z = 4\text{ rad/s}$ umumnya tidak aman didesain memiliki bandwidth di atas $2\text{ rad/s}$ karena puncak $|S|$ akan melonjak tajam. Latihan: sebutkan arah batas bandwidth jika plant justru memiliki pole tidak stabil di $p = 3\text{ rad/s}$. (Kunci: bandwidth harus cukup cepat, umumnya di atas $6\text{ rad/s}$ untuk menstabilkannya.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan pembuktian rumus integral kompleks Cauchy.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup analisis sensitivitas sebelum masuk ke syarat kestabilan robust Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Berusaha memperkecil $|S|$ sedalam mungkin di seluruh pita frekuensi pada sistem yang memiliki zero RHP atau tunda besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kestabilan Robust dan Syarat Small-Gain Multiplikatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah pemahaman tentang ketidakpastian model dan fungsi $T(s)$ menjadi kriteria numerik tegas untuk menjamin sistem tetap stabil di seluruh keluarga plant [S3].</p>
  <details>
  <summary><h3>A. Syarat kestabilan robust multiplikatif $|T(j\omega)\Delta_m(j\omega)| \lt 1$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan teorema <em>small-gain</em> pada loop dengan ketidakpastian multiplikatif untuk menghitung batas atas $|T(j\omega)|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung batas maksimum $|T(j\omega)|$ dalam nilai mutlak dan desibel dari persentase ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Kondisi $|W_m(j\omega)T(j\omega)| \lt 1$ untuk seluruh $\omega$; arti fisik: ketika ketidakpastian plant membesar di frekuensi tinggi, loop harus cepat melemah (<em>roll-off</em>) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\|W_m T\|_\infty \lt 1 \iff |T(j\omega)| \lt \frac{1}{|W_m(j\omega)|} \quad \forall\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan kurva batas ketidakpastian $|W_m(j\omega)|$. 2. Hitung batas izin $1/|W_m(j\omega)|$ dan konversikan ke dB ($20\log_{10}$). 3. Bandingkan kurva $|T(j\omega)|$ pengendali terhadap batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil Python terverifikasi untuk ketidakpastian multiplikatif: pada frekuensi rendah $5\%$ ($0{,}05$) $\to |T| \lt 20{,}00$ ($26{,}02\text{ dB}$); frekuensi menengah $50\%$ ($0{,}50$) $\to |T| \lt 2{,}00$ ($6{,}02\text{ dB}$); frekuensi tinggi $200\%$ ($2{,}00$) $\to |T| \lt 0{,}50$ ($-6{,}02\text{ dB}$). Latihan: hitung batas $|T|$ dalam rasio dan dB jika ketidakpastian sebesar $25\%$. (Kunci: $|T| \lt 4{,}00$ atau $12{,}04\text{ dB}$.)</p>
  <h4>Batas Cakupan</h4><p>Merupakan syarat cukup (bisa sedikit konservatif untuk ketidakpastian parametrik riil).</p>
  <h4>Keterkaitan</h4><p>Menerapkan model ketidakpastian Bab 12B dan fungsi $T$ dari Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa syarat $|T\Delta_m| \lt 1$ hanya pada frekuensi crossover lalu melupakan frekuensi resonansi struktural di atasnya.</p>
  </details>
  <details>
  <summary><h3>B. Konflik kinerja nominal versus kestabilan robust</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperlihatkan benturan antara syarat kinerja $|W_p S| \lt 1$ dan syarat kestabilan robust $|W_m T| \lt 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi zona frekuensi tempat kedua syarat saling bertentangan.</p>
  <h4>Poin bahasan</h4><p>Syarat kinerja nominal ($|W_p S| \lt 1$), syarat kestabilan robust ($|W_m T| \lt 1$); ketaksamaan $\min(|W_p|, |W_m|) \lt 1$ akibat $S + T = 1$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap frekuensi, tidak mungkin keduanya bernilai besar sekaligus: jika $|W_m(j\omega)| \ge 1$ maka $|W_p(j\omega)|$ harus kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot kurva $|1/W_m(j\omega)|$ dan target $|1/W_p(j\omega)|$ pada sumbu frekuensi yang sama. 2. Pastikan frekuensi potong kinerja berada jauh di bawah frekuensi tempat $|W_m|$ melewati $1$ ($0\text{ dB}$). 3. Bila bertabrakan, turunkan tuntutan bandwidth kinerja atau kurangi ketidakpastian model.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena pada ketidakpastian tinggi $200\%$ diwajibkan $|T| \lt 0{,}50$, maka di frekuensi tersebut $|S| \ge 1 - 0{,}50 = 0{,}50$, sehingga penolakan gangguan tidak bisa dituntut lebih baik dari $-6\text{ dB}$. Latihan: jika di frekuensi $10\text{ rad/s}$ ketidakpastian mencapai $100\%$ ($|W_m|=1$), berapa batas bawah $|S|$ jika $|T| \lt 1$? (Kunci: syarat $S+T=1$ masih memungkinkan kompromi sekitar $0{,}5$–$1$, tetapi tidak mungkin $|S| \ll 1$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian analitik <em>robust performance</em> (RP) menggunakan $|W_pS| + |W_mT| \lt 1$ penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke bobot <em>mixed sensitivity</em> pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan target bandwidth kinerja di atas frekuensi di mana ketidakpastian plant sudah mencapai $100\%$.</p>
  </details>
  <details>
  <summary><h3>C. Makna grafis ketidakpastian pada diagram Nyquist</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memvisualisasikan keluarga plant terganggu sebagai cakram lingkaran berpusat di titik nominal $L_0(j\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah sebuah cakram ketidakpastian masih menjauhi titik kritis $-1$ pada bidang Nyquist.</p>
  <h4>Poin bahasan</h4><p>Cakram berpusat di $L_0(j\omega)$ berjari-jari $|W_m(j\omega)L_0(j\omega)|$; kesetaraan geometri dengan $|W_m T| \lt 1$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pusat ke $-1$ adalah $|1 + L_0|$; jari-jari cakram adalah $|W_m L_0|$; syarat aman: $|W_m L_0| \lt |1 + L_0|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar kurva nominal $L_0(j\omega)$ pada bidang kompleks. 2. Pada beberapa frekuensi uji, gambar lingkaran berjari-jari $|W_m(j\omega)L_0(j\omega)|$. 3. Pastikan tidak satu pun lingkaran mencakup titik $(-1, 0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika di $\omega = 5\text{ rad/s}$ diketahui $|L_0| = 1{,}0$, $|1+L_0| = 1{,}2$, dan ketidakpastian $|W_m| = 0{,}5$, maka jari-jari cakram adalah $0{,}5$ yang masih lebih kecil dari jarak $1{,}2$ (aman). Latihan: apakah sistem aman jika $|W_m| = 1{,}5$ pada titik yang sama? (Kunci: tidak terjamin, karena jari-jari $1{,}5 \gt 1{,}2$ sehingga cakram dapat mencakup titik $-1$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku apabila jumlah kutub tak stabil seluruh plant keluarga sama dengan nominal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Nyquist klasik ke kriteria robust modern.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi jarak hanya di frekuensi potong gain $\omega_{gc}$ tanpa mengecek titik terdekat ke $-1$.</p>
  </details>
  <details>
  <summary><h3>D. Uji kestabilan robust secara numerik dengan keluarga sampel plant</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mempraktikkan verifikasi praktis menggunakan simulasi <em>Monte Carlo</em> atau sudut parameter ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kestabilan dan waktu mantap terburuk pada sekumpulan kombinasi parameter ekstrem.</p>
  <h4>Poin bahasan</h4><p>Metode sudut ekstrem (<em>corner testing</em>) untuk parameter batas $[\theta_{\min}, \theta_{\max}]$; metode acak <em>Monte Carlo</em>; komparasi uji sampel dengan jaminan <em>small-gain</em> [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji $N$ sampel parameter $(m_k, b_k, k_k)$; catat $\max_k \operatorname{Re}(\lambda_i)$ dan overshoot terburuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan rentang fisik tiap parameter tidak pasti. 2. Bangkitkan titik sudut ekstrem dan 100–500 sampel acak. 3. Simulasikan respons tertutup serta periksa kutub dan puncak sinyal $u$ pada setiap sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 3 parameter (massa, redaman, kekakuan) yang masing-masing punya batas bawah dan atas, uji sudut ekstrem membutuhkan $2^3 = 8$ simulasi. Latihan: berapa banyak simulasi sudut ekstrem untuk 5 parameter bebas? (Kunci: $2^5 = 32$ simulasi.)</p>
  <h4>Batas Cakupan</h4><p>Uji sampel dapat melewatkan kombinasi resonansi sempit di antara titik sampel.</p>
  <h4>Keterkaitan</h4><p>Menjadi validasi wajib sebelum implementasi <em>gain scheduling</em> (Bab 16) maupun kendali adaptif (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji satu parameter berubah sendirian sambil menganggap kombinasi terburuk tidak mungkin terjadi bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi praktis meningkatkan robustness sebelum mengganti pengendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberi langkah teknis berbiaya rendah untuk memperbesar margin sebelum memasuki sintesis $H_\infty$ kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan tiga tindakan pengamanan robust paling efektif pada loop eksisting.</p>
  <h4>Poin bahasan</h4><p>Penurunan bandwidth; penambahan filter <em>roll-off</em> atau <em>notch</em> pada mode resonansi mekanik; perbaikan kualitas pemodelan dan reduksi delay [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Filter low-pass orde satu: $F(s) = \frac{1}{\tau_f s + 1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa frekuensi di mana $|W_m T|$ melanggar batas $1$. 2. Jika akibat resonansi sempit, terapkan filter <em>notch</em>; jika akibat ketidakpastian umum frekuensi tinggi, turunkan bandwidth atau tambah filter roll-off. 3. Evaluasi ulang $|W_m T|$ dan kinerja transien.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ketidakpastian frekuensi tinggi mulai melanggar batas di $100\text{ rad/s}$, memasang filter <em>roll-off</em> dengan kutub di $40\text{ rad/s}$ menurunkan $|T|$ di atas $100\text{ rad/s}$ tanpa terlalu memengaruhi respons lambat di bawah $5\text{ rad/s}$. Latihan: sebutkan manfaat menurunkan tunda waktu $\tau$ dari sisi kendali robust. (Kunci: memperbesar frekuensi tempat ketidakpastian mencapai $200\%$ sehingga memungkinkan bandwidth lebih tinggi secara aman.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalaan otomatis filter <em>notch</em> adaptif.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan realistis menuju orientasi $H_\infty$ pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti pengendali PID/LQR yang sudah bekerja dengan $H_\infty$ hanya karena resonansi rangka yang sebenarnya mudah diredam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Orientasi Kendali H-tak-hingga dan Mixed Sensitivity</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan pengantar konseptual dan pemetaan desain kendali $H_\infty$ tanpa menyelami derivasi optimasi konveks LMI yang berada di luar cakupan buku pengantar [S3].</p>
  <details>
  <summary><h3>A. Arti norm $H_\infty$ sebagai penguatan puncak terburuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan $\|G\|_\infty$ sebagai rasio energi keluaran terhadap masukan terburuk sepanjang seluruh frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung atau membaca norm $H_\infty$ untuk fungsi transfer SISO dari plot Bode.</p>
  <h4>Poin bahasan</h4><p>Definisi $\|G\|_\infty = \sup_\omega \bar{\sigma}(G(j\omega))$; hubungan dengan norm energi sinyal $\|y\|_2 / \|u\|_2$; kontras norm $H_2$ (rata-rata energi/LQG) dengan norm $H_\infty$ (skenario terburuk) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\|G\|_\infty = \sup_{\omega \in \mathbb{R}} |G(j\omega)|$ (SISO); $\sup_\omega \sigma_{\max}(G(j\omega))$ (MIMO).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot magnitudo respons frekuensi $|G(j\omega)|$ (atau $\sigma_{\max}$ untuk MIMO). 2. Temukan nilai puncak tertingginya di seluruh frekuensi. 3. Konversikan satuan bila perlu (linear ke dB atau sebaliknya).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika fungsi transfer memiliki puncak $+6{,}02\text{ dB}$ pada frekuensi resonansi $12\text{ rad/s}$, maka norm $H_\infty$ bernilai $2{,}00$. Latihan: berapa norm $H_\infty$ sistem orde satu $G(s) = \frac{3}{s+2}$? (Kunci: puncak terjadi di $\omega=0$, yaitu $3/2 = 1{,}50$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian dua-ARE Doyle-Glover-Khargonekar-Francis (DGKF) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi konsep puncak $M_s = \|S\|_\infty$ dari Bab 13C ke optimasi multi-objektif.</p>
  <h4>Kesalahan umum</h4><p>Mengira norm $H_\infty$ adalah nilai pada frekuensi $\omega \to \infty$, padahal simbol $\infty$ berarti nilai supremum (puncak maksimum).</p>
  </details>
  <details>
  <summary><h3>B. Perumusan masalah <em>mixed sensitivity</em> $S/KS/T$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan tiga sasaran desain—penolakan gangguan, batas aktuator, dan ketahanan ketidakpastian—ke satu ketaksamaan norm $H_\infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi pembobot $W_1, W_2, W_3$ dan menjelaskan peran masing-masing blok pada matriks bertumpuk.</p>
  <h4>Poin bahasan</h4><p>Blok $W_1 S$ (kinerja pelacakan dan penolakan gangguan), blok $W_2 KS$ (pembatasan usaha kendali), blok $W_3 T$ (kestabilan robust terhadap ketidakpastian multiplikatif) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\left\|\begin{bmatrix}W_1 S\\ W_2 KS\\ W_3 T\end{bmatrix}\right\|_\infty \lt \gamma$ (target desain $\gamma \le 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih $W_1(s)$ besar di frekuensi rendah untuk menekan $|S|$. 2. Pilih $W_2(s)$ untuk membatasi $|KS|$ di pita derau/saturasi. 3. Pilih $W_3(s)$ menyerupai selubung ketidakpastian $|W_m(s)|$ di frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika perancang mendapati $\gamma = 0{,}85 \lt 1$, berarti ketiga spesifikasi bobot ($W_1S, W_2KS, W_3T$) terpenuhi serentak dengan margin ekstra. Latihan: bobot mana yang harus dinaikkan di frekuensi rendah jika sistem terlalu lambat menolak gangguan beban? (Kunci: $W_1(s)$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis $\mu$ (<em>D-K iteration</em>).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 13D ($KS$), Bab 14A ($W_mT$), dan Bab 14B ($W_pS$) ke satu formulasi standar.</p>
  <h4>Kesalahan umum</h4><p>Memilih $W_1$ dan $W_3$ yang keduanya meminta penguatan besar di frekuensi yang sama sehingga $\gamma$ selalu $\gt 1$ (tidak layak).</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan praktis filter bobot frekuensi $W_1(s)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membentuk kurva $1/|W_1(j\omega)|$ agar mencerminkan batas kesalahan tunak, bandwidth target, dan puncak maksimum $M_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun parameter standar $(M, \omega_b, A)$ pada bobot kinerja orde satu $W_1(s)$.</p>
  <h4>Poin bahasan</h4><p>Bentuk standar Skogestad $W_1(s) = \frac{s/M + \omega_b}{s + \omega_b A}$; arti batas galat rendah $A$, bandwidth $\omega_b$, dan batas puncak $M$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$W_1(s) = \frac{s/M + \omega_b}{s + \omega_b A}$ (misalnya $M=2{,}0$, $A=0{,}01$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan batas puncak sensitivitas $M$ (biasanya $1{,}5$–$2{,}0$). 2. Tetapkan bandwidth minimum $\omega_b$ yang dibutuhkan. 3. Tetapkan batas galat tunak frekuensi rendah $A$ (misalnya $0{,}01$ untuk galat $1\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $M = 2$, $\omega_b = 5\text{ rad/s}$, dan $A = 0{,}01$, diperoleh $W_1(s) = \frac{0{,}5s + 5}{s + 0{,}05}$, sehingga $|S(0)| \le 0{,}01$ dan $|S(\infty)| \le 2{,}0$. Latihan: hitung batas atas $|S(0)|$ jika $A$ diubah menjadi $0{,}05$. (Kunci: $0{,}05$ atau $5\%$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bobot $W_1$ orde tinggi untuk menolak harmonisa tertentu.</p>
  <h4>Keterkaitan</h4><p>Menggunakan parameter $M_s$ yang sama dengan Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $A = 0$ murni tanpa sedikit pergeseran kutub sehingga menyebabkan masalah numerik pada solver $H_\infty$ standar.</p>
  </details>
  <details>
  <summary><h3>D. Alur kerja sintesis $H_\infty$ berbantuan komputer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami langkah praktis memanggil solver modern (<code>mixsyn</code>/<code>hinfsyn</code>) serta menafsirkan hasilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan nilai $\gamma$ dan melakukan verifikasi pasca-sintesis terhadap orde pengendali.</p>
  <h4>Poin bahasan</h4><p>Pembentukan plant tergeneralisasi; panggilan solver; inspeksi nilai $\gamma$; pengurangan orde pengendali karena orde $K(s)$ hasil $H_\infty$ sama dengan orde plant ditambah seluruh bobot [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Orde pengendali $n_K = n_P + n_{W_1} + n_{W_2} + n_{W_3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bangun plant tergeneralisasi beserta filter bobot $W_1, W_2, W_3$. 2. Jalankan solver dan baca nilai optimal $\gamma$. 3. Lakukan uji domain waktu dan periksa apakah pengendali dapat disederhanakan (reduksi orde) untuk mikrokontroler.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika plant berorde $n_P = 4$, bobot $W_1$ berorde $1$, $W_2$ konstan (orde $0$), dan $W_3$ berorde $2$, maka pengendali $H_\infty$ langsung berorde $4 + 1 + 0 + 2 = 7$. Latihan: berapa orde pengendali awal bila $n_P=3, n_{W_1}=1, n_{W_2}=1, n_{W_3}=1$? (Kunci: orde $6$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan rincian kode optimasi konveks LMI/SDP.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan praktis di balik tingginya kompleksitas $H_\infty$ pada tabel perbandingan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerima begitu saja nilai $\gamma = 0{,}99$ tanpa mensimulasikan respons langkah dan memeriksa usaha kendali aktual $u(t)$.</p>
  </details>
  <details>
  <summary><h3>E. Kapan $H_\infty$ sepadan dengan kompleksitasnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberi batasan realistis mengenai aplikasi rekayasa yang benar-benar memerlukan sintesis $H_\infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah masalah proyek cukup diselesaikan dengan LQR/PID atau layak memakai $H_\infty$.</p>
  <h4>Poin bahasan</h4><p>Keunggulan $H_\infty$ pada sistem MIMO berkopling ketat dengan ketidakpastian terukur besar (kedirgantaraan, satelit, hard disk drive, robot presisi tinggi); biaya desain dan orde tinggi [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kelayakan: MIMO + ketidakpastian model tinggi + spesifikasi frekuensi ketat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah LQR atau PID robust gagal memenuhi salah satu spesifikasi di seluruh rentang ketidakpastian. 2. Pastikan data selubung ketidakpastian $W_m(s)$ benar-benar tersedia dari identifikasi. 3. Jika keduanya terpenuhi, investasikan waktu pada sintesis $H_\infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pelacakan head cakram keras atau kendali sikap pesawat tempur mendapat manfaat besar dari $H_\infty$, sedangkan kontrol suhu tangki sederhana umumnya cukup dengan PID/loop proses. Latihan: mengapa data ketidakpastian $W_m$ wajib disusun sebelum memakai $H_\infty$? (Kunci: karena kualitas pengendali $H_\infty$ sepenuhnya bergantung pada keakuratan bobot ketidakpastian yang diberikan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas varian <em>structured</em> $H_\infty$ (<code>hinfstruct</code>).</p>
  <h4>Keterkaitan</h4><p>Menutup segmen kendali robust dan membuka segmen adaptasi titik kerja pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai $H_\infty$ pada model yang belum pernah divalidasi ketidakpastiannya sehingga bobot hanya bersifat tebakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Gain Scheduling untuk Sistem dengan Parameter Berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jembatan paling praktis antara kendali linear dan nonlinier: mengganti parameter pengendali secara terjadwal berdasarkan variabel operasi terukur [S2][S4].</p>
  <details>
  <summary><h3>A. Konsep variabel penjadwalan dan peta titik kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih sinyal fisik terukur yang menjadi penanda perubahan dinamika plant secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih variabel penjadwalan (<em>scheduling variable</em>) yang tepat dan memetakan rentang kerjanya ke titik desain.</p>
  <h4>Poin bahasan</h4><p>Definisi sistem LPV (<em>linear parameter-varying</em>) konseptual; syarat variabel penjadwalan: dapat diukur akurat dan berubah relatif lambat; contoh kecepatan kendaraan, ketinggian terbang, atau sudut lengan [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel penjadwalan $v(t) \in [v_{\min}, v_{\max}]$; pengendali terjadwal $K = K(v(t))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sinyal operasi terukur yang paling kuat mengubah penguatan/kutub plant. 2. Bagi rentang kerja $[v_{\min}, v_{\max}]$ menjadi beberapa titik kesetimbangan representatif. 3. Rancang pengendali linear lokal (PID atau LQR) pada masing-masing titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kendaraan darat, perubahan kecepatan longitudinal $v$ dari $10\text{ m/s}$ ke $30\text{ m/s}$ secara langsung mengubah dinamika kemudi lateral sehingga $v$ menjadi variabel penjadwalan ideal. Latihan: sebutkan contoh variabel penjadwalan yang umum dipakai pada sistem turbin angin. (Kunci: kecepatan angin terukur atau sudut pitch bilah.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis LPV berbasis LMI secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teknik linierisasi titik kesetimbangan dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Memilih variabel penjadwalan yang berubah sangat cepat atau tercemar derau tinggi tanpa penyaringan.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi linear antar-titik penguatan terjadwal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung nilai penguatan pengendali secara mulus di antara dua titik desain yang sudah ditabulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan hasil interpolasi linear beserta pemeriksaan batas rentang.</p>
  <h4>Poin bahasan</h4><p>Rumus interpolasi linear dua titik; keuntungan tabel pencarian (<em>lookup table</em>) di mikrokontroler; penjepitan (<em>clamping</em>) di luar rentang $[v_1, v_2]$ [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$K(v) = K_1 + \frac{v - v_1}{v_2 - v_1}(K_2 - K_1)$ untuk $v_1 \le v \le v_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan titik operasi $v_1 \lt v_2 \lt \dots \lt v_N$ beserta penguatan $K_i$ dalam tabel. 2. Saat operasi, cari interval $[v_i, v_{i+1}]$ yang memuat $v(t)$. 3. Hitung interpolasi linear dan jepit hasil jika $v$ berada di luar batas tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil Python terverifikasi: bila $v = 10 \to K_p = 2{,}00$ dan $v = 30 \to K_p = 0{,}80$, maka pada $v = 15$ diperoleh $K_p = 1{,}70$; pada $v = 20$ diperoleh $K_p = 1{,}40$; dan pada $v = 25$ diperoleh $K_p = 1{,}10$. Latihan: hitung $K_p$ bila $v = 18$ pada tabel yang sama. (Kunci: $2{,}00 + \frac{8}{20}(-1{,}20) = 1{,}52$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpolasi spline kubik atau pemetaan polinomial orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyediakan contoh numerik langsung untuk implementasi praktis kendali adaptif-terjadwal.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ekstrapolasi linear berjalan di luar batas tabel sehingga penguatan bisa berubah negatif dan membuat sistem tak stabil.</p>
  </details>
  <details>
  <summary><h3>C. Peralihan mulus (<em>bumpless transfer</em>) dan laju perubahan jadwal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencegah lonjakan sinyal aktuator saat pengendali berpindah dari satu setelan titik kerja ke setelan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua teknik praktis mencegah hentakan sinyal ketika penguatan berubah.</p>
  <h4>Poin bahasan</h4><p>Lonjakan sesaat akibat sakelar keras; kehalusan interpolasi kontinu; pembatasan laju perubahan <em>rate limiter</em> dan sinkronisasi status integrator pada struktur LQI/PID [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\left|\frac{dv}{dt}\right| \le r_{\max}$ (syarat perubahan lambat terhadap waktu mantap loop).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari sakelar diskrit melompat tajam; gunakan interpolasi kontinu atau hysteresis. 2. Pastikan keadaan integrator dijaga kontinu saat penguatan diperbarui. 3. Uji skenario percepatan perubahan $v(t)$ tercepat dalam simulasi nonlinier.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penguatan berubah dari $2{,}00$ ke $0{,}80$ dalam $1\text{ ms}$ secara melompat saat error $1{,}0$, sinyal $u$ melompat $1{,}20$ unit secara seketika dan memicu kejut torsi. Latihan: mengapa laju perubahan jadwal harus lebih lambat daripada bandwidth loop tertutup? (Kunci: agar dinamika beku-waktu lokal valid dan tidak memicu ketidakstabilan peralihan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bukti stabilitas <em>switched linear systems</em> berbasis Lyapunov bersama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan implementasi pada sistem LQI Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengubah penguatan $K$ dengan tabel tangga diskrit tanpa memperhitungkan lonjakan torsi saat melewati ambang titik.</p>
  </details>
  <details>
  <summary><h3>D. Validasi kestabilan titik beku dan simulasi lintasan penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan perbedaan antara stabilitas di tiap titik tetap versus stabilitas selama sistem bergerak melintasi titik kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol pengujian dua lapis bagi pengendali <em>gain scheduling</em>.</p>
  <h4>Poin bahasan</h4><p>Uji lapis 1: kestabilan titik beku (<em>frozen-time eigenvalues</em>) pada grid rapat; uji lapis 2: simulasi nonlinier penuh dengan variasi cepat $v(t)$ [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik beku: $\operatorname{Re}(\lambda_i(A(v) - B(v)K(v))) \lt 0$ untuk seluruh $v \in [v_{\min}, v_{\max}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kutub loop tertutup pada titik tengah antar-simpul tabel (bukan hanya di simpul desain). 2. Simulasikan sistem nonlinier penuh melewati seluruh rentang $v(t)$ maju dan mundur. 3. Periksa overshoot, margin fasa, dan puncak aktuator sepanjang lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pengendali stabil pada $v=10$ dan $v=30$ belum tentu menjamin stabilitas titik beku pada interpolasi $v=20$ jika struktur matriks $A(v)$ berubah drastis. Latihan: apa yang harus dilakukan bila simulasi lintasan penuh menunjukkan osilasi padahal tiap titik beku stabil? (Kunci: perapat titik desain, perlambat laju transisi, atau pertimbangkan struktur pengendali yang mempertahankan stabilitas lintas titik.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi penerbangan formal untuk sistem safety-critical.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin pengujian keluarga plant dari Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi sistem pada simpul tabel desain tanpa pernah menguji titik tengah maupun lintasan transisi.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan dan batas <em>gain scheduling</em> dibanding adaptif penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa industri jauh lebih banyak memakai <em>gain scheduling</em> daripada MRAC ketika perubahan dinamika sudah terprediksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kesiapan operasional <em>gain scheduling</em> (umpan maju parameter) terhadap MRAC (umpan balik parameter).</p>
  <h4>Poin bahasan</h4><p>Kecepatan adaptasi instan tanpa fase belajar; keterbatasan karena bersifat <em>open-loop</em> terhadap perubahan tak terduga (misalnya kerusakan atau beban tak terukur) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gain scheduling</em>: korelasi diketahui &amp; terukur; Adaptif penuh: parameter tidak diketahui/berubah tak terduga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah perubahan plant dapat diprediksi dari sensor operasi yang andal. 2. Jika ya, gunakan <em>gain scheduling</em> karena mudah diaudit dan diuji luring. 3. Jika perubahan tak terukur dan tidak dapat dimodelkan sebelumnya, pertimbangkan MRAC atau STR.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan dinamika pesawat terhadap ketinggian (densitas udara) dapat dipetakan secara presisi sehingga <em>gain scheduling</em> dominan di aviasi; sedangkan perubahan beban misterius yang terus berganti lebih cocok ditangani adaptif atau robust. Latihan: sebutkan satu kelemahan utama <em>gain scheduling</em> murni. (Kunci: tidak mampu mengoreksi perubahan parameter yang tidak tercermin pada variabel penjadwalan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas <em>adaptive gain scheduling</em> hibrida.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi langsung ke pengantar MRAC pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira <em>gain scheduling</em> otomatis memperbaiki galat akibat keausan mekanik yang tidak terukur oleh sensor penjadwalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Kendali Adaptif Model-Reference (MRAC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan inti kendali adaptif Model-Reference Adaptive Control (MRAC) yang menyesuaikan penguatan secara daring agar keluaran plant mengikuti model acuan ideal [S4].</p>
  <details>
  <summary><h3>A. Arsitektur dasar MRAC: plant, model acuan, dan mekanisme adaptasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan empat blok utama MRAC serta arah aliran sinyal kesalahan penyesuaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram blok konseptual MRAC dan menjelaskan fungsi tiap bloknya.</p>
  <h4>Poin bahasan</h4><p>Blok model acuan ($y_m$), blok plant tak diketahui ($y$), pengendali parameter-berubah ($\hat{\theta}(t)$), dan mekanisme pembaruan parameter dari galat pelacakan $e = y - y_m$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$e(t) = y(t) - y_m(t)$; sinyal acuan $r(t)$; parameter adaptif $\hat{\theta}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih model acuan $G_m(s)$ yang mewakili perilaku transien ideal (misalnya orde satu/dua stabil). 2. Definisikan galat pelacakan $e = y - y_m$. 3. Hubungkan galat $e$ ke hukum adaptasi yang terus menggeser $\hat{\theta}(t)$ hingga $e \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target respons memiliki konstanta waktu $0{,}5\text{ s}$, model acuan dapat dipilih $G_m(s) = \frac{2}{s+2}$. Latihan: apa perbedaan utama sinyal galat $e$ pada MRAC dibanding PID biasa? (Kunci: pada PID $e = r - y$, sedangkan pada MRAC $e = y - y_m$ untuk menyamakan perilaku plant dengan model acuan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain MRAC untuk plant orde tinggi dengan derajat relatif $\ge 2$.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kontras adaptif terhadap <em>gain scheduling</em> di Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Memilih model acuan $G_m(s)$ jauh lebih cepat daripada kapasitas fisik aktuator plant sehingga memicu saturasi dan divergensi parameter.</p>
  </details>
  <details>
  <summary><h3>B. Aturan MIT (pendekatan gradien) dan keterbatasan kestabilannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan metode historis pertama MRAC berbasis penurunan gradien fungsi biaya $J = \frac{1}{2}e^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan pembaruan parameter aturan MIT dan menjelaskan mengapa ia bisa tak stabil saat amplitudo acuan besar.</p>
  <h4>Poin bahasan</h4><p>Turunan parsial sensitivitas $\frac{\partial e}{\partial \theta}$; hukum $\dot{\theta} = -\gamma e \frac{\partial e}{\partial \theta}$; sensitivitas laju adaptasi $\gamma$ terhadap besarnya $r(t)$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{d\theta}{dt} = -\gamma e \frac{\partial e}{\partial \theta}$ dengan $\gamma \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan fungsi biaya lokal $J(\theta) = \frac{1}{2}e^2$. 2. Hitung arah gradien negatif $-\frac{\partial J}{\partial \theta} = -e\frac{\partial e}{\partial \theta}$. 3. Integrasikan laju perubahan $\theta$ dengan faktor skala $\gamma$ kecil dan uji terhadap berbagai amplitudo $r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk masalah sederhana penskalaan penguatan $y = \theta k u_c$ dengan $y_m = k_0 u_c$, aturan MIT menghasilkan $\dot{\theta} = -\gamma e y_m$. Jika amplitudo $u_c$ naik 5 kali lipat, penguatan efektif loop adaptasi naik 25 kali lipat! Latihan: mengapa kenaikan amplitudo acuan berisiko membuat aturan MIT tidak stabil? (Kunci: karena laju adaptasi bergantung kuadratik pada besar sinyal sehingga dapat melewati batas kestabilan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas normalisasi penuh aturan MIT yang kompleks.</p>
  <h4>Keterkaitan</h4><p>Memotivasi peralihan ke hukum adaptasi berbasis Lyapunov di subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan laju adaptasi $\gamma$ secara agresif agar konvergensi cepat tanpa menyadari risiko osilasi parameter.</p>
  </details>
  <details>
  <summary><h3>C. Hukum adaptasi berbasis Lyapunov untuk jaminan kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana teori Lyapunov menggantikan aturan MIT agar seluruh sinyal tetap terbatas dan $e(t) \to 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan desain hukum adaptasi Lyapunov dari penurunan gradien MIT.</p>
  <h4>Poin bahasan</h4><p>Kandidat Lyapunov gabungan galat keadaan dan galat parameter $V(e, \tilde{\theta}) = \frac{1}{2}e^2 + \frac{1}{2\gamma}\tilde{\theta}^2$; pembatalan suku silang melalui pemilihan $\dot{\hat{\theta}}$; sifat jaminan kestabilan global pada sistem ideal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = \frac{1}{2}\left(e^2 + \frac{1}{\gamma}\tilde{\theta}^2\right)$, di mana $\tilde{\theta} = \hat{\theta} - \theta^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Turunkan persamaan dinamika galat $e$ yang memuat galat parameter $\tilde{\theta}$. 2. Bentuk fungsi Lyapunov positif pasti yang memuat $e^2$ dan $\tilde{\theta}^2$. 3. Pilih hukum pembaruan $\dot{\hat{\theta}}$ sedemikian rupa sehingga suku silang $\tilde{\theta}$ saling meniadakan dan $\dot{V} \le 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk plant orde satu $\dot{y} = -a y + b u$ dan model $\dot{y}_m = -a_m y_m + b_m r$ ($b \gt 0$), pemilihan hukum Lyapunov memberi $\dot{V} = -a_m e^2 \le 0$ sehingga galat pelacakan $e(t)$ dijamin meluruh menuju nol tanpa bergantung batas amplitudo $r$. Latihan: apa makna kondisi $\dot{V} \le 0$ (bukan $\lt 0$)? (Kunci: menjamin semua sinyal terbatas dan galat $e \to 0$, meskipun $\hat{\theta}$ belum tentu konvergen ke nilai sejati $\theta^*$ tanpa eksitasi memadai.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekstensi lemma Barbalat secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan intuisi fungsi energi Lyapunov yang telah dikenalkan pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan parameter adaptif $\hat{\theta}$ selalu menebak parameter fisik asli secara tepat hanya karena galat pelacakan $e$ sudah nol.</p>
  </details>
  <details>
  <summary><h3>D. Syarat <em>persistent excitation</em> (PE) dan fenomena <em>parameter drift</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperingatkan dua bahaya klasik implementasi adaptif nyata: kurangnya kekayaan sinyal acuan dan pengaruh gangguan/derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sinyal referensi konstan belum cukup menjamin konvergensi parameter.</p>
  <h4>Poin bahasan</h4><p>Arti intuitif <em>persistent excitation</em> (sinyal acuan cukup kaya frekuensi untuk membedakan parameter); fenomena hanyutnya parameter (<em>drift</em>) akibat gangguan kecil saat PE tidak terpenuhi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal tangga konstan memiliki orde eksitasi rendah; penjumlahan sinusoida memberi eksitasi lebih kaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa berapa banyak parameter yang diadaptasi secara daring. 2. Pastikan sinyal acuan memiliki komponen frekuensi cukup banyak saat proses identifikasi/adaptasi. 3. Jika operasi dominan konstan, pasang mekanisme pengaman seperti <em>dead-zone</em> atau kebocoran ($\sigma$-modification).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengendali mencoba menyesuaikan $2$ parameter tak diketahui dengan masukan $r(t)$ hanya berupa satu angka konstan $r=1$, tak terhingga banyak kombinasi parameter memberi hasil yang sama. Latihan: sebutkan satu cara sederhana mencegah parameter hanyut tanpa batas saat ada derau sensor kecil. (Kunci: aktifkan <em>dead-zone</em> saat $|e|$ berada di bawah tingkat derau atau tambahkan istilah kebocoran $\sigma$-modification.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi kovarians penguatan adaptasi.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan peringatan keandalan sistem adaptif pada Bab 19C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan MRAC murni di lapangan pada setpoint konstan terus-menerus tanpa proteksi batas parameter (<em>projection</em>) atau <em>dead-zone</em>.</p>
  </details>
  <details>
  <summary><h3>E. Laju adaptasi $\gamma$ dan risiko interaksi dengan dinamika tak termodelkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan mengapa adaptasi terlalu cepat dapat merusak kestabilan ketika plant nyata memiliki mode frekuensi tinggi yang diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih laju adaptasi $\gamma$ konservatif serta memasang batas saturasi parameter.</p>
  <h4>Poin bahasan</h4><p>Interaksi adaptasi cepat dengan tunda waktu dan mode lentur (<em>Rohrs counterexample</em> konseptual); manfaat membatasi $\hat{\theta} \in [\theta_{\min}, \theta_{\max}]$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang aman: adaptasi cukup cepat mengikuti perubahan beban, namun jauh lebih lambat dari frekuensi resonansi rangka.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai simulasi dengan nilai $\gamma$ sangat kecil. 2. Uji ketahanan dengan memasukkan tunda waktu dan derau sensor realistis ke model simulasi. 3. Pasang batas keras (<em>projection</em>) agar $\hat{\theta}$ tidak pernah masuk ke wilayah tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem yang mengalami perubahan massa perlahan selama puluhan detik, mengatur $\gamma$ agar adaptasi konvergen dalam 3–5 detik sudah memadai dan jauh lebih aman dibanding memaksa konvergensi 0,1 detik. Latihan: apa yang terjadi jika adaptasi berusaha mengikuti lonjakan derau sensor berfrekuensi tinggi? (Kunci: parameter berosilasi liar dan sistem dapat kehilangan kestabilan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan MRAC robust orde tinggi secara formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyeimbang realistis sebelum beralih ke pengantar STR pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menguji MRAC hanya pada model ideal tanpa tunda waktu, lalu langsung mengaktifkannya pada perangkat keras fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengantar Kendali Adaptif Self-Tuning Regulator (STR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan arsitektur adaptif tak-langsung (<em>indirect adaptive control</em>) yang memisahkan tahap estimasi parameter plant dan tahap perancangan pengendali [S4].</p>
  <details>
  <summary><h3>A. Prinsip kepastian ekuivalen (<em>certainty equivalence</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami dua blok utama STR: estimator parameter daring dan blok desain pengendali otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan arsitektur MRAC (adaptasi langsung penguatan) dari STR (estimasi plant lalu hitung ulang pengendali).</p>
  <h4>Poin bahasan</h4><p>Blok estimator menghasilkan $\hat{\theta}(t)$ (model plant); blok desain menghitung $K(\hat{\theta})$ seolah-olah estimasi tersebut tepat sama dengan parameter sejati [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Alur STR: $(u, y) \to \text{Estimator} \to \hat{\theta} \to \text{Desain } K(\hat{\theta}) \to u$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih struktur model parametrik sederhana untuk plant. 2. Gunakan estimator daring untuk memperbarui parameter $\hat{\theta}$ setiap cuplik. 3. Masukkan $\hat{\theta}$ ke rumus perancangan (misalnya <em>pole placement</em> atau LQR) untuk memperbarui $K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem dengan massa beban berubah, STR terlebih dahulu menaksir nilai $\hat{m}$ dari data gaya dan percepatan, lalu langsung memperbarui penguatan proporsional-turunan $K_p(\hat{m}), K_d(\hat{m})$. Latihan: mengapa pendekatan ini disebut kendali adaptif tak langsung? (Kunci: karena yang diestimasi langsung adalah parameter plant, bukan parameter pengendali.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi matematis algoritme <em>Recursive Least Squares</em> (RLS) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan kendali adaptif dari Bab 17 dengan memanfaatkan kembali rumus Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan pembaruan pengendali seketika saat awal penyalaan sebelum estimator memiliki data awal yang masuk akal.</p>
  </details>
  <details>
  <summary><h3>B. Konsep umum estimasi parameter kuadrat terkecil rekursif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberi gambaran intuitif bagaimana komputer memperbarui tebakan parameter setiap kali data baru tiba tanpa menyimpan seluruh riwayat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi faktor pelupa (<em>forgetting factor</em> $\lambda_f$) pada pelacakan parameter yang berubah.</p>
  <h4>Poin bahasan</h4><p>Ide pembaruan $\hat{\theta}_k = \hat{\theta}_{k-1} + L_k \varepsilon_k$; peran galat prediksi $\varepsilon_k$; makna faktor pelupa $0{,}95 \le \lambda_f \le 1{,}00$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_f = 1$ (bobot semua data sama, cocok untuk parameter tetap); $\lambda_f \lt 1$ (melupakan data lama, cocok untuk parameter berubah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun persamaan regresi linear terhadap parameter plant yang tidak diketahui. 2. Hitung selisih prediksi terhadap pengukuran aktual $\varepsilon_k$. 3. Perbarui $\hat{\theta}_k$ dengan bobot faktor pelupa $\lambda_f$ sesuai kecepatan perubahan parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\lambda_f = 0{,}98$ pada periode cuplik $T_s = 0{,}1\text{ s}$, jendela memori efektifnya kira-kira $1/(1-0{,}98) = 50$ sampel atau $5{,}0\text{ s}$. Latihan: hitung jendela memori efektif dalam sampel jika $\lambda_f = 0{,}95$. (Kunci: $1 / 0{,}05 = 20$ sampel.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah <em>covariance windup</em> secara rinci (dirujuk ke pustaka identifikasi sistem dan [S4]).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman tentang kebutuhan sinyal kaya pada Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Mengatur faktor pelupa terlalu kecil (misalnya $\lambda_f = 0{,}7$) sehingga estimasi parameter melompat liar mengikuti derau sensor.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan STR dengan <em>auto-tuning</em> PID industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan wujud paling populer dari konsep STR yang benar-benar banyak digunakan pada PLC dan kendali proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan <em>auto-tuning</em> satu kali (komisioning) dari adaptasi daring berkelanjutan.</p>
  <h4>Poin bahasan</h4><p>Uji estafet/langkah untuk mengidentifikasi penguatan DC, konstanta waktu, dan tunda; perhitungan otomatis parameter PID; keamanan membekukan parameter setelah tuning selesai [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus <em>auto-tuning</em>: Eksitasi $\to$ Estimasi $(K, \tau, L)$ $\to$ Hitung $(K_p, T_i, T_d)$ $\to$ Kunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan prosedur uji gangguan/estafet terkendali saat komisioning. 2. Hitung perkiraan parameter model sederhana dari respons. 3. Terapkan rumus penalaan dan kunci parameter agar tidak terganggu derau operasi harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak pengatur suhu industri menggunakan <em>auto-tuning</em> satu kali di awal untuk mendapatkan penguatan optimal, lalu beroperasi sebagai PID tetap sepanjang tahun. Latihan: mengapa mengunci parameter setelah komisioning lebih aman bagi proses stabil? (Kunci: karena mencegah risiko <em>parameter drift</em> dan ketidakstabilan saat sinyal operasi datar.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail aturan penalaan PID Ziegler-Nichols/SIMC (dibahas pada Buku 74).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori modern kembali ke perangkat industri yang dikenal pembaca.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan adaptasi daring terus-menerus pada sistem proses yang parameternya sebenarnya hampir tidak pernah berubah.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme pengaman (<em>supervisory jacket</em>) pada sistem adaptif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan bahwa kendali adaptif industri wajib dibungkus logika pengawas agar tetap aman ketika estimator gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang minimal tiga aturan pengaman (<em>safety interlock</em>) sebelum menyalakan STR.</p>
  <h4>Poin bahasan</h4><p>Pengecekan batas fisik $\hat{\theta}$; pembekuan estimator saat sinyal datar (indikator PE rendah) atau aktuator jenuh; mode cadangan (<em>fallback</em>) ke pengendali tetap konservatif [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Logika pengawas: Aktifkan update hanya jika (tidak jenuh) DAN (eksitasi cukup) DAN ($\hat{\theta}$ wajar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan rentang nilai fisik yang masuk akal untuk setiap parameter estimasi. 2. Pantau apakah aktuator sedang jenuh atau sinyal sedang diam. 3. Bekukan pembaruan dan kembalikan ke pengendali aman bila kondisi melanggar ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor suhu terputus sejenak sehingga estimasi konstanta waktu $\hat{\tau}$ melonjak negatif, logika pengawas langsung mengabaikan update dan menahan penguatan aman terakhir. Latihan: mengapa pembaruan parameter harus dibekukan ketika aktuator mengalami saturasi? (Kunci: karena estimator akan salah mengira plant melambat sendiri dan menaikkan penguatan secara tak terbatas.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan sistem toleransi kesalahan (<em>fault-tolerant control</em>) penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung panduan keselamatan implementasi pada Bab 20C.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran estimator langsung ke hukum kendali tanpa pemeriksaan tanda dan batas fisik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan MRAC versus STR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan perbedaan utama dua keluarga besar kendali adaptif pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara MRAC dan STR berdasarkan kemudahan analisis, fleksibilitas hukum kendali, dan transparansi fisis.</p>
  <h4>Poin bahasan</h4><p>MRAC: fokus pelacakan model acuan dengan parameter pengendali langsung; STR: fleksibel memakai LQR/<em>pole placement</em> di atas estimasi fisik; kebutuhan proteksi bersama (PE, saturasi, tunda) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>MRAC = adaptif langsung (<em>direct</em>); STR = adaptif tak langsung (<em>indirect</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah parameter fisik plant memiliki arti penting yang ingin dipantau insinyur (arahkan ke STR). 2. Periksa apakah spesifikasi utama berupa kesamaan respons terhadap satu model acuan (arahkan ke MRAC). 3. Pastikan lapisan pengawas dipasang pada keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lengan robot dengan beban berubah yang beratnya juga ingin ditampilkan ke operator, STR lebih alami karena $\hat{m}$ langsung diestimasi. Latihan: sebutkan satu keunggulan MRAC dibanding STR. (Kunci: tidak memerlukan perhitungan ulang matriks/pole pengendali di setiap langkah waktu.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem adaptif hibrida langsung-tak langsung.</p>
  <h4>Keterkaitan</h4><p>Menutup segmen kendali adaptif sebelum masuk ke komparasi menyeluruh Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira MRAC dan STR terbebas dari kebutuhan eksitasi sinyal dan verifikasi simulasi nonlinier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Komparasi Kinerja, Kompleksitas, dan Keandalan Paradigma Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh paradigma yang dibahas—PID/klasik, <em>pole placement</em>, LQR, robust ($H_\infty$), <em>gain scheduling</em>, dan adaptif (MRAC/STR)—dalam satu kerangka evaluasi objektif [S1][S2][S3][S4].</p>
  <details>
  <summary><h3>A. Matriks perbandingan kinerja regulasi dan efisiensi energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai kemampuan tiap metode dalam menyeimbangkan kecepatan respons dan konsumsi daya aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tingkat optimasi energi di antara paradigma klasik, optimal, robust, dan adaptif.</p>
  <h4>Poin bahasan</h4><p>Evaluasi berdasarkan kecepatan transien, minimisasi usaha $u(t)$, kemampuan menangani MIMO, dan dukungan aksi integral; posisi unggul LQR untuk energi vs <em>robust</em> untuk jaminan batas terburuk [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: Optimasi Energi, Kemampuan MIMO, Jaminan Margin, Penolakan Gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri bobot prioritas pada setiap kriteria proyek. 2. Bandingkan tiap paradigma pada plant acuan yang sama. 3. Eliminasi metode yang gagal memenuhi kendala keras (misalnya MIMO kuat tanpa dukungan multivariabel).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tugas optimasi energi murni pada model linier akurat, LQR mengungguli <em>pole placement</em> dan PID karena langsung meminimalkan $J$; sedangkan pada perubahan titik kerja besar terukur, <em>gain scheduling</em> menjaga kinerja seragam di seluruh rentang. Latihan: metode mana yang secara bawaan langsung menjamin $\text{PM} \ge 60^\circ$ pada umpan balik keadaan penuh? (Kunci: LQR.)</p>
  <h4>Batas Cakupan</h4><p>Penilaian bersifat perbandingan rekayasa kualitatif-struktural, bukan pemeringkatan mutlak untuk semua plant.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 10, Bab 15E, dan Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Memilih pengendali terbaik secara abstrak tanpa mencocokkannya dengan kriteria dominan plant.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan beban komputasi luring dan waktu-nyata daring</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan usaha rekayasa saat desain dari beban prosesor saat produk dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kelayakan tiap paradigma pada mikrokontroler kelas rendah hingga komputer industri.</p>
  <h4>Poin bahasan</h4><p>PID dan LQR daring ($O(mn)$) sangat ringan; $H_\infty$ sedang (tergantung orde pengendali $n_K$); <em>gain scheduling</em> ringan (pencarian tabel); STR/MRAC lebih berat karena pembaruan daring dan pengawas [S1][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Beban daring per cuplik: PID $O(1)$, LQR $O(mn)$, $H_\infty$ $O(n_K^2)$ atau state-space.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur kapasitas CPU dan frekuensi cuplik sistem tertanam. 2. Hitung perkiraan operasi perkalian-penjumlahan per langkah. 3. Gunakan reduksi orde atau pilih paradigma lebih ringan bila anggaran waktu komputasi ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengendali LQR $n=4, m=2$ hanya butuh 8 perkalian per siklus sehingga mudah berjalan di atas $10\text{ kHz}$ pada mikrokontroler sederhana, sedangkan STR dengan estimasi matriks kovarians berdimensi lebih besar membutuhkan sumber daya lebih tinggi. Latihan: apakah proses penyelesaian ARE LQR perlu dijalankan di dalam mikrokontroler? (Kunci: tidak, untuk sistem LTI stasioner ARE cukup diselesaikan sekali secara luring.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi FPGA atau optimasi fixed-point.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi komputasi Bab 10D ke seluruh paradigma.</p>
  <h4>Kesalahan umum</h4><p>Menolak LQR untuk perangkat murah karena mengira persamaan Riccati harus dihitung ulang setiap milidetik.</p>
  </details>
  <details>
  <summary><h3>C. Keandalan, risiko kegagalan, dan kebutuhan verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyoroti perbedaan beban pengujian keselamatan antara pengendali tetap dan pengendali adaptif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai risiko tersembunyi tiap metode ketika menghadapi derau, saturasi, atau kerusakan sensor.</p>
  <h4>Poin bahasan</h4><p>Kemudahan verifikasi PID/LQR/<em>robust</em> (linier invarian waktu); risiko unik adaptif (<em>drift</em>, ketidakstabilan saat PE rendah); perlunya lapisan pengawas [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kemudahan audit: Tinggi (PID, LQR tetap), Sedang (<em>Gain Scheduling</em>, $H_\infty$), Kompleks (MRAC/STR).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kelas risiko keselamatan perangkat mekanik. 2. Perhitungkan waktu pengujian verifikasi sudut ekstrem dan skenario gangguan. 3. Utamakan pengendali parameter-tetap bila waktu sertifikasi atau toleransi kegagalan sangat ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pengendali parameter-tetap yang memenuhi syarat $\|W_m T\|_\infty \lt 1$ memiliki jaminan matematis yang relatif mudah didokumentasikan, sedangkan sistem adaptif penuh membutuhkan pengujian menyeluruh untuk setiap kondisi saturasi dan eksitasi. Latihan: sebutkan dua komponen wajib untuk menjaga keandalan MRAC/STR di lapangan. (Kunci: pembatas/<em>projection</em> parameter dan deteksi saturasi/<em>dead-zone</em>.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar sertifikasi keselamatan fungsional formal (misalnya IEC 61508 atau DO-178C).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14D dan Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya pengujian dan pemeliharaan jangka panjang saat memilih paradigma yang tampak canggih.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan informasi model dan jumlah sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan ketergantungan tiap metode terhadap keakuratan model fisik dan ketersediaan sensor keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan pilihan paradigma dengan ketersediaan anggaran sensor dan waktu pemodelan.</p>
  <h4>Poin bahasan</h4><p>PID butuh sedikit model (hanya keluaran); LQR butuh model $(A, B)$ dan seluruh keadaan (atau pengamat); $H_\infty$ butuh model dan selubung $W_m$; adaptif bisa menaksir parameter tetapi tetap butuh struktur model [S1][S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan sensor: PID/<em>classical</em> (keluaran $y$), LQR (keadaan $x$ atau pengamat dari $y$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan sensor yang sudah tersedia atau terjangkau untuk proyek. 2. Evaluasi apakah waktu tim cukup untuk memodelkan $(A, B)$ dan ketidakpastian $W_m$. 3. Jika sensor terbatas, perhitungkan tambahan biaya desain pengamat sebelum memilih LQR.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem aktuator posisi yang hanya memiliki encoder, pemakaian LQR mengharuskan estimasi kecepatan melalui pengamat keadaan atau diferensiasi tersaring. Latihan: paradigma mana yang menuntut informasi batas ketidakpastian model sebagai masukan desain eksplisit? (Kunci: kendali robust $H_\infty$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi biaya pengadaan perangkat keras sensor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3E dan Bab 5A ke keputusan desain sistemik.</p>
  <h4>Kesalahan umum</h4><p>Merancang LQR penuh tanpa memikirkan bagaimana setiap variabel keadaan akan diukur secara akurat di produk akhir.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus sintetik: memilih paradigma untuk tiga masalah mekanik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih pengambilan keputusan lintas paradigma menggunakan tiga skenario teknik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan rekomendasi paradigma yang berdasar bagi suspensi, lengan robot presisi, dan kendaraan kecepatan variabel.</p>
  <h4>Poin bahasan</h4><p>Skenario 1: motor servo SISO beban tetap; Skenario 2: robot multi-sendi baterai terbatas dengan model baik; Skenario 3: kemudi kendaraan $10$–$30\text{ m/s}$ dengan kecepatan terukur [S1][S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi berbasis: dinamika plant, variasi operasi, dan batasan daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sifat SISO/MIMO dan besar variasi parameter. 2. Cek apakah variabel penyebab perubahan terukur. 3. Pilih paradigma paling sederhana yang tetap memenuhi spesifikasi dengan margin aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kemudi kendaraan $10$–$30\text{ m/s}$, <em>gain scheduling</em> (misalnya interpolasi $K_p$ dari $2{,}00$ ke $0{,}80$) adalah solusi paling praktis dan terverifikasi. Latihan: pilih paradigma utama untuk lengan robot 2-DOF dengan kopling kuat dan keterbatasan torsi motor yang model nominalnya diketahui baik. (Kunci: LQR, atau LQI bila diperlukan pelacakan tanpa galat tunak.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan kode implementasi lengkap ketiga studi kasus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keputusan strategis sebelum penutup di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode paling rumit untuk ketiga skenario sekaligus padahal kebutuhan fisiknya berbeda tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Kriteria Pemilihan Paradigma, Implementasi Aman, dan Arah Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja pemilihan paradigma kendali modern, praktik pengamanan perangkat keras, batas buku, dan peta belajar lanjutan menuju Buku 79 dan Buku 80 [S1][S2][S3][S4].</p>
  <details>
  <summary><h3>A. Diagram alir keputusan: klasik vs LQR vs robust vs adaptif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun prosedur langkah demi langkah untuk memilih metode kendali yang tepat sejak awal proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti alur keputusan sistematis tanpa melompati opsi sederhana.</p>
  <h4>Poin bahasan</h4><p>Langkah uji berjenjang: mulai dari klasik (PID/Lead-Lag) $\to$ LQR/LQI untuk MIMO/energi $\to$ Robust ($H_\infty$) untuk ketidakpastian besar $\to$ <em>Gain scheduling</em> / Adaptif untuk perubahan titik kerja [S1][S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip rekayasa: pakai kompleksitas minimum yang memenuhi spesifikasi di seluruh kondisi operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji apakah PID atau kompensator klasik mencukupi. 2. Jika kopling MIMO atau efisiensi daya dominan, beralih ke LQR/LQI. 3. Jika ketidakpastian tak terukur tinggi, terapkan robust; jika variasi titik kerja terukur besar, gunakan <em>gain scheduling</em> atau adaptif.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem pengatur posisi presisi yang hanya gagal karena keterbatasan energi baterai sebaiknya ditingkatkan ke LQR, bukan langsung ke MRAC. Latihan: sebutkan syarat utama sebelum meninggalkan pengendali parameter-tetap menuju adaptif. (Kunci: satu pengendali tetap tidak lagi mampu mempertahankan kestabilan/kinerja yang dapat diterima di seluruh rentang variasi parameter.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan perangkat lunak simulasi komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh peta jalan yang dimulai di Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke kendali adaptif atau $H_\infty$ tanpa pernah mengevaluasi kinerja baseline PID/LQR.</p>
  </details>
  <details>
  <summary><h3>B. Langkah transisi aman dari simulasi ke perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merinci tahapan pengujian bertahap agar perancangan modern tidak merusak aktuator fisik saat uji perdana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan empat tahap pengujian komisioning kendali modern secara aman.</p>
  <h4>Poin bahasan</h4><p>Simulasi nominal $\to$ simulasi dengan derau, saturasi, dan variasi parameter $\to$ uji <em>low-gain</em> atau <em>loop terbuka</em> untuk verifikasi tanda $\to$ peningkatan bertahap menuju setelan penuh [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar cek: polaritas sensor, tanda $u=-Kx$, batas $u_{\max}$, laju cuplik $T_s$, tombol henti darurat (<em>E-stop</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi tanda sensor dan aktuator secara manual sebelum menutup loop. 2. Uji perangkat lunak dalam simulasi <em>hardware-in-the-loop</em> atau sinyal rendah. 3. Aktifkan penguatan konservatif lebih dulu lalu naikkan menuju nilai desain sambil memantau arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan paling fatal pada uji perdana LQR bukan salah menghitung ARE, melainkan polaritas encoder terbalik sehingga $u = -Kx$ berubah menjadi umpan balik positif. Latihan: sebutkan satu hal wajib yang harus tersedia di dekat perangkat uji saat komisioning perdana. (Kunci: tombol henti darurat / pemutus daya aktuator dan batas arus perangkat keras.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur keselamatan K3 spesifik fasilitas laboratorium/pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kewaspadaan keselamatan implementasi dari Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pengujian perdana langsung pada kecepatan dan amplitudo langkah penuh tanpa batas arus.</p>
  </details>
  <details>
  <summary><h3>C. Diskretisasi praktis untuk implementasi mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberi aturan praktis pemilihan periode cuplik $T_s$ agar hukum kendali waktu-kontinu tetap bekerja akurat di komputer digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang periode cuplik $T_s$ minimum berdasarkan bandwidth loop tertutup.</p>
  <h4>Poin bahasan</h4><p>Penurunan margin fasa akibat penahan orde nol (ZOH $\approx T_s/2$); aturan praktis $\omega_s \ge 20\omega_{bw}$ (atau $10$–$30$ kali bandwidth); kebutuhan uji diskretisasi sebelum implementasi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi cuplik $f_s = 1/T_s$; keterlambatan fasa kira-kira $\Delta\phi \approx -\omega_{bw} T_s / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan bandwidth loop tertutup $\omega_{bw}$ (rad/s). 2. Pilih frekuensi cuplik $\omega_s \ge 20\omega_{bw}$ agar penurunan fasa tetap kecil. 3. Hitung ulang $T_s = 2\pi/\omega_s$ dan simulasikan dengan blok ZOH.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bandwidth $\omega_{bw} = 2\text{ rad/s}$, target $\omega_s = 40\text{ rad/s}$ memberikan $T_s \le 0{,}157\text{ s}$ (praktisnya dipilih $T_s = 0{,}05$–$0{,}10\text{ s}$). Latihan: hitung kehilangan fasa akibat ZOH (dalam derajat) jika $\omega_{bw} = 10\text{ rad/s}$ dan $T_s = 0{,}02\text{ s}$. (Kunci: $\Delta\phi \approx -0{,}1\text{ rad} = -5{,}73^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan LQR waktu-diskrit (DLQR) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain kontinu Bab 6–15 ke perangkat keras nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengambil $T_s$ terlalu lambat sehingga delay digital merusak margin fasa $60^\circ$ yang telah dijamin LQR kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa dokumentasi desain kendali modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjaga keterlacakan keputusan rekayasa agar pengendali mudah diaudit atau dirawat oleh tim lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun berkas spesifikasi desain ringkas berisi model, asumsi, bobot, dan hasil uji.</p>
  <h4>Poin bahasan</h4><p>Isi minimum berkas desain: matriks $(A,B,C,D)$ dan satuan; batas $(x_{\max}, u_{\max})$; nilai bobot $Q, R$ atau $W_1, W_2, W_3$; tabel titik <em>gain scheduling</em>; bukti margin GM/PM/$M_s$ [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Artefak audit: berkas skrip reproduksi (Python/MATLAB) + tabel batas operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan model nominal, satuan, dan sumber parameter fisik dalam satu tempat. 2. Catat rasionalitas pemilihan bobot $Q, R$ atau titik penjadwalan. 3. Lampirkan hasil plot respons langkah, usaha kendali, dan uji sudut ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyertakan catatan bahwa $q_1 = 400$ berasal dari batas $x_{1,\max} = 0{,}05\text{ m}$ memudahkan insinyur berikutnya menyetel ulang sistem jika batas produk berubah. Latihan: mengapa satuan fisik tiap variabel keadaan wajib ditulis bersama matriks $A$ dan $B$? (Kunci: karena perubahan satuan mengubah nilai bobot $Q, R$ secara kuadratik dan dapat menyebabkan salah interpretasi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format manajemen konfigurasi Git atau CI/CD.</p>
  <h4>Keterkaitan</h4><p>Menyatukan disiplin penskalaan Bab 2E dan aturan Bryson Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hanya angka matriks $K$ akhir tanpa menuliskan model, satuan, dan batas saturasi yang melandasinya.</p>
  </details>
  <details>
  <summary><h3>E. Arah lanjutan 1: struktur loop proses industri (menuju Buku 79)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan batas buku ini terhadap topik kendali proses industri multi-loop klasik yang dibahas di Buku 79.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali masalah industri yang lebih cocok diselesaikan dengan struktur kaskade, rasio, dan <em>feedforward</em> proses.</p>
  <h4>Poin bahasan</h4><p>Karakteristik proses termal/kimia/aliran (tunda besar, lambat, multi-loop terdekopel); peran kendali kaskade, rasio, <em>feedforward</em>, dan <em>split-range</em> pada Buku 79 [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan lintas buku: <code>Buku 79</code> untuk struktur loop proses industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah plant berupa pabrik proses kontinu dengan tunda besar dan banyak loop PID standar. 2. Evaluasi apakah masalah cukup diselesaikan dengan kombinasi kaskade atau <em>feedforward</em> sebelum beralih ke MIMO modern. 3. Lanjutkan pendalaman pada Buku 79 bila fokusnya arsitektur loop proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjaga suhu reaktor dengan gangguan laju aliran masuk lebih umum diselesaikan lewat kombinasi kaskade dan <em>feedforward</em> (Buku 79) ketimbang LQR ruang keadaan. Latihan: sebutkan satu perbedaan khas plant proses dibanding sistem mekatronika cepat. (Kunci: plant proses biasanya memiliki konstanta waktu dan tunda transportasi jauh lebih besar.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan perancangan kaskade atau dekopel proses secara teknis (milik Buku 79).</p>
  <h4>Keterkaitan</h4><p>Menetapkan batas tegas terhadap buku tetangga <code>Blueprint Buku 79.md</code>.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan terminologi ruang keadaan LQR pada seluruh permasalahan kontrol proses pabrik yang sudah matang memakai struktur kaskade.</p>
  </details>
  <details>
  <summary><h3>F. Arah lanjutan 2: MPC, kendali nonlinier, dan cerdas (menuju Buku 80)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberi gambaran peta masa depan bagi pembaca yang ingin menangani kendala keras (<em>constraints</em>) dan nonlinieritas kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan harus melangkah dari LQR/robust/adaptif pengantar ke MPC dan kendali cerdas.</p>
  <h4>Poin bahasan</h4><p>Peran <em>Model Predictive Control</em> (MPC) untuk optimasi dengan kendala keras $u_{\min} \le u \le u_{\max}$ dan $x_{\min} \le x \le x_{\max}$; kendali nonlinier (<em>sliding mode</em>, <em>backstepping</em>); kendali berbasis pembelajaran (<em>reinforcement learning</em>) pada Buku 80 [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan lintas buku: <code>Buku 80</code> untuk MPC, nonlinier penuh, dan kendali cerdas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah batas fisik keadaan dan aktuator harus ditegakkan secara eksplisit di dalam algoritme optimasi. 2. Periksa apakah dinamika sangat nonlinier sehingga linierisasi lokal dan <em>gain scheduling</em> tidak lagi memadai. 3. Lanjutkan ke Buku 80 untuk mempelajari optimasi berhorizon geser (MPC) dan teknik nonlinier/cerdas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika aktuator dan batas ruang gerak keduanya merupakan kendala keras yang sering tersentuh selama operasi normal, MPC (Buku 80) menjadi penerus alami dari LQR (Buku 78). Latihan: sebutkan keterbatasan utama LQR yang dijawab langsung oleh MPC. (Kunci: LQR tidak dapat memasukkan kendala ketaksamaan keras pada $x$ dan $u$ secara eksplisit di dalam masalah optimasi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan formulasi QP (<em>Quadratic Programming</em>) MPC maupun arsitektur jaringan saraf tiruan.</p>
  <h4>Keterkaitan</h4><p>Menutup buku secara utuh dengan transisi jelas ke <code>Blueprint Buku 80.md</code>.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan kendala keras posisi mekanik hanya dengan menaikkan bobot $Q$ terus-menerus pada LQR alih-alih beralih ke MPC.</p>
  </details>
</details>

