<h1>Blueprint Buku 06: Dimensi dan Kesamaan: Analisis Dimensi dan Bilangan Tak Berdimensi</h1>

<p><strong>Batas Cakupan:</strong> Buku 06 membahas prinsip homogenitas dimensi, sistem satuan dasar (MLT dan FLT), teorema Buckingham Pi, pemilihan variabel berulang, bilangan tak berdimensi utama (Reynolds, Froude, Mach, Weber, Euler, Strouhal, Prandtl pengantar), hukum kesamaan geometrik, kinematik, dan dinamik untuk model dan prototipe, analisis skala pengujian terowongan angin dan saluran terbuka, serta penggunaan analisis dimensi untuk mereduksi jumlah variabel eksperimen dan mengolah data uji. Tidak membahas desain eksperimen statistik penuh (Bidang 01 Matematika), validasi CFD mendalam (Buku 12), atau pengujian hidrodinamika kapal dan pesawat skala penuh secara komprehensif.</p>

<h2>Daftar Rujukan Utama</h2>
<ol>
  <li>White, F. M., & Xue, H. (2021). <em>Fluid Mechanics</em> (ed. ke-9). McGraw-Hill Education. ISBN <code>978-1-260-25831-8</code>. https://www.mheducation.com/highered/product/fluid-mechanics-white.html</li>
  <li>Çengel, Y. A., & Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (ed. ke-4). McGraw-Hill Education. ISBN <code>978-1-259-69653-4</code>. https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html</li>
  <li>Gerhart, A. L., Hochstein, J. I., & Gerhart, P. M. (2021). <em>Munson, Young and Okiishi's Fundamentals of Fluid Mechanics</em> (ed. ke-9). John Wiley & Sons. ISBN <code>978-1-119-59811-4</code>. https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/munson-young-and-okiishi%27s-fundamentals-of-fluid-mechanics-9th-edition-p-9781119598114</li>
</ol>

<h2>Daftar Bab Buku 06</h2>

<details>
<summary><h2>Bab 1: Mengapa Analisis Dimensi Diperlukan dalam Mekanika Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab 1 mencakup 6 subbab (A s.d. F) dengan fokus pada Mengapa Analisis Dimensi Diperlukan dalam Mekanika Fluida: Membedakan sifat fisik dasar (dimensi) dari sistem angka pengukurannya (satuan SI dan imperial) hingga Menyelaraskan seluruh simbol, indeks, dan alur belajar dari teori dasar menuju studi kasus.</p>
<details>
<summary><h3>A. Pengertian dimensi fisik vs satuan pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.A: Membedakan sifat fisik dasar (dimensi) dari sistem angka pengukurannya (satuan SI dan imperial). Batas: Tidak membahas konversi satuan termodinamika entropi atau listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat fisik dasar (dimensi) dari sistem angka pengukurannya (satuan SI dan imperial).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi primer: massa $[M]$, panjang $[L]$, waktu $[T]$, dan suhu $[\Theta]$</li>
    <li>Dimensi turunan: kecepatan $[L T^{-1}]$, percepatan $[L T^{-2}]$, gaya $[M L T^{-2}]$</li>
    <li>Perbedaan dimensi dengan satuan (meter, kaki, detik, newton, lbf)</li>
    <li>Mengapa persamaan fisika yang sah tidak bergantung pada pilihan sistem satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi adalah ukuran kualitatif suatu besaran fisis yang menyatakan hakikat fisiknya, sedangkan satuan adalah tolok ukur kuantitatif untuk memberi nilai numerik pada dimensi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$[V] = L T^{-1}$, $[\rho] = M L^{-3}$, $[p] = M L^{-1} T^{-2}$, $[\mu] = M L^{-1} T^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju aliran $10\,\text{m/s}$ dan $32,8\,\text{ft/s}$ memiliki satuan berbeda tetapi dimensi identik $[L T^{-1}]$. Latihan: tentukan dimensi viskositas kinematik $\nu = \mu / \rho$! Jawaban: $(M L^{-1} T^{-1})/(M L^{-3}) = [L^2 T^{-1}]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi satuan termodinamika entropi atau listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pondasi utama seluruh Bab 2 sampai Bab 18. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besaran seperti $\text{rad/s}$ memiliki dimensi panjang karena mengandung istilah sudut.</p>
</details>
<details>
<summary><h3>B. Prinsip homogenitas dimensi pada setiap persamaan fluida</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.B: Memverifikasi keabsahan aljabar suatu persamaan dengan memeriksa kesamaan dimensi pada seluruh sukunya. Batas: Tidak membahas penurunan persamaan Navier-Stokes penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan aljabar suatu persamaan dengan memeriksa kesamaan dimensi pada seluruh sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penjumlahan dan pengurangan: hanya suku berdimensi sama yang boleh dijumlahkan</li>
    <li>Persamaan Bernoulli sebagai contoh klasik homogenitas dimensi</li>
    <li>Argumen fungsi transenden ($\sin, \exp, \ln$) wajib tak berdimensi</li>
    <li>Konstanta empiris berdimensi vs konstanta murni tak berdimensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap persamaan yang menggambarkan hubungan fisis nyata harus homogen secara dimensi, artinya dimensi ruas kiri dan setiap suku pada ruas kanan wajib sama persis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $p + \frac{1}{2}\rho V^2 + \rho g z = C$: $[p] = [\rho V^2] = [\rho g z] = M L^{-1} T^{-2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memeriksa suku tekanan dinamik $\frac{1}{2}\rho V^2$: $(M L^{-3})(L T^{-1})^2 = M L^{-1} T^{-2}$, tepat sama dengan dimensi tekanan $[p] = F/A = M L^{-1} T^{-2}$. Latihan: jika rumus empiris ditulis $Q = 1,84 L H^{3/2}$, apakah konstanta $1,84$ tak berdimensi? Jawaban: tidak; $[1,84] = [Q]/([L][H]^{3/2}) = L^3 T^{-1} / L^{5/2} = L^{1/2} T^{-1}$ (tergantung $\sqrt{g}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan persamaan Navier-Stokes penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai alat uji cepat sebelum menyusun gugus Pi di Bab 3. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua koefisien angka di depan rumus empiris otomatis tak berdimensi.</p>
</details>
<details>
<summary><h3>C. Mengurangi jumlah variabel dan biaya eksperimen laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.C: Menjelaskan penghematan eksponensial ketika $k$ variabel berdimensi diringkas menjadi $k - r$ gugus tak berdimensi. Batas: Tidak membahas algoritma Design of Experiments (DOE) Taguchi atau Box-Behnken.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penghematan eksponensial ketika $k$ variabel berdimensi diringkas menjadi $k - r$ gugus tak berdimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah kutukan dimensi (curse of dimensionality) bila menguji satu variabel satu kali</li>
    <li>Perbandingan 10 titik uji untuk 4 variabel ($10^4$) vs 1 hubungan Pi ($10^1$)</li>
    <li>Bagaimana grafik tak berdimensi berlaku universal untuk banyak fluida dan ukuran</li>
    <li>Studi kasus klasik: kurva hambatan bola ($C_D$ vs $Re$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi menyatukan variabel-variabel fisis yang saling memengaruhi ke dalam kelompok tak berdimensi sehingga satu kurva eksperimen dapat menggantikan ribuan percobaan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $n$ variabel memerlukan $m$ tingkat pengujian per variabel: tanpa analisis dimensi butuh $m^n$ uji; setelah reduksi ke $1$ pasangan $(\Pi_1, \Pi_2)$ cukup $m$ uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya hambat bola bergantung pada $(V, D, \rho, \mu)$ yaitu empat variabel. Dengan 5 variasi tiap variabel, uji mentah butuh $5^4 = 625$ eksperimen. Dengan mereduksi menjadi $C_D = f(Re)$, cukup $5\text{--}10$ titik uji! Latihan: bila $k = 6$ dan $r = 3$, berapa gugus Pi independen yang terbentuk? Jawaban: $k - r = 3$ gugus Pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Design of Experiments (DOE) Taguchi atau Box-Behnken.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan penyusunan kurva universal Bab 14. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira analisis dimensi dapat menentukan bentuk eksplisit fungsi $f(Re)$ tanpa eksperimen atau simulasi.</p>
</details>
<details>
<summary><h3>D. Keterbatasan intrinsik analisis dimensi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.D: Mengetahui apa yang dapat dan tidak dapat dijawab oleh teorema Buckingham Pi. Batas: Tidak membahas pembuktian matematis teorema ruang nol aljabar linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui apa yang dapat dan tidak dapat dijawab oleh teorema Buckingham Pi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak menghasilkan konstanta pengali tak berdimensi (misal $\frac{1}{2}$ atau $64$)</li>
    <li>Sangat bergantung pada daftar variabel awal yang dipilih insinyur</li>
    <li>Risiko kehilangan gugus Pi bila ada gaya penting yang terlewat (misal tegangan permukaan)</li>
    <li>Risiko memunculkan gugus Pi tidak relevan bila memasukkan variabel berlebih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi adalah alat penyusun struktur variabel yang sangat kuat, tetapi ia tidak menggantikan pemahaman fisika fluida dalam memilih variabel yang relevan maupun eksperimen untuk mencari bentuk kurvanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: analisis dimensi menghasilkan $\Delta p / (\rho V^2) = \phi(L/D, Re, \varepsilon/D)$, namun nilai numerik koefisien $f = 64/Re$ harus berasal dari teori atau pengujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aliran air dangkal di saluran terbuka, melupakan percepatan gravitasi $g$ menyebabkan hilangnya bilangan Froude ($Fr$). Latihan: jika seseorang memasukkan warna pipa ke dalam daftar variabel jatuh tekanan, apa akibatnya? Jawaban: daftar menjadi tidak fisik dan menambah gugus palsu yang tidak berpengaruh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian matematis teorema ruang nol aljabar linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin pemodelan sebelum masuk ke Bab 3. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan variabel gravitasi $g$ pada masalah gelombang permukaan bebas.</p>
</details>
<details>
<summary><h3>E. Contoh transisi awal: menebak bentuk gaya hambat dan daya pompa</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.E: Melatih intuisi penyusunan hubungan dimensi sederhana melalui metode inspeksi dan eksponen. Batas: Tidak membahas penurunan analitis Stokes $F_D = 3\pi\mu V D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih intuisi penyusunan hubungan dimensi sederhana melalui metode inspeksi dan eksponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis bentuk pangkat $F_D = C \rho^a V^b D^c$</li>
    <li>Menyamakan eksponen $[M]$, $[L]$, dan $[T]$ di kedua ruas</li>
    <li>Memeriksa masuk akalnya tanda pangkat secara fisika</li>
    <li>Mengidentifikasi kapan viskositas harus ikut dimasukkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum masuk ke prosedur sistematis Buckingham Pi, metode penyamaan eksponen langsung memperjelas bagaimana dimensi massa, panjang, dan waktu mengunci pangkat tiap variabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M^1 L^1 T^{-2} = (M L^{-3})^a (L T^{-1})^b L^c \Rightarrow a = 1, b = 2, c = 2 \Rightarrow F_D \propto \rho V^2 D^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika gaya hambat bola pada aliran sangat cepat hanya bergantung pada $\rho, V, D$, maka $a = 1$, $b = 2$, dan $c = 2$. Latihan: ulangi untuk aliran Stokes sangat lambat yang hanya bergantung pada $\mu, V, D$! Jawaban: $M L T^{-2} = (M L^{-1} T^{-1})^a (L T^{-1})^b L^c \Rightarrow a = 1, b = 1, c = 1 \Rightarrow F_D \propto \mu V D$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan analitis Stokes $F_D = 3\pi\mu V D$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani menuju sistem MLT/FLT Bab 2 dan Buckingham Pi Bab 3. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode eksponen langsung untuk lebih dari 4 variabel tanpa memeriksa independensi linier.</p>
</details>
<details>
<summary><h3>F. Peta struktur Buku 06 dan notasi baku yang digunakan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.F: Menyelaraskan seluruh simbol, indeks, dan alur belajar dari teori dasar menuju studi kasus. Batas: Tidak membahas konvensi skala arsitektur non-fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan seluruh simbol, indeks, dan alur belajar dari teori dasar menuju studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi sistem $[M, L, T]$ dan $[F, L, T]$ yang dipakai konsisten</li>
    <li>Daftar 5 bilangan tak berdimensi inti: $Re, Fr, Ma, We, Eu$</li>
    <li>Peta hubungan antara Bab 1-4 (metode), Bab 5-9 (bilangan), Bab 10-13 (kesamaan), Bab 14-18 (terapan)</li>
    <li>Peran Buku 06 sebagai jembatan menuju Buku 07 (aliran pipa)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyeragaman notasi mencegah kerancuan antara simbol gaya ($F$), bilangan Froude ($Fr$), faktor gesekan ($f$), dan panjang karakteristik ($L_c$ atau $D$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Notasi baku: $Re = \rho V L / \mu$, $Fr = V / \sqrt{g L}$, $Ma = V / c$, $We = \rho V^2 L / \sigma$, $Eu = \Delta p / (\rho V^2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam Buku 06, skala geometri selalu ditulis $\lambda_L = L_m / L_p$ (model terhadap prototipe), sehingga model diperkecil memiliki $\lambda_L < 1$. Latihan: jika model kapal berskala $1:25$, berapa nilai $\lambda_L$? Jawaban: $\lambda_L = 1/25 = 0,04$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi skala arsitektur non-fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Acuan notasi tunggal untuk Bab 2-18. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik definisi rasio skala antara $L_m/L_p$ dan $L_p/L_m$ di tengah satu soal.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Sistem Dimensi Primer: MLT dan FLT</h2></summary>
<p><strong>Catatan:</strong> Bab 2 mencakup 5 subbab (A s.d. E) dengan fokus pada Sistem Dimensi Primer: MLT dan FLT: Menyusun dimensi seluruh besaran mekanika fluida dalam basis $[M, L, T]$ hingga Mengenali besaran yang sejak awal sudah tak berdimensi agar tidak mengacaukan hitungan Pi.</p>
<details>
<summary><h3>A. Sistem MLT (Massa-Panjang-Waktu) dan tabel dimensi fluida lengkap</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.A: Menyusun dimensi seluruh besaran mekanika fluida dalam basis $[M, L, T]$. Batas: Tidak membahas dimensi termal tambahan $[\Theta]$ (lihat Bab 2.D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun dimensi seluruh besaran mekanika fluida dalam basis $[M, L, T]$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi basis $M, L, T$ sebagai dimensi mekanik independen</li>
    <li>Penurunan dimensi gaya $[F] = M L T^{-2}$, kerja/energi $[M L^2 T^{-2}]$, daya $[M L^2 T^{-3}]$</li>
    <li>Dimensi sifat fluida: $\rho, \mu, \nu, \sigma, E_v$ (modulus bulk)</li>
    <li>Dimensi laju aliran: kecepatan, debit $Q$, laju massa $\dot{m}$, laju sudut $\omega$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem MLT paling sesuai dipakai di lingkungan SI dan literatur ilmiah karena massa ($M$), panjang ($L$), dan waktu ($T$) berkorespondensi langsung dengan kilogram, meter, dan detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{m} = [M T^{-1}]$; $Q = [L^3 T^{-1}]$; $\sigma = [F/L] = [M T^{-2}]$; $E_v = [p] = [M L^{-1} T^{-2}]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dimensi daya pompa $P = \rho g Q H$ adalah $(M L^{-3})(L T^{-2})(L^3 T^{-1})(L) = M L^2 T^{-3}$ (setara watt = J/s). Latihan: tentukan dimensi modulus bulk fluida $E_v$ dalam MLT! Jawaban: $E_v = -\Delta p / (\Delta \forall / \forall) \Rightarrow [M L^{-1} T^{-2}]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dimensi termal tambahan $[\Theta]$ (lihat Bab 2.D).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada sebagian besar penurunan Bab 3-4. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis dimensi tegangan permukaan $\sigma$ sebagai $[M L^{-1} T^{-2}]$ (tekanan), padahal gaya per satuan panjang $[M T^{-2}]$.</p>
</details>
<details>
<summary><h3>B. Sistem FLT (Gaya-Panjang-Waktu) untuk masalah dominan gaya</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.B: Mengonversi dimensi fluida ke basis $[F, L, T]$ dan memahami kapan FLT lebih ringkas. Batas: Tidak membahas sistem gravitasi lama slug-ft-s secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi dimensi fluida ke basis $[F, L, T]$ dan memahami kapan FLT lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan konversi $M = F L^{-1} T^2$</li>
    <li>Dimensi rapat massa $[\rho] = F L^{-4} T^2$ dan viskositas $[\mu] = F L^{-2} T$</li>
    <li>Dimensi tekanan $[p] = F L^{-2}$ dan tegangan permukaan $[\sigma] = F L^{-1}$</li>
    <li>Keuntungan FLT untuk analisis gaya hambat, gaya angkat, dan sistem satuan USCS</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah yang sangat melibatkan gaya, tekanan, dan tegangan geser, sistem FLT sering menghasilkan aljabar eksponen yang lebih singkat daripada MLT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$[\rho] = F T^2 L^{-4}$; $[\mu] = F T L^{-2}$; $[\tau] = F L^{-2}$; $[F_D] = F$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memeriksa rasio viskositas dinamik terhadap tekanan kali waktu: $[\mu]/([p][t]) = (F T L^{-2})/((F L^{-2})(T)) = 1$ (tak berdimensi). Latihan: ubah dimensi daya $[M L^2 T^{-3}]$ ke sistem FLT! Jawaban: $(F L^{-1} T^2)(L^2 T^{-3}) = [F L T^{-1}]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem gravitasi lama slug-ft-s secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif langsung dari basis MLT Bab 2.A. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur dimensi $M$ dan $F$ secara bersamaan dalam satu matriks eksponen tanpa menambah konstanta $g_c$.</p>
</details>
<details>
<summary><h3>C. Uji ekuivalensi hasil antara sistem MLT dan FLT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.C: Membuktikan bahwa pemilihan basis MLT maupun FLT menghasilkan gugus Pi yang identik. Batas: Tidak membahas kasus khusus ketika jumlah dimensi referensi berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pemilihan basis MLT maupun FLT menghasilkan gugus Pi yang identik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan 1 masalah uji: jatuh tekanan pipa $\Delta p = f(D, L, V, \rho, \mu)$</li>
    <li>Penyelesaian matriks eksponen dalam MLT</li>
    <li>Penyelesaian ulang dalam FLT</li>
    <li>Perbandingan gugus Pi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena sistem FLT hanyalah transformasi linier tak singular dari MLT ($M = F L^{-1} T^2$), peringkat matriks dimensi ($r$) dan gugus tak berdimensi akhir selalu ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil sama: $\Pi_1 = \frac{\Delta p}{\rho V^2}$, $\Pi_2 = \frac{L}{D}$, $\Pi_3 = \frac{\rho V D}{\mu}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\Pi_1 = \Delta p / (\rho V^2)$, dalam FLT: $(F L^{-2})/((F T^2 L^{-4})(L^2 T^{-2})) = F^0 L^0 T^0 = 1$. Dalam MLT: $(M L^{-1} T^{-2})/((M L^{-3})(L^2 T^{-2})) = 1$. Latihan: mengapa seseorang tetap boleh memilih MLT walau soal menggunakan satuan imperial? Jawaban: karena dimensi bersifat independen dari sistem satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus khusus ketika jumlah dimensi referensi berubah.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan penguasaan basis sebelum Bab 3. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendapatkan jumlah gugus Pi berbeda karena salah menulis dimensi satu variabel.</p>
</details>
<details>
<summary><h3>D. Menambahkan dimensi suhu $[\Theta]$ untuk aliran dengan perpindahan panas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.D: Memperluas basis dimensi menjadi $[M, L, T, \Theta]$ pada masalah konveksi dan fluida termal. Batas: Tidak membahas desain penukar kalor penuh (lihat rumpun Perpindahan Kalor dan Massa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas basis dimensi menjadi $[M, L, T, \Theta]$ pada masalah konveksi dan fluida termal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi kapasitas kalor spesifik $c_p = [L^2 T^{-2} \Theta^{-1}]$</li>
    <li>Dimensi konduktivitas termal $k = [M L T^{-3} \Theta^{-1}]$</li>
    <li>Dimensi koefisien perpindahan panas konveksi $h = [M T^{-3} \Theta^{-1}]$</li>
    <li>Kapan $[\Theta]$ perlu ditambahkan dan kapan cukup diabaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika perpindahan panas, gradien suhu, atau ekspansi termal memengaruhi aliran, basis tiga dimensi $[M, L, T]$ tidak cukup dan harus diperluas dengan suhu $[\Theta]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bilangan Prandtl: $Pr = \frac{\mu c_p}{k} \Rightarrow \frac{(M L^{-1} T^{-1})(L^2 T^{-2} \Theta^{-1})}{M L T^{-3} \Theta^{-1}} = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memeriksa bilangan Nusselt $Nu = h L / k$: $(M T^{-3} \Theta^{-1})(L)/(M L T^{-3} \Theta^{-1}) = 1$. Latihan: bila suhu fluida konstan (isotermal), berapa nilai $r$ maksimum untuk variabel mekanik murni? Jawaban: $r = 3$ ($M, L, T$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain penukar kalor penuh (lihat rumpun Perpindahan Kalor dan Massa).</p>
  <h4>Keterkaitan</h4>
  <p>Diperkenalkan kembali pada pengantar $Pr$ dan $Nu$ di Bab 9. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan dimensi energi panas $[Q]$ terpisah dari energi mekanik $[M L^2 T^{-2}]$ tanpa alasan.</p>
</details>
<details>
<summary><h3>E. Besaran tak berdimensi alami dan variabel sudut</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.E: Mengenali besaran yang sejak awal sudah tak berdimensi agar tidak mengacaukan hitungan Pi. Batas: Tidak membahas analisis vektor sudut ruang (steradian).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali besaran yang sejak awal sudah tak berdimensi agar tidak mengacaukan hitungan Pi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Regangan $\varepsilon = \Delta L / L$, rasio kekasaran $\varepsilon/D$, rasio aspek $L/D$</li>
    <li>Sudut bidang (radian) dan efisiensi pompa $\eta$</li>
    <li>Bilangan murni seperti koefisien gesek $\mu_s$ atau konstanta $\pi$</li>
    <li>Aturan cepat: setiap besaran tak berdimensi awal langsung menjadi satu gugus Pi sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran yang sudah tak berdimensi dapat langsung dikeluarkan dari perhitungan matriks Buckingham Pi sebagai gugus $\Pi$ tersendiri tanpa membuang waktu aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: untuk $\Delta p = f(D, L, \varepsilon, V, \rho, \mu)$, pasangan rasio geometri langsung menghasilkan $\Pi_2 = L/D$ dan $\Pi_3 = \varepsilon/D$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam pengujian sayap pesawat, sudut serang $\alpha$ (radian) langsung menjadi satu parameter tak berdimensi tanpa perlu dikalikan variabel berulang. Latihan: jika ada $k = 7$ variabel dan 1 di antaranya sudah tak berdimensi ($\alpha$), berapa variabel berdimensi tersisa? Jawaban: $6$ variabel berdimensi (plus $\Pi = \alpha$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis vektor sudut ruang (steradian).</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat perhitungan matriks pada Bab 3 dan Bab 4. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\alpha$ sebagai variabel berdimensi sehingga salah menentukan nilai $k - r$.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Teorema Buckingham Pi</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mencakup 5 subbab (A s.d. E) dengan fokus pada Teorema Buckingham Pi: Merumuskan hubungan umum antara jumlah variabel fisik $k$, jumlah dimensi acuan $r$, dan jumlah gugus $\Pi$ hingga Menyusun ulang gugus Pi hasil hitungan mentah agar sesuai konvensi baku teknik fluida.</p>
<details>
<summary><h3>A. Pernyataan formal teorema Buckingham Pi ($k - r$ gugus)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.A: Merumuskan hubungan umum antara jumlah variabel fisik $k$, jumlah dimensi acuan $r$, dan jumlah gugus $\Pi$. Batas: Tidak membahas pembuktian teorema oleh Edgar Buckingham (1914).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan hubungan umum antara jumlah variabel fisik $k$, jumlah dimensi acuan $r$, dan jumlah gugus $\Pi$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $k$: total variabel yang memengaruhi fenomena fisik</li>
    <li>Definisi $r$: peringkat (rank) matriks dimensi (biasanya sama dengan jumlah dimensi dasar $j$)</li>
    <li>Pernyataan bahwa $f(q_1, \dots, q_k) = 0 \Leftrightarrow \Phi(\Pi_1, \dots, \Pi_{k-r}) = 0$</li>
    <li>Independensi gugus Pi: tidak ada gugus yang merupakan pangkat/hasil kali gugus lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Buckingham Pi menjamin bahwa setiap persamaan fisika homogen dengan $k$ variabel dapat ditulis ulang secara lebih ringkas dalam $p = k - r$ gugus tak berdimensi yang saling bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$p = k - r$, dengan $r = \text{rank}(A) \le j$ (jumlah dimensi primer yang muncul).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya hambat bola $F_D = f(D, V, \rho, \mu)$ memiliki $k = 5$ variabel dan memakai $3$ dimensi $(M, L, T)$ dengan $r = 3$. Maka terbentuk $p = 5 - 3 = 2$ gugus Pi: $\Pi_1 = F_D/(\rho V^2 D^2)$ dan $\Pi_2 = \rho V D / \mu$. Latihan: jika $k = 4$ dan $r = 3$, berapa bentuk hubungan fungsionalnya? Jawaban: hanya $1$ gugus $\Pi_1 = \text{konstan}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian teorema oleh Edgar Buckingham (1914).</p>
  <h4>Keterkaitan</h4>
  <p>Inti metodologi Bab 3 dan Bab 4. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu mengasumsikan $r = 3$ tanpa memeriksa apakah dimensi massa $[M]$ benar-benar muncul di variabel.</p>
</details>
<details>
<summary><h3>B. Langkah 1-6 metode variabel berulang (Method of Repeating Variables)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.B: Menjalankan prosedur baku 6 langkah untuk menurunkan gugus Pi tanpa kesalahan. Batas: Tidak membahas eliminasi variabel secara Rayleigh beruntun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan prosedur baku 6 langkah untuk menurunkan gugus Pi tanpa kesalahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Daftarkan $k$ variabel fisik yang relevan</li>
    <li>2. Nyatakan dimensi tiap variabel dalam MLT atau FLT</li>
    <li>3. Tentukan jumlah gugus $p = k - r$</li>
    <li>4. Pilih $r$ variabel berulang yang independen secara dimensi</li>
    <li>5. Bentuk tiap $\Pi_i$ dengan mengalikan 1 variabel sisa dan $r$ variabel berulang</li>
    <li>6. Verifikasi semua $\Pi_i$ tak berdimensi dan susun hubungan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode variabel berulang adalah prosedur paling praktis dan tahan salah bagi mahasiswa maupun insinyur untuk membangun sekumpulan gugus tak berdimensi yang lazim dikenal di literatur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Pi_i = q_i \cdot R_1^{a_i} R_2^{b_i} R_3^{c_i}$, lalu selesaikan $M^0 L^0 T^0$ untuk $(a_i, b_i, c_i)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\Delta p = f(D, V, \rho, \mu)$, pilih variabel berulang $(D, V, \rho)$. Untuk $\Pi_1$ berbasis $\Delta p$: $\Delta p D^a V^b \rho^c = 1$ memberi $a = 0, b = -2, c = -1 \Rightarrow \Pi_1 = \Delta p/(\rho V^2)$. Latihan: gugus mana yang diperoleh dari variabel sisa $\mu$? Jawaban: $\Pi_2 = \mu / (\rho V D) = 1/Re$ (boleh dibalik menjadi $Re$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eliminasi variabel secara Rayleigh beruntun.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipraktikkan pada Bab 4. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih variabel terikat (misal $F_D$ atau $\Delta p$) sebagai salah satu variabel berulang.</p>
</details>
<details>
<summary><h3>C. Kapan rank matriks $r$ lebih kecil dari jumlah dimensi dasar $j$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.C: Mengenali kasus khusus di mana jumlah dimensi independen $r$ kurang dari 3. Batas: Tidak membahas algoritma eliminasi Gauss-Jordan untuk matriks besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kasus khusus di mana jumlah dimensi independen $r$ kurang dari 3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi matriks dimensi berukuran $j \times k$</li>
    <li>Contoh sederhana: masalah kinematika murni tanpa gaya/massa ($M$ tidak muncul $\Rightarrow r = 2$)</li>
    <li>Contoh kasus tersembunyi: 3 dimensi muncul tetapi baris matriks saling bergantung linier</li>
    <li>Uji determinan submatriks $r \times r$ harus tidak nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menganggap $r = j$ secara otomatis kadang salah; jika dua dimensi selalu muncul dalam rasio tetap (misal $M/T$ selalu bersama), maka peringkat $r$ turun menjadi $2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$r = \text{rank}(A) \Leftrightarrow \det(A_{r \times r}) \neq 0$ untuk setidaknya satu submatriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kecepatan gelombang air dangkal $c = f(g, h)$ memiliki $k = 3$ variabel, dimensi yang muncul hanya $L$ dan $T$ ($j = 2, r = 2$). Maka $p = 3 - 2 = 1 \Rightarrow c / \sqrt{g h} = \text{konstan}$. Latihan: jika seseorang memaksa $r = 3$ pada soal tersebut, apa yang terjadi? Jawaban: $p = 0$, hasil tidak masuk akal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma eliminasi Gauss-Jordan untuk matriks besar.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan fatal pada kasus khusus Bab 4. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji determinan ketika memilih variabel berulang sehingga sistem persamaan tidak punya solusi tunggal.</p>
</details>
<details>
<summary><h3>D. Aturan emas memilih variabel berulang yang baik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.D: Memilih kombinasi variabel berulang agar gugus Pi langsung berbentuk bilangan standar (Reynolds, Froude, dll.). Batas: Tidak membahas metode pemilihan otomatis pada perangkat lunak simbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi variabel berulang agar gugus Pi langsung berbentuk bilangan standar (Reynolds, Froude, dll.).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih 1 variabel geometri ($D$ atau $L$), 1 variabel kinematik ($V$), dan 1 sifat fluida ($\rho$)</li>
    <li>Hindari memilih dua variabel yang dimensinya hanya berbeda pangkat (misal $D$ dan luas $A = \pi D^2/4$)</li>
    <li>Jangan memasukkan variabel terikat (misal $F_D$ atau $\Delta p$) ke himpunan berulang</li>
    <li>Pastikan seluruh dimensi dasar terwakili oleh gabungan variabel berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun secara matematis banyak kombinasi variabel berulang sah, memilih $(L\text{ atau }D, V, \rho)$ hampir selalu memunculkan gugus klasik yang mudah dibandingkan dengan buku teks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi standar mekanika fluida: $\{D, V, \rho\} \Rightarrow$ tiap dimensi $L, T, M$ muncul secara sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aliran pipa, memilih $(D, V, \rho)$ menghasilkan $Re = \rho V D / \mu$ dan $Eu = \Delta p/(\rho V^2)$. Sebaliknya, memilih $(D, \mu, \rho)$ justru menyembunyikan $V$ di tempat tak lazim. Latihan: bolehkah $(D, A, \rho)$ dipilih sebagai variabel berulang? Jawaban: tidak, karena $[A] = [D]^2$ sehingga tidak independen secara dimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pemilihan otomatis pada perangkat lunak simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sepanjang Bab 4-9. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $(L, D, \rho)$ sebagai variabel berulang padahal $L$ dan $D$ berdimensi sama $[L]$.</p>
</details>
<details>
<summary><h3>E. Manipulasi sah gugus Pi (membalik, memangkatkan, dan mengalikan)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.E: Menyusun ulang gugus Pi hasil hitungan mentah agar sesuai konvensi baku teknik fluida. Batas: Tidak membahas grup Lie dalam persamaan diferensial parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun ulang gugus Pi hasil hitungan mentah agar sesuai konvensi baku teknik fluida.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membalik gugus: $1/\Pi = \rho V D / \mu = Re$</li>
    <li>Mengambil akar atau pangkat: $\sqrt{\Pi} = V/\sqrt{g L} = Fr$</li>
    <li>Mengalikan dua gugus untuk mengganti satu gugus lama: $\Pi_a' = \Pi_a \cdot \Pi_b$</li>
    <li>Aturan mutlak: jumlah total gugus independen tetap $k - r$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gugus Pi hasil Buckingham Pi tidak unik; kita bebas membalik, memangkatkan, atau mengalikan dengan konstanta murni (seperti $2$ pada $C_D = F_D/(\frac{1}{2}\rho V^2 A)$) selama kebebasan liniernya terjaga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari $\Pi_1 = F_D/(\rho V^2 D^2)$, bentuk standar drag coefficient: $C_D = \frac{F_D}{\frac{1}{2}\rho V^2 (\pi D^2/4)} = \frac{8}{\pi} \Pi_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhitungan mentah sering memberi $\Pi = g L / V^2$. Dengan membalik lalu menarik akar diperoleh bilangan Froude standar $Fr = V/\sqrt{g L}$. Latihan: jika tersedia $\Pi_1 = \rho V L / \mu$ dan $\Pi_2 = \mu / (\rho V D)$, apakah keduanya independen? Jawaban: jika $L/D$ ada, $\Pi_1 \cdot \Pi_2 = L/D$ sehingga satu dapat diganti oleh rasio geometri $L/D$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup Lie dalam persamaan diferensial parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah identifikasi bilangan klasik di Bab 5-9. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua gugus lalu menyimpan ketiga-tiganya sebagai parameter independen.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Contoh Lengkap Penerapan Buckingham Pi</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mencakup 5 subbab (A s.d. E) dengan fokus pada Contoh Lengkap Penerapan Buckingham Pi: Menurunkan pasangan gugus $(C_D, Re)$ dari lima variabel fisik secara lengkap hingga Menurunkan bilangan Strouhal ($St$) untuk aliran tak tunak di belakang silinder.</p>
<details>
<summary><h3>A. Studi 1: Gaya hambat ($F_D$) pada bola dan silinder halus</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.A: Menurunkan pasangan gugus $(C_D, Re)$ dari lima variabel fisik secara lengkap. Batas: Tidak membahas krisis hambatan lapisan batas turbulen secara rinci (Buku 09).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan pasangan gugus $(C_D, Re)$ dari lima variabel fisik secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar variabel: $F_D = f(D, V, \rho, \mu)$ ($k = 5, r = 3, p = 2$)</li>
    <li>Variabel berulang: $(D, V, \rho)$</li>
    <li>Penurunan $\Pi_1 = F_D/(\rho V^2 D^2)$ dan $\Pi_2 = \mu/(\rho V D)$</li>
    <li>Transformasi ke bentuk standar $C_D = \phi(Re)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah bola dalam aliran seragam adalah contoh paling terkenal dari kekuatan analisis dimensi karena satu kurva $C_D(Re)$ berlaku dari debu di udara hingga bola meriam di air.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Pi_1 = F_D D^a V^b \rho^c \Rightarrow M^{1+c} L^{1+a+b-3c} T^{-2-b} = 1 \Rightarrow c=-1, b=-2, a=-2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola berdiameter $D = 0,05$ m bergerak $V = 2$ m/s di air ($\rho = 998\,\text{kg/m}^3, \mu = 10^{-3}\,\text{Pa}\cdot\text{s}$) memiliki $Re = (998)(2)(0,05)/10^{-3} = 99.800$. Latihan: jika pada $Re \approx 10^5$, $C_D = 0,47$, berapa $F_D$? Jawaban: $F_D = 0,5(0,47)(998)(2^2)(\pi \cdot 0,05^2 / 4) \approx 1,84$ N.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas krisis hambatan lapisan batas turbulen secara rinci (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke kesamaan terowongan angin Bab 11. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter $D$ pada rumus luas proyeksi $A$ sebagai $D^2$ alih-alih $\pi D^2/4$ saat menghitung gaya dengan $C_D$ buku teks.</p>
</details>
<details>
<summary><h3>B. Studi 2: Jatuh tekanan ($\Delta p$) dalam pipa lurus kasar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.B: Menurunkan gugus utama aliran dalam pipa yang menjadi dasar diagram Moody. Batas: Tidak membahas pembacaan penuh diagram Moody (materi utama Buku 07).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan gugus utama aliran dalam pipa yang menjadi dasar diagram Moody.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar variabel: $\Delta p = f(D, L, \varepsilon, V, \rho, \mu)$ ($k = 7, r = 3, p = 4$)</li>
    <li>Variabel berulang: $(D, V, \rho)$</li>
    <li>Gugus yang muncul: $\Delta p/(\rho V^2)$, $L/D$, $\varepsilon/D$, dan $Re = \rho V D/\mu$</li>
    <li>Keterkaitan langsung ke persamaan Darcy-Weisbach</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena jatuh tekanan berbanding lurus dengan rasio panjang $L/D$ pada aliran berkembang penuh, empat gugus Pi menyusut menjadi hubungan faktor gesekan $f = \phi(Re, \varepsilon/D)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{\Delta p}{\rho V^2} = \frac{L}{D} \cdot \frac{f}{2} \Rightarrow \Delta p = f \frac{L}{D} \frac{\rho V^2}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa $D = 0,1$ m, $L = 20$ m, $\varepsilon = 0,0002$ m memberi $L/D = 200$ dan kekasaran relatif $\varepsilon/D = 0,002$. Latihan: bila $f = 0,025$, $\rho = 1000\,\text{kg/m}^3$, dan $V = 2$ m/s, hitung $\Delta p$! Jawaban: $\Delta p = 0,025(200)(1000 \cdot 4 / 2) = 10.000$ Pa ($10$ kPa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembacaan penuh diagram Moody (materi utama Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 06 langsung menuju Buku 07. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan kekasaran permukaan $\varepsilon$ sehingga gagal menjelaskan pipa turbulen kasar.</p>
</details>
<details>
<summary><h3>C. Studi 3: Gaya dan daya pompa sentrifugal (hukum afinitas)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.C: Menurunkan koefisien aliran, koefisien head, dan koefisien daya turbomesin. Batas: Tidak membahas kurva efisiensi kavitasi NPSH (lihat rumpun Turbomesin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan koefisien aliran, koefisien head, dan koefisien daya turbomesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel: $gH, P = f(Q, N, D, \rho, \mu)$</li>
    <li>Variabel berulang: $(N, D, \rho)$</li>
    <li>Koefisien aliran $C_Q = Q/(N D^3)$ dan head $C_H = gH/(N^2 D^2)$</li>
    <li>Koefisien daya $C_P = P/(\rho N^3 D^5)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran pompa yang sangat turbulen, pengaruh bilangan Reynolds kecil sehingga ketiga koefisien $(C_Q, C_H, C_P)$ melahirkan hukum afinitas pompa yang dipakai luas di industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pompa serupa secara geometris: $Q_2/Q_1 = (N_2/N_1)(D_2/D_1)^3$; $H_2/H_1 = (N_2/N_1)^2(D_2/D_1)^2$; $P_2/P_1 = (N_2/N_1)^3(D_2/D_1)^5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kecepatan putar $N$ pompa dinaikkan $20\%$ ($N_2/N_1 = 1,2$) pada diameter tetap, debit naik $1,2\times$, head naik $1,2^2 = 1,44\times$, dan daya naik $1,2^3 = 1,728\times$! Latihan: mengapa motor pompa sering overload saat RPM dinaikkan sedikit saja? Jawaban: karena daya meningkat menurut pangkat tiga RPM.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva efisiensi kavitasi NPSH (lihat rumpun Turbomesin).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke hukum kesamaan Bab 10-12. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira daya pompa hanya naik sebanding lurus dengan RPM.</p>
</details>
<details>
<summary><h3>D. Studi 4: Tetesan cair dan pemecahan jet (pengaruh tegangan permukaan)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.D: Menurunkan bilangan Weber ($We$) dari variabel diameter tetesan, kecepatan, densitas, dan tegangan permukaan. Batas: Tidak membahas stabilitas Rayleigh-Plateau penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bilangan Weber ($We$) dari variabel diameter tetesan, kecepatan, densitas, dan tegangan permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar variabel: $d = f(V, \rho, \sigma, \mu)$ atau $F = f(D, V, \rho, \sigma)$</li>
    <li>Penggunaan variabel berulang $(D, V, \rho)$</li>
    <li>Munculnya gugus Weber $We = \rho V^2 D / \sigma$</li>
    <li>Kapan efek viskositas ikut membentuk bilangan Ohnesorge $Oh = \sqrt{We}/Re$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fenomena skala kecil seperti semprotan bahan bakar, gelembung, atau tinta printer, gaya tegangan permukaan $\sigma$ menyaingi gaya inersia sehingga analisis dimensi wajib menyertakan $[\sigma] = M T^{-2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$We = \frac{\rho V^2 D}{\sigma}$. Periksa: $(M L^{-3})(L^2 T^{-2})(L)/(M T^{-2}) = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tetesan air ($\rho = 998\,\text{kg/m}^3, \sigma = 0,0728\,\text{N/m}$) berdiameter $2$ mm bergerak $1$ m/s memiliki $We = 998(1^2)(0,002)/0,0728 \approx 27,4$. Latihan: apa makna fisik $We \gg 1$? Jawaban: gaya inersia mendominasi sehingga tetesan mudah pecah teratomisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stabilitas Rayleigh-Plateau penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendalami bilangan Weber di Bab 8. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan $\sigma$ pada masalah jet semprotan mikro.</p>
</details>
<details>
<summary><h3>E. Studi 5: Frekuensi pelepasan vorteks (Von Kármán vortex street)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.E: Menurunkan bilangan Strouhal ($St$) untuk aliran tak tunak di belakang silinder. Batas: Tidak membahas analisis getaran resonansi struktural penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bilangan Strouhal ($St$) untuk aliran tak tunak di belakang silinder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel: frekuensi $f_{\text{vortex}} = g(D, V, \rho, \mu)$</li>
    <li>Variabel berulang: $(D, V, \rho)$</li>
    <li>Munculnya bilangan Strouhal $St = f D / V$ sebagai fungsi $Re$</li>
    <li>Fakta empiris: $St \approx 0,20\text{--}0,21$ untuk rentang $Re \approx 300\text{--}10^5$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi berhasil memprediksi bahwa frekuensi getaran kabel listrik atau cerobong asap akibat angin sebanding lurus dengan kecepatan angin dan berbanding terbalik dengan diameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$St = \frac{f D}{V} = \phi(Re) \Rightarrow f \approx 0,20 \frac{V}{D}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel listrik berdiameter $D = 0,02$ m tertiup angin $V = 10$ m/s ($Re \approx 13.300$) menghasilkan frekuensi vorteks $f \approx 0,20(10)/0,02 = 100$ Hz (bunyi mendengung!). Latihan: bila kecepatan angin berlipat dua, bagaimana perubahan frekuensi? Jawaban: frekuensi ikut berlipat dua ($200$ Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis getaran resonansi struktural penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dikenalkan kembali pada bilangan dinamik tambahan Bab 9. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi vorteks meningkat seiring bertambah besarnya diameter silinder.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Bilangan Reynolds (Re): Inersia vs Viskos</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mencakup 5 subbab (A s.d. E) dengan fokus pada Bilangan Reynolds (Re): Inersia vs Viskos: Menjelaskan asal-usul fisik bilangan Reynolds dari perbandingan skala gaya dalam fluida hingga Menjelaskan kapan pengujian model diperbolehkan pada $Re_m < Re_p$ asalkan keduanya sudah turbulen penuh.</p>
<details>
<summary><h3>A. Arti fisis rasio gaya inersia terhadap gaya viskos</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.A: Menjelaskan asal-usul fisik bilangan Reynolds dari perbandingan skala gaya dalam fluida. Batas: Tidak membahas persamaan momentum Navier-Stokes penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan asal-usul fisik bilangan Reynolds dari perbandingan skala gaya dalam fluida.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala gaya inersia: $F_{\text{inersia}} \sim \rho V^2 L^2$</li>
    <li>Skala gaya viskos: $F_{\text{viskos}} \sim \mu (V/L) L^2 = \mu V L$</li>
    <li>Pembagian keduanya menghasilkan $Re = \rho V L / \mu = V L / \nu$</li>
    <li>Mengapa viskositas kinematik $\nu$ mempermudah perbandingan antar fluida</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds adalah parameter tak berdimensi paling sentral dalam mekanika fluida karena mengukur pertarungan antara kecenderungan momentum fluida untuk terus melaju (inersia) dan redaman gesekan internalnya (viskositas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Re = \frac{F_{\text{inersia}}}{F_{\text{viskos}}} = \frac{\rho V L}{\mu} = \frac{V L}{\nu}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk udara ($\nu = 1,5 \times 10^{-5}\,\text{m}^2/\text{s}$) dan air ($\nu = 1,0 \times 10^{-6}\,\text{m}^2/\text{s}$) pada $V$ dan $L$ yang sama, air memiliki $Re$ <strong>15 kali lebih besar</strong> daripada udara! Latihan: mengapa air mengalir lebih mudah menjadi turbulen dibanding minyak pelumas? Jawaban: viskositas kinematik air jauh lebih kecil daripada minyak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan momentum Navier-Stokes penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seluruh Bab 5 dan seluruh Buku 07. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena udara lebih ringan dari air, udara pasti memiliki $Re$ lebih besar (lupa memperhitungkan perbandingan $\mu$).</p>
</details>
<details>
<summary><h3>B. Pemilihan panjang karakteristik $L_c$ pada berbagai geometri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.B: Menentukan dimensi panjang karakteristik $L_c$ yang tepat untuk pipa, saluran non-lingkaran, dan pelat. Batas: Tidak membahas aliran saluran terbuka sebagian penuh secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan dimensi panjang karakteristik $L_c$ yang tepat untuk pipa, saluran non-lingkaran, dan pelat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa lingkaran penuh: $L_c = D$ (diameter dalam)</li>
    <li>Saluran non-lingkaran: diameter hidraulik $D_h = 4 A / P_w$</li>
    <li>Pelat datar (aliran luar): jarak dari tepi depan $x$ atau panjang total $L$</li>
    <li>Benda tumpul (bola/silinder): diameter terluar $D$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai bilangan Reynolds bergantung langsung pada pilihan $L_c$; memakai jari-jari alih-alih diameter akan mengubah angka kritis menjadi setengahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$D_h = \frac{4 A}{P_w}$. Untuk saluran persegi $a \times b$: $D_h = \frac{2 a b}{a + b}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran udara persegi panjang $0,4$ m $\times 0,2$ m memiliki $A = 0,08\,\text{m}^2$ dan $P_w = 1,2$ m, sehingga $D_h = 4(0,08)/1,2 = 0,267$ m. Latihan: periksa apakah rumus $D_h$ kembali ke $D$ untuk pipa lingkaran penuh! Jawaban: $4(\pi D^2/4)/(\pi D) = D$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aliran saluran terbuka sebagian penuh secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan ulang di Buku 07 untuk ducting dan anulus. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang pipa $L$ ke dalam $Re$ aliran pipa alih-alih diameter dalam $D$.</p>
</details>
<details>
<summary><h3>C. Rezim aliran berdasarkan rentang nilai $Re$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.C: Mengelompokkan perilaku fisik aliran dari merayap (Stokes) hingga turbulen penuh. Batas: Tidak membahas transisi laminer khusus di kondisi laboratorium bebas getaran ($Re > 10^4$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan perilaku fisik aliran dari merayap (Stokes) hingga turbulen penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran Stokes/creeping ($Re \ll 1$): gaya viskos dominan penuh</li>
    <li>Aliran laminar ($Re < 2300$ untuk pipa; $< 5 \times 10^5$ untuk pelat datar)</li>
    <li>Zona transisi ($2300 \le Re \le 4000$ untuk pipa)</li>
    <li>Aliran turbulen ($Re > 4000$ untuk pipa)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $Re$ kritis berbeda antar geometri karena sifat gangguan batas berbeda antara aliran terkungkung dalam pipa dan aliran bebas di atas pelat datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pipa lingkaran: laminar $Re_D < 2300$; transisi $2300\text{--}4000$; turbulen $Re_D > 4000$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran minyak ($\nu = 10^{-4}\,\text{m}^2/\text{s}$) di pipa $D = 0,05$ m dengan $V = 2$ m/s memiliki $Re = 2(0,05)/10^{-4} = 1000$ (laminar). Latihan: jika fluida diganti air ($\nu = 10^{-6}\,\text{m}^2/\text{s}$) dengan $V$ dan $D$ sama, apa rezim alirannya? Jawaban: $Re = 100.000$ (turbulen penuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transisi laminer khusus di kondisi laboratorium bebas getaran ($Re > 10^4$).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Buku 07. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas $Re = 2300$ pipa untuk memprediksi transisi pada aliran udara di atas pelat datar.</p>
</details>
<details>
<summary><h3>D. Kesamaan Reynolds dalam pengujian terowongan angin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.D: Menghitung kecepatan uji model yang diperlukan ketika skala diperkecil di udara atmosfer. Batas: Tidak membahas teknik koreksi dinding terowongan angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kecepatan uji model yang diperlukan ketika skala diperkecil di udara atmosfer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kesamaan dinamik: $Re_m = Re_p \Rightarrow \frac{\rho_m V_m L_m}{\mu_m} = \frac{\rho_p V_p L_p}{\mu_p}$</li>
    <li>Keterbatasan udara atmosfer: model $1:10$ menuntut $V_m = 10 V_p$ (bisa masuk rezim kompresibel!)</li>
    <li>Solusi 1: meningkatkan tekanan (densitas $\rho_m$) dalam terowongan angin bertekanan</li>
    <li>Solusi 2: mengganti fluida uji dengan air atau nitrogen kriogenik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyamakan bilangan Reynolds untuk model skala kecil di fluida yang sama menuntut kecepatan uji naik sebanding kebalikan skala panjang, yang sering kali memicu efek kompresibilitas ($Ma > 0,3$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fluida sama: $V_m = V_p \cdot (L_p / L_m)$. Fluida berbeda: $V_m = V_p \frac{\nu_m}{\nu_p} \frac{L_p}{L_m}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model mobil skala $1:5$ diuji pada terowongan angin udara atmosfer untuk meniru mobil melaju $V_p = 30$ m/s ($108$ km/jam). Kesamaan $Re$ menuntut $V_m = 5 \times 30 = 150$ m/s ($Ma \approx 0,44$, mulai kompresibel!). Latihan: bagaimana jika model diuji di air ($\nu_p/\nu_m = 15$)? Jawaban: $V_m = 30 \times (1/15) \times 5 = 10$ m/s (sangat nyaman!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik koreksi dinding terowongan angin.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung di Bab 11. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan $V_m$ melewati $100$ m/s di udara untuk model skala kecil tanpa memeriksa bilangan Mach.</p>
</details>
<details>
<summary><h3>E. Efek ketidakpekaan Reynolds pada benda tumpul (Reynolds independence)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.E: Menjelaskan kapan pengujian model diperbolehkan pada $Re_m < Re_p$ asalkan keduanya sudah turbulen penuh. Batas: Tidak membahas aerodinamika turbulensi atmosfer lapisan batas bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan pengujian model diperbolehkan pada $Re_m < Re_p$ asalkan keduanya sudah turbulen penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep daerah independen-Reynolds saat $C_D$ atau $C_p$ menjadi datar</li>
    <li>Contoh: gedung pencakar langit, jembatan, dan aliran pipa turbulen kasar</li>
    <li>Ambang praktis: uji model mobil sering sah asalkan $Re_m > 10^6$</li>
    <li>Risiko besar jika berada dekat krisis hambatan bola/silinder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk benda bersudut tajam (di mana titik separasi terkunci oleh geometri), koefisien gaya menjadi hampir tidak sensitif terhadap perubahan $Re$ di atas ambang tinggi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $Re_m \ge Re_{\text{indep}}$, maka $C_{D,m} \approx C_{D,p}$ meskipun $Re_m < Re_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gedung berujung tajam, titik separasi selalu berada di tepi sudut gedung, sehingga pengujian pada $Re_m = 5 \times 10^5$ sudah cukup mewakili angin nyata $Re_p = 10^7$. Latihan: apakah aturan ini aman untuk bola halus di sekitar $Re = 2 \times 10^5$? Jawaban: tidak, karena pada rentang itu $C_D$ anjlok drastis dari $0,5$ ke $0,2$ (krisis hambatan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aerodinamika turbulensi atmosfer lapisan batas bumi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 11 dan Bab 13. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kemandirian $Re$ pada silinder halus atau airfoil berprofil lengkung.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Bilangan Froude (Fr): Inersia vs Gravitasi</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mencakup 5 subbab (A s.d. E) dengan fokus pada Bilangan Froude (Fr): Inersia vs Gravitasi: Menurunkan bilangan Froude dari perbandingan momentum aliran terhadap gaya berat permukaan bebas hingga Menerapkan bilangan Froude berbasis panjang lambung untuk membandingkan kecepatan kapal berbeda ukuran.</p>
<details>
<summary><h3>A. Arti fisis rasio gaya inersia terhadap gaya gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.A: Menurunkan bilangan Froude dari perbandingan momentum aliran terhadap gaya berat permukaan bebas. Batas: Tidak membahas klasifikasi aliran saluran terbuka berubah lambat penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bilangan Froude dari perbandingan momentum aliran terhadap gaya berat permukaan bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala gaya inersia $\rho V^2 L^2$ vs gaya gravitasi $\rho g L^3$</li>
    <li>Bentuk standar $Fr = V / \sqrt{g L}$ (beberapa buku memakai $Fr^2 = V^2/(gL)$)</li>
    <li>Peran panjang karakteristik $L$ (kedalaman air $y$ atau panjang kapal $L$)</li>
    <li>Kapan $Fr$ penting: hanya bila ada permukaan bebas (air-udara) atau variasi densitas gravitasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Froude mengendalikan semua aliran berpermukaan bebas seperti saluran terbuka, pelimpah bendungan, gelombang laut, dan hambatan gelombang kapal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Fr = \frac{V}{\sqrt{g L}} = \sqrt{\frac{F_{\text{inersia}}}{F_{\text{gravitasi}}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran sungai berkecepatan $V = 2$ m/s dengan kedalaman $y = 1$ m memiliki $Fr = 2/\sqrt{9,81 \times 1} \approx 0,64$. Latihan: jika kedalaman mengecil menjadi $y = 0,25$ m dengan $V = 2$ m/s, berapa $Fr$? Jawaban: $Fr = 2/\sqrt{9,81 \times 0,25} \approx 1,28$ (berubah menjadi superkritis!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi aliran saluran terbuka berubah lambat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan bilangan Reynolds Bab 5. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bilangan Froude pada aliran fluida tertutup penuh di dalam pipa horizontal.</p>
</details>
<details>
<summary><h3>B. Rezim aliran subkritis, kritis, dan superkritis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.B: Menghubungkan nilai $Fr$ dengan kecepatan rambat gelombang dangkal $c_w = \sqrt{g y}$. Batas: Tidak membahas perhitungan tinggi konjugat loncatan air secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan nilai $Fr$ dengan kecepatan rambat gelombang dangkal $c_w = \sqrt{g y}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Subkritis ($Fr < 1$): aliran tenang, riak dapat merambat ke hulu</li>
    <li>Kritis ($Fr = 1$): kecepatan aliran tepat sama dengan kecepatan gelombang</li>
    <li>Superkritis ($Fr > 1$): aliran deras, gangguan hanya tersapu ke hilir</li>
    <li>Fenomena loncatan air (hydraulic jump) saat berubah dari $Fr > 1$ ke $Fr < 1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Froude adalah analogi mekanika air terhadap bilangan Mach di udara: keduanya membandingkan kecepatan fluida terhadap kecepatan rambat sinyal gangguan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan gelombang air dangkal: $c_w = \sqrt{g y}$; $Fr = V / c_w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kedalaman air $y = 0,4$ m, kecepatan rambat gelombang dangkal $c_w = \sqrt{9,81 \times 0,4} \approx 1,98$ m/s. Bila aliran air $3$ m/s, $Fr = 3/1,98 = 1,51$ (superkritis). Latihan: dapatkah riak batu yang dijatuhkan bergerak ke hulu saat $Fr = 1,51$? Jawaban: tidak, seluruh riak tersapu ke hilir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan tinggi konjugat loncatan air secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analogi $Ma$ di Bab 7. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar syarat $Fr < 1$ dengan aliran superkritis.</p>
</details>
<details>
<summary><h3>C. Skala waktu, kecepatan, dan debit pada pemodelan Froude</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.C: Menurunkan faktor skala $(V_m/V_p, t_m/t_p, Q_m/Q_p, F_m/F_p)$ dari syarat $Fr_m = Fr_p$. Batas: Tidak membahas pemodelan distorsi skala vertikal-horizontal muara sungai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan faktor skala $(V_m/V_p, t_m/t_p, Q_m/Q_p, F_m/F_p)$ dari syarat $Fr_m = Fr_p$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala kecepatan: $\lambda_V = \lambda_L^{1/2}$</li>
    <li>Skala waktu: $\lambda_t = \lambda_L / \lambda_V = \lambda_L^{1/2}$</li>
    <li>Skala debit: $\lambda_Q = \lambda_L^2 \lambda_V = \lambda_L^{5/2}$</li>
    <li>Skala gaya (densitas sama): $\lambda_F = \lambda_L^3$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena percepatan gravitasi $g$ di bumi hampir sama untuk model dan prototipe ($g_m = g_p$), penyamaan Froude mengunci seluruh rasio skala hidraulik dalam pangkat sederhana dari rasio panjang $\lambda_L$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan $\lambda_L = L_m/L_p$: $V_m/V_p = \lambda_L^{1/2}$; $Q_m/Q_p = \lambda_L^{5/2}$; $F_m/F_p = (\rho_m/\rho_p)\lambda_L^3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model pelimpah bendungan berskala $1:16$ ($\lambda_L = 1/16$) diuji untuk debit prototipe $Q_p = 1024\,\text{m}^3/\text{s}$. Maka debit model yang dibutuhkan adalah $Q_m = 1024 \times (1/16)^{2,5} = 1024 / 1024 = 1\,\text{m}^3/\text{s}$. Latihan: jika waktu gelombang di model $5$ s, berapa waktu di bendungan asli? Jawaban: $t_p = 5 \times \sqrt{16} = 20$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan distorsi skala vertikal-horizontal muara sungai.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada Bab 12 (uji saluran terbuka). Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala luas $\lambda_L^2$ alih-alih $\lambda_L^{5/2}$ untuk mengonversi debit air model ke prototipe.</p>
</details>
<details>
<summary><h3>D. Konflik Froude vs Reynolds pada uji tangki tarik (towing tank)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.D: Menjelaskan mengapa $Fr_m = Fr_p$ dan $Re_m = Re_p$ tidak mungkin terpenuhi serentak dengan air yang sama. Batas: Tidak membahas rincian metode ekstrapolasi ITTC-1957 penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa $Fr_m = Fr_p$ dan $Re_m = Re_p$ tidak mungkin terpenuhi serentak dengan air yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$Fr_m = Fr_p$ menuntut $V_m / V_p = \lambda_L^{1/2}$ (kecepatan model diperkecil)</li>
    <li>$Re_m = Re_p$ menuntut $V_m / V_p = \lambda_L^{-1}$ (kecepatan model diperbesar)</li>
    <li>Syarat gabungan viskositas: $\nu_m / \nu_p = \lambda_L^{3/2}$</li>
    <li>Tidak ada cairan murah berviskositas ratusan kali lebih rendah daripada air</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konflik Froude-Reynolds adalah salah satu dilema klasik paling terkenal dalam rekayasa eksperimental; untuk skala $1:25$, cairan model harus memiliki viskositas $1/125$ kali viskositas air.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{\nu_m}{\nu_p} = \left(\frac{L_m}{L_p}\right)^{3/2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model skala $1:16$ ($\lambda_L = 1/16$), penyamaan $Fr$ dan $Re$ sekaligus menuntut $\nu_m/\nu_p = (1/16)^{1,5} = 1/64$. Karena tidak ada cairan praktis seperti itu, insinyur kapal memilih menyamakan $Fr$ saja lalu mengoreksi hambatan gesek memakai rumus empiris! Latihan: berapa $\nu_m/\nu_p$ untuk skala $1:4$? Jawaban: $(1/4)^{1,5} = 1/8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian metode ekstrapolasi ITTC-1957 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani konflik kesamaan parsial di Bab 10.D. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar ukuran air atau menambah garam akan memperbaiki konflik $\nu_m/\nu_p$.</p>
</details>
<details>
<summary><h3>E. Hambatan gelombang kapal dan Froude panjang kapal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.E: Menerapkan bilangan Froude berbasis panjang lambung untuk membandingkan kecepatan kapal berbeda ukuran. Batas: Tidak membahas desain propeler dan stabilitas roll kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan bilangan Froude berbasis panjang lambung untuk membandingkan kecepatan kapal berbeda ukuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Froude kapal: $Fr_L = V / \sqrt{g L}$</li>
    <li>Batas kecepatan lambung (hull speed): sekitar $Fr_L \approx 0,40$</li>
    <li>Mengapa kapal yang lebih panjang dapat berlayar lebih cepat secara efisien</li>
    <li>Klasifikasi kapal displacement ($Fr_L < 0,4$) vs planing ($Fr_L > 0,8$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapal yang panjang menciptakan pola gelombang dengan panjang gelombang lebih besar sehingga butuh energi jauh lebih sedikit untuk melaju cepat di permukaan laut dibanding perahu pendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_{\text{hull}} \approx 0,40 \sqrt{g L}$ (dengan $L$ panjang garis air dalam meter).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perahu panjang $L = 9$ m memiliki kecepatan lambung sekitar $0,40 \sqrt{9,81 \times 9} \approx 3,76$ m/s ($7,3$ knot), sedangkan kapal $L = 100$ m mencapai $\approx 12,5$ m/s ($24,3$ knot). Latihan: mengapa kapal kecil tidak efisien jika dipaksa mencapai $12,5$ m/s? Jawaban: karena $Fr_L$ mencapai $1,33$, memicu hambatan gelombang raksasa (atau harus berbentuk planing).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain propeler dan stabilitas roll kapal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus Bab 6. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kedalaman laut alih-alih panjang lambung $L$ saat menghitung $Fr$ kapal di laut dalam.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Bilangan Mach (Ma): Inersia vs Kompresibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mencakup 5 subbab (A s.d. E) dengan fokus pada Bilangan Mach (Ma): Inersia vs Kompresibilitas: Menghubungkan bilangan Mach dengan kompresibilitas gas dan perubahan rapat massa hingga Menjelaskan lonjakan tajam $C_D$ pada daerah transonik di sekitar $Ma = 0,8\text{--}1,0$.</p>
<details>
<summary><h3>A. Arti fisis rasio kecepatan fluida terhadap kecepatan suara lokal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.A: Menghubungkan bilangan Mach dengan kompresibilitas gas dan perubahan rapat massa. Batas: Tidak membahas termodinamika shock normal dan gelombang ekspansi Prandtl-Meyer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan bilangan Mach dengan kompresibilitas gas dan perubahan rapat massa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $Ma = V / c$, dengan $c = \sqrt{k R T}$ untuk gas ideal</li>
    <li>Hubungan ke modulus bulk: $Ma^2 = \rho V^2 / E_v$</li>
    <li>Mengapa $c$ di udara bergantung pada suhu mutlak $T$ (Kelvin), bukan tekanan saja</li>
    <li>Perbedaan nilai $c$ di udara ($343$ m/s pada $20\,^\circ$C) vs air ($1480$ m/s)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Mach mengukur seberapa dekat kecepatan aliran terhadap kecepatan perambatan gelombang tekanan suara di dalam medium fluida tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Ma = \frac{V}{c}$; gas ideal: $c = \sqrt{\gamma R T}$ (udara: $\gamma = 1,4$, $R = 287\,\text{J/(kg}\cdot\text{K)}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pesawat terbang $V = 250$ m/s di ketinggian dengan suhu udara $T = 223$ K ($-50\,^\circ$C) mengalami $c = \sqrt{1,4(287)(223)} \approx 299$ m/s, sehingga $Ma = 250/299 \approx 0,836$. Latihan: mengapa pesawat dapat mencapai angka Mach lebih tinggi di dataran tinggi bersuhu dingin pada kecepatan $V$ yang sama? Jawaban: karena kecepatan suara $c$ turun bersama $\sqrt{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas termodinamika shock normal dan gelombang ekspansi Prandtl-Meyer.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan $Re$ dan $Fr$. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suhu derajat Celsius ($^\circ$C) di dalam rumus $\sqrt{\gamma R T}$ alih-alih Kelvin.</p>
</details>
<details>
<summary><h3>B. Ambang batas aliran tak kompresibel ($Ma < 0,3$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.B: Membuktikan secara kuantitatif kapan variasi rapat massa dapat diabaikan dalam perhitungan teknik. Batas: Tidak membahas aliran hipersonik ($Ma > 5$) dan disosiasi gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara kuantitatif kapan variasi rapat massa dapat diabaikan dalam perhitungan teknik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan isentropik: $\rho_0 / \rho = (1 + \frac{\gamma-1}{2} Ma^2)^{\frac{1}{\gamma-1}}$</li>
    <li>Pada $Ma = 0,3$, variasi densitas hanya sekitar $4,4\%$</li>
    <li>Kecepatan udara batas praktis: $V \approx 100$ m/s ($360$ km/jam)</li>
    <li>Klasifikasi subsonik ($< 0,8$), transonik ($0,8\text{--}1,2$), supersonik ($> 1,2$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan bahwa udara bersifat tak kompresibel ($\rho = \text{konstan}$) sangat akurat hingga sekitar $Ma = 0,3$ sehingga membolehkan penggunaan persamaan Bernoulli standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: $\Delta \rho / \rho_0 \approx \frac{1}{2} Ma^2$. Pada $Ma = 0,3$: $\frac{1}{2}(0,09) = 0,045$ ($4,5\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mobil balap melaju $90$ m/s di udara $20\,^\circ$C ($c = 343$ m/s) memiliki $Ma = 0,262 < 0,3$, sehingga aliran di sekitar bodi masih dapat diperlakukan tak kompresibel. Latihan: berapa persentase perubahan densitas kira-kira pada $Ma = 0,2$? Jawaban: $\frac{1}{2}(0,2)^2 = 0,02$ ($2\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aliran hipersonik ($Ma > 5$) dan disosiasi gas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat uji model Bab 5.D dan Bab 11. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan persamaan Bernoulli tak kompresibel untuk udara berkecepatan $200$ m/s.</p>
</details>
<details>
<summary><h3>C. Gelombang kejut (shock wave) dan sudut kerucut Mach</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.C: Menjelaskan perubahan kualitatif medan tekanan saat $Ma$ melewati angka $1,0$. Batas: Tidak membahas sudut gelombang kejut miring (oblique shock $\theta$-$\beta$-$M$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perubahan kualitatif medan tekanan saat $Ma$ melewati angka $1,0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $Ma < 1$, gangguan tekanan merambat mendahului benda ke segala arah</li>
    <li>Pada $Ma > 1$, gangguan terperangkap di dalam kerucut Mach di belakang benda</li>
    <li>Sudut setengah kerucut Mach: $\sin \alpha = 1 / Ma$</li>
    <li>Penciptaan sonic boom akibat akumulasi gelombang tekanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Begitu kecepatan benda melampaui kecepatan suara, udara di depan benda tidak mendapat peringatan sebelumnya sehingga penyesuaian tekanan terjadi secara mendadak melalui gelombang kejut tipis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sin \alpha = \frac{1}{Ma}$ (hanya berlaku untuk $Ma \ge 1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jet tempur terbang pada $Ma = 2,0$ menghasilkan sudut kerucut Mach $\alpha = \arcsin(1/2) = 30^\circ$. Latihan: apa yang terjadi pada sudut $\alpha$ jika kecepatan meningkat ke $Ma = 4,0$? Jawaban: kerucut makin runcing, $\alpha = \arcsin(0,25) \approx 14,5^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sudut gelombang kejut miring (oblique shock $\theta$-$\beta$-$M$).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analogi $Fr$ Bab 6.B. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $\sin\alpha = 1/Ma$ pada pesawat subsonik ($Ma < 1$).</p>
</details>
<details>
<summary><h3>D. Kesamaan Mach dalam terowongan angin transonik dan supersonik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.D: Menghitung hubungan kecepatan uji model terhadap suhu udara di dalam terowongan angin berkecepatan tinggi. Batas: Tidak membahas rancangan nosel konvergen-divergen de Laval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan kecepatan uji model terhadap suhu udara di dalam terowongan angin berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $Ma_m = Ma_p \Rightarrow V_m / c_m = V_p / c_p$</li>
    <li>Dampak rasio suhu: $V_m = V_p \sqrt{(\gamma_m R_m T_m)/(\gamma_p R_p T_p)}$</li>
    <li>Keuntungan skala: $Ma$ tidak bergantung langsung pada ukuran $L$!</li>
    <li>Tetapi kesamaan $Re$ tetap menuntut tekanan tinggi atau gas dingin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari $Re$ dan $Fr$, bilangan Mach tidak memuat panjang karakteristik $L$; artinya kita dapat menyamakan $Ma$ pada model kecil tanpa harus menaikkan kecepatan sepuluh kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika gas sama ($\gamma, R$ sama): $\frac{V_m}{V_p} = \sqrt{\frac{T_m}{T_p}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pesawat asli terbang $V_p = 255$ m/s pada $T_p = 223$ K ($Ma = 0,85$). Jika model diuji di terowongan angin bersuhu ruang $T_m = 293$ K, kecepatan uji model untuk menyamakan $Ma$ adalah $V_m = 255 \sqrt{293/223} \approx 292$ m/s. Latihan: mengapa terowongan angin supersonik tetap membutuhkan kompressor besar meski $Ma$ mudah disamakan? Jawaban: karena untuk menyamakan $Re$ sekaligus, udara harus dipampatkan atau didinginkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan nosel konvergen-divergen de Laval.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11 (pengujian aerodinamika). Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $V_m = V_p$ tanpa memperhitungkan perbedaan suhu antara atmosfer atas dan ruang uji.</p>
</details>
<details>
<summary><h3>E. Hubungan Mach terhadap hambatan gelombang dan koefisien tekanan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.E: Menjelaskan lonjakan tajam $C_D$ pada daerah transonik di sekitar $Ma = 0,8\text{--}1,0$. Batas: Tidak membahas desain sayap supercritical secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan lonjakan tajam $C_D$ pada daerah transonik di sekitar $Ma = 0,8\text{--}1,0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Drag divergence Mach number ($M_{dd}$)</li>
    <li>Pembentukan kantung supersonik lokal di atas permukaan sayap lengkung</li>
    <li>Gelombang kejut lokal memicu separasi aliran dan lonjakan hambatan</li>
    <li>Korelasi Prandtl-Glauert untuk subsonik kompresibel: $C_p = C_{p0} / \sqrt{1 - Ma^2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahkan saat pesawat terbang di bawah kecepatan suara (misal $Ma = 0,82$), udara yang dipercepat di atas punggung sayap dapat mencapai $Ma > 1$ secara lokal sehingga memicu drag gelombang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi Prandtl-Glauert ($0,3 < Ma < 0,7$): $C_p = \frac{C_{p,0}}{\sqrt{1 - Ma^2}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika koefisien tekanan tak kompresibel $C_{p,0} = -0,60$, maka pada $Ma = 0,6$ nilainya menjadi $-0,60 / \sqrt{1 - 0,36} = -0,60 / 0,8 = -0,75$ (naik $25\%$). Latihan: mengapa rumus ini gagal saat $Ma \rightarrow 1$? Jawaban: penyebut $\sqrt{1 - Ma^2} \rightarrow 0$ sehingga menghasilkan nilai tak hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain sayap supercritical secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan Mach di Bab 7. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan koreksi Prandtl-Glauert pada daerah transonik ($Ma = 0,95$).</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Bilangan Weber (We) dan Euler (Eu)</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mencakup 5 subbab (A s.d. E) dengan fokus pada Bilangan Weber (We) dan Euler (Eu): Menurunkan dan menafsirkan bilangan Weber untuk aliran antarmuka cair-gas dan tetesan hingga Menyajikan peta keputusan cepat untuk memilih bilangan mana yang dominan pada suatu masalah.</p>
<details>
<summary><h3>A. Bilangan Weber: inersia vs tegangan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.A: Menurunkan dan menafsirkan bilangan Weber untuk aliran antarmuka cair-gas dan tetesan. Batas: Tidak membahas kimia surfaktan penurun tegangan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan menafsirkan bilangan Weber untuk aliran antarmuka cair-gas dan tetesan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $We = \rho V^2 L / \sigma$</li>
    <li>Skala gaya inersia $\rho V^2 L^2$ dibagi gaya tegangan permukaan $\sigma L$</li>
    <li>Nilai kritis pemecahan tetesan ($We_{\text{crit}} \approx 10\text{--}12$ untuk break-up sekunder)</li>
    <li>Aplikasi: injector bahan bakar, inkjet printing, buih, dan sungai dangkal beriak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Weber hanya berpengaruh signifikan apabila antarmuka fluida memiliki kelengkungan tajam (skala milimeter atau mikrometer) sehingga energi tegangan permukaan sebanding dengan energi kinetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$We = \frac{\rho V^2 L}{\sigma}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semprotan bahan bakar diesel ($\rho = 830\,\text{kg/m}^3, \sigma = 0,026\,\text{N/m}$) berkecepatan $V = 40$ m/s keluar dari nosel $D = 0,2$ mm menghasilkan $We = 830(1600)(0,0002)/0,026 \approx 10.215$ (atomisasi sempurna!). Latihan: bila ukuran tetesan diperbesar 2 kali dengan $V$ sama, bagaimana perubahan $We$? Jawaban: $We$ naik 2 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia surfaktan penurun tegangan permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Studi 4 di Bab 4.D. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satuan mm untuk $D$ tanpa mengubah ke meter saat $\rho$ dan $\sigma$ dalam SI.</p>
</details>
<details>
<summary><h3>B. Bilangan Euler ($Eu$) dan koefisien tekanan ($C_p$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.B: Menghubungkan beda tekanan dengan energi kinetik aliran dan memahami hubungan $Eu$ terhadap $C_p$. Batas: Tidak membahas perancangan instrumen pitot atau venturi secara lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan beda tekanan dengan energi kinetik aliran dan memahami hubungan $Eu$ terhadap $C_p$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Euler: $Eu = \Delta p / (\rho V^2)$</li>
    <li>Bentuk koefisien tekanan: $C_p = (p - p_\infty) / (\frac{1}{2}\rho V^2) = 2 Eu$</li>
    <li>Aplikasi utama: katup, orifice meter, dan prediksi kerugian tekanan peralatan</li>
    <li>Kaitan erat dengan faktor gesekan pipa: $Eu = f L / (2 D)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Euler adalah parameter keluaran tak berdimensi terpenting dalam banyak uji aliran internal maupun eksternal karena mengubah data tekanan absolut ke dalam bentuk universal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Eu = \frac{\Delta p}{\rho V^2}$; $C_p = \frac{p - p_\infty}{\frac{1}{2}\rho V^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika jatuh tekanan melewati orifice adalah $\Delta p = 8$ kPa pada aliran air ($\rho = 1000\,\text{kg/m}^3$) berkecepatan $V = 4$ m/s, maka $Eu = 8000 / (1000 \times 16) = 0,5$ (setara $C_p = 1,0$). Latihan: pada pengujian model, jika $Eu$ model sama dengan $Eu$ prototipe dan $V_p = 2 V_m$ (fluida sama), berapa rasio $\Delta p_p / \Delta p_m$? Jawaban: $2^2 = 4$ kali lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan instrumen pitot atau venturi secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengukuran tekanan Bab 11-12. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar faktor $\frac{1}{2}$ antara definisi $Eu$ dan $C_p$.</p>
</details>
<details>
<summary><h3>C. Bilangan kavitasi ($\sigma_c$ atau $Ca$) sebagai varian Euler</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.C: Menyesuaikan bilangan Euler dengan tekanan uap jenuh fluida untuk memprediksi terjadinya kavitasi. Batas: Tidak membahas perhitungan NPSH instalasi pompa secara lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan bilangan Euler dengan tekanan uap jenuh fluida untuk memprediksi terjadinya kavitasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\sigma_c = (p_\infty - p_v) / (\frac{1}{2}\rho V^2)$</li>
    <li>Arti fisik: semakin kecil $\sigma_c$, semakin mudah gelembung uap terbentuk</li>
    <li>Aplikasi: propeler kapal, sudu pompa sentrifugal, dan pelimpah bendungan</li>
    <li>Pentingnya menjaga kesamaan $\sigma_c$ pada uji tangki air (cavitation tunnel)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kavitasi terjadi ketika tekanan lokal turun di bawah tekanan uap jenuh $p_v$; penggunaan $\sigma_c$ memungkinkan insinyur memprediksi kapan kavitasi mulai muncul pada skala prototipe.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sigma_c = \frac{p_\infty - p_v}{\frac{1}{2}\rho V^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air pada $20\,^\circ$C memiliki $p_v = 2,34$ kPa. Bila $p_\infty = 101,3$ kPa dan $V = 15$ m/s, maka $\sigma_c = (101300 - 2340)/(0,5 \cdot 1000 \cdot 225) \approx 0,88$. Latihan: apa yang terjadi bila suhu air naik menjadi $60\,^\circ$C ($p_v = 19,9$ kPa)? Jawaban: $\sigma_c$ turun menjadi $0,72$, sehingga kavitasi jauh lebih mudah terjadi!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan NPSH instalasi pompa secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Euler dengan keselamatan turbomesin. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tekanan ukur (gauge) di dalam rumus $(p_\infty - p_v)$ padahal $p_v$ selalu berpatokan pada tekanan absolut.</p>
</details>
<details>
<summary><h3>D. Efek skala tegangan permukaan pada model saluran terbuka sangat dangkal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.D: Menentukan kedalaman minimum model air agar efek tegangan permukaan ($We$) tidak merusak data. Batas: Tidak membahas perancangan flume laboratorium lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kedalaman minimum model air agar efek tegangan permukaan ($We$) tidak merusak data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika kedalaman air model $y_m < 2$ cm, gaya kapiler menaikkan ketebalan permukaan</li>
    <li>Efek meniskus dan distorsi kecepatan gelombang sangat pendek</li>
    <li>Pedoman laboratorium: usahakan $y_m \ge 20\text{--}30$ mm dan $Re_m$ tetap turbulen</li>
    <li>Kapan penggunaan surfaktan kecil boleh dipertimbangkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun prototipe sungai dikendalikan murni oleh gravitasi ($Fr$), memperkecil model secara berlebihan akan membangkitkan gaya tegangan permukaan palsu ($We$ kecil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat aman gelombang gravitasi murni: panjang gelombang $\lambda \gg 2\pi \sqrt{\sigma / (\rho g)} \approx 1,7$ cm untuk air bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada air bersih, panjang gelombang kapiler-gravitasi kritis sekitar $1,7$ cm. Oleh karena itu, model bendungan harus memiliki kedalaman minimal sekitar $2\text{--}3$ cm agar riak kapiler tidak mendominasi. Latihan: mengapa model sungai skala $1:1000$ tanpa distorsi vertikal sering gagal? Jawaban: kedalaman air model menjadi hanya beberapa milimeter sehingga dikuasai tegangan permukaan dan viskositas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan flume laboratorium lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 8. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkecil model saluran terbuka hingga kedalaman air $< 5$ mm.</p>
</details>
<details>
<summary><h3>E. Ringkasan lima bilangan inti ($Re, Fr, Ma, We, Eu$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.E: Menyajikan peta keputusan cepat untuk memilih bilangan mana yang dominan pada suatu masalah. Batas: Tidak mencakup bilangan magnetohidrodinamika (Hartmann).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan peta keputusan cepat untuk memilih bilangan mana yang dominan pada suatu masalah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya utama: viskositas ($Re$), gravitasi ($Fr$), kompresibilitas ($Ma$), tegangan permukaan ($We$), tekanan ($Eu$)</li>
    <li>Tabel ambang kapan setiap bilangan boleh diabaikan</li>
    <li>Contoh gabungan multi-bilangan (misal kapal selam dekat permukaan: $Re + Fr$)</li>
    <li>Aturan praktis: periksa seluruh batas fisik sebelum membuang satu bilangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampir seluruh masalah rekayasa mekanika fluida dapat diidentifikasi dalam hitungan detik dengan menanyakan gaya lawan mana yang paling bersaing dengan gaya inersia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Semuanya berakar dari gaya inersia $\rho V^2 L^2$ dibagi satu gaya fisis pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jet air keluar ke udara ($d = 1$ mm, $V = 20$ m/s), cek $We = 5495$, $Re = 20000$, $Ma = 0,013$ (abaikan kompresibilitas!). Latihan: pada aliran udara melewati mobil $30$ m/s, bilangan mana yang paling menentukan? Jawaban: $Re$ (karena tidak ada permukaan bebas, $Ma = 0,087 < 0,3$, dan tidak ada tetesan antarmuka).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bilangan magnetohidrodinamika (Hartmann).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 5-8 sebelum masuk bilangan tambahan Bab 9. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung semua 5 bilangan secara rutin tanpa mengecek apakah antarmuka gas-cair atau kompresibilitas benar-benar ada.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Bilangan Tak Berdimensi Tambahan dan Tabel Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mencakup 5 subbab (A s.d. E) dengan fokus pada Bilangan Tak Berdimensi Tambahan dan Tabel Keputusan: Mempelajari parameter frekuensi tak berdimensi untuk getaran akibat fluida dan mesin bolak-balik hingga Menyusun alur kerja terstruktur sebelum memulai eksperimen atau simulasi skala model.</p>
<details>
<summary><h3>A. Bilangan Strouhal ($St$): aliran tak tunak dan periodik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.A: Mempelajari parameter frekuensi tak berdimensi untuk getaran akibat fluida dan mesin bolak-balik. Batas: Tidak membahas teori elastisitas vortex-induced vibration (VIV) penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mempelajari parameter frekuensi tak berdimensi untuk getaran akibat fluida dan mesin bolak-balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $St = f L / V$ (atau $\omega L / V$)</li>
    <li>Contoh utama: vortex shedding Von Kármán ($St \approx 0,2$)</li>
    <li>Contoh kedua: aliran pulsatil jantung (bilangan Womersley pengantar)</li>
    <li>Cara memeriksa apakah aliran boleh dianggap kuasi-tunak ($St \ll 1$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Strouhal menentukan apakah percepatan lokal ($\partial V / \partial t$) sebanding dengan percepatan konvektif ($V \partial V / \partial x$) pada aliran yang berubah terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$St = \frac{f L}{V}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cerobong asap pabrik berdiameter $D = 2$ m terkena angin $V = 15$ m/s. Dengan $St = 0,20$, frekuensi pelepasan vorteks adalah $f = 0,20(15)/2 = 1,5$ Hz. Latihan: jika frekuensi alami struktur cerobong adalah $1,5$ Hz, apa risikonya? Jawaban: terjadi resonansi penguncian (lock-in) yang dapat merusak cerobong.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori elastisitas vortex-induced vibration (VIV) penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Studi 5 Bab 4.E. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan $St$ saat mendesain menara atau jembatan bentang panjang.</p>
</details>
<details>
<summary><h3>B. Bilangan Prandtl ($Pr$) dan pengantar konveksi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.B: Memperkenalkan rasio difusivitas momentum terhadap difusivitas termal dalam aliran berpanas. Batas: Tidak membahas korelasi empiris Nusselt penuh (rumpun Perpindahan Kalor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan rasio difusivitas momentum terhadap difusivitas termal dalam aliran berpanas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $Pr = \nu / \alpha = \mu c_p / k$</li>
    <li>Perbandingan ketebalan lapisan batas kecepatan vs termal ($\delta / \delta_T \sim Pr^{1/3}$)</li>
    <li>Nilai tipikal: logam cair ($Pr \ll 1$), udara ($Pr \approx 0,71$), air ($Pr \approx 7$), oli ($Pr \gg 1$)</li>
    <li>Alasan $Pr$ murni sifat fluida (tidak bergantung pada $V$ maupun $L$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Prandtl menghubungkan dunia mekanika fluida dan perpindahan kalor dengan membandingkan seberapa cepat momentum vs panas menyebar di dalam suatu fluida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Pr = \frac{\mu c_p}{k} = \frac{\nu}{\alpha}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk udara pada suhu ruang ($\nu = 1,5 \times 10^{-5}\,\text{m}^2/\text{s}, \alpha = 2,1 \times 10^{-5}\,\text{m}^2/\text{s}$), $Pr = 1,5/2,1 \approx 0,71$. Latihan: pada minyak goreng dengan $Pr \approx 500$, mana yang lebih tebal: lapisan batas kecepatan atau termal? Jawaban: lapisan batas kecepatan jauh lebih tebal karena momentum berdifusi jauh lebih cepat daripada panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi empiris Nusselt penuh (rumpun Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perluasan dimensi $[\Theta]$ Bab 2.D. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan Prandtl berubah ketika kecepatan pompa diperbesar.</p>
</details>
<details>
<summary><h3>C. Bilangan Knudsen ($Kn$): batas hipotesis kontinum</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.C: Menentukan kapan fluida tidak lagi boleh dimodelkan sebagai kontinum dan harus beralih ke dinamika gas jarang. Batas: Tidak membahas persamaan Boltzmann maupun simulasi DSMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan fluida tidak lagi boleh dimodelkan sebagai kontinum dan harus beralih ke dinamika gas jarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $Kn = \lambda / L$ (lintasan bebas rata-rata molekul dibagi panjang karakteristik)</li>
    <li>Rezim kontinum ($Kn < 0,01$): persamaan Navier-Stokes standar sah</li>
    <li>Rezim slip flow ($0,01 < Kn < 0,1$): butuh kondisi batas slip kecepatan</li>
    <li>Aplikasi modern: saluran mikrofluida (MEMS) dan atmosfer atas (satelit LEO)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di permukaan bumi dan pipa standar, jarak antar molekul sangat kecil dibanding dimensi alat; namun pada saluran mikrometer atau ruang angkasa, hipotesis kontinum dapat runtuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Kn = \frac{\lambda}{L} \propto \frac{Ma}{Re}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara pada tekanan atmosfer memiliki $\lambda \approx 68$ nm. Jika mengalir melewati saluran mikro $L = 1\,\mu\text{m} = 1000$ nm, maka $Kn = 68/1000 = 0,068$ (sudah masuk rezim slip flow!). Latihan: pada pipa rumah $D = 1$ cm ($10^7$ nm), apakah hipotesis kontinum aman? Jawaban: ya, $Kn \approx 6,8 \times 10^{-6} \ll 0,01$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Boltzmann maupun simulasi DSMC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keabsahan batas model mekanika fluida. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kondisi batas no-slip baku pada aliran gas tekanan sangat rendah.</p>
</details>
<details>
<summary><h3>D. Bilangan Ohnesorge ($Oh$) dan Capillary ($Ca$) pada fluida mikro</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.D: Menggabungkan $We$ dan $Re$ untuk menilai pengaruh viskositas dan tegangan permukaan sekaligus. Batas: Tidak membahas dinamika pemisahan filamen viskoelastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan $We$ dan $Re$ untuk menilai pengaruh viskositas dan tegangan permukaan sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $Oh = \mu / \sqrt{\rho \sigma L} = \sqrt{We}/Re$</li>
    <li>Keunggulan: $Oh$ tidak bergantung pada kecepatan aliran $V$</li>
    <li>Definisi $Ca = \mu V / \sigma = We / Re$</li>
    <li>Aplikasi: inkjet droplet stability dan pergerakan fluida di pori batuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proses pencetakan tetesan atau aliran media berpori lambat, gaya inersia kecil sehingga rasio langsung viskositas terhadap tegangan permukaan ($Ca$ dan $Oh$) jauh lebih informatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Oh = \frac{\sqrt{We}}{Re}$; $Ca = \frac{We}{Re} = \frac{\mu V}{\sigma}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air dengan $L = 1$ mm memiliki $Oh = 10^{-3} / \sqrt{998 \cdot 0,0728 \cdot 0,001} \approx 0,0037$ (sangat encer dibanding gaya kapiler). Latihan: jika tetesan gliserin ($\mu = 1\,\text{Pa}\cdot\text{s}$) berukuran sama, apa nilai $Oh$? Jawaban: naik sekitar 1000 kali ($Oh \approx 3,7$), sehingga tetesan sangat lambat terpecah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika pemisahan filamen viskoelastis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bilangan Weber Bab 8.A. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $Oh$ berubah bila kecepatan semprotan dinaikkan.</p>
</details>
<details>
<summary><h3>E. Daftar periksa pemilihan bilangan dominan berbasis skenario</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.E: Menyusun alur kerja terstruktur sebelum memulai eksperimen atau simulasi skala model. Batas: Tidak membahas pemilihan model turbulensi RANS/LES (Buku 12).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun alur kerja terstruktur sebelum memulai eksperimen atau simulasi skala model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: ada permukaan bebas/gelombang? Cek $Fr$ (dan $We$ jika dangkal)</li>
    <li>Pertanyaan 2: fluida gas dan $V > 0,3 c$? Cek $Ma$</li>
    <li>Pertanyaan 3: aliran tak tunak/periodik? Cek $St$</li>
    <li>Pertanyaan 4: skala mikro/tekanan sangat rendah? Cek $Kn$ dan $Oh$/$Ca$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta pertanyaan berurutan menjamin tidak ada gaya fisika penting yang terlewat sekaligus menghindari pengujian variabel berlebih yang mahal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai selalu dengan $Re$ dan $Eu$; lalu tambahkan $Fr, Ma, We, St, Pr, Kn$ sesuai jawaban Ya pada daftar periksa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aliran air dalam katup tertutup berdiameter $10$ cm, jawaban Ya hanya untuk $Re$ dan $Eu$ (plus $\sigma_c$ bila tekanan turun dekat $p_v$). Latihan: pada pengujian sayap drone kecil $V = 15$ m/s, perlu cek $Fr$ atau $Ma$? Jawaban: tidak ($Ma \approx 0,044$, tidak ada permukaan bebas); fokus pada $Re$ dan $C_L/C_D$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan model turbulensi RANS/LES (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian bilangan (Bab 5-9) sebelum masuk ke hukum kesamaan (Bab 10-13). Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyamakan seluruh 10 bilangan tak berdimensi pada satu model laboratorium.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Hukum Kesamaan: Geometrik, Kinematik, dan Dinamik</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mencakup 5 subbab (A s.d. E) dengan fokus pada Hukum Kesamaan: Geometrik, Kinematik, dan Dinamik: Merumuskan syarat proporsi bentuk, sudut, dan kekasaran permukaan antara model dan prototipe hingga Melatih konversi penuh gaya, momen, dan daya dari hasil uji model ke ukuran penuh.</p>
<details>
<summary><h3>A. Kesamaan geometrik (geometric similitude)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.A: Merumuskan syarat proporsi bentuk, sudut, dan kekasaran permukaan antara model dan prototipe. Batas: Tidak membahas model terdistorsi sungai lebar secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan syarat proporsi bentuk, sudut, dan kekasaran permukaan antara model dan prototipe.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh rasio panjang homolog harus sama: $L_m/L_p = D_m/D_p = H_m/H_p = \lambda_L$</li>
    <li>Seluruh sudut geometri model dan prototipe harus identik</li>
    <li>Persyaratan kekasaran permukaan: $\varepsilon_m / D_m = \varepsilon_p / D_p$</li>
    <li>Dampak distorsi bentuk kecil (misal ketebalan baut atau antena)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan geometrik adalah prasyarat paling dasar: model harus tampak seperti versi diperkecil (atau diperbesar) yang sempurna dari prototipe tanpa mengubah rasio panjang maupun kekasaran relatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{x_m}{x_p} = \frac{y_m}{y_p} = \frac{z_m}{z_p} = \frac{\varepsilon_m}{\varepsilon_p} = \lambda_L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa prototipe $D_p = 1,0$ m memiliki kekasaran $\varepsilon_p = 0,2$ mm ($\varepsilon/D = 0,0002$). Jika model pipa berdiameter $D_m = 0,1$ m, maka kekasaran model wajib $\varepsilon_m = 0,02$ mm (sepuluh kali lebih halus!). Latihan: apakah model skala $1:10$ boleh dicetak dengan permukaan sama kasarnya seperti baja asli? Jawaban: tidak, kekasaran relatifnya menjadi 10 kali terlalu besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model terdistorsi sungai lebar secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi wajib sebelum Bab 10.B dan 10.C. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penskalaan kekasaran permukaan $\varepsilon$ saat membuat model 3D printing.</p>
</details>
<details>
<summary><h3>B. Kesamaan kinematik (kinematic similitude)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.B: Memastikan pola garis arus (streamlines) dan rasio kecepatan di seluruh titik sepadan tetap sama. Batas: Tidak membahas visualisasi PIV (Particle Image Velocimetry) laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan pola garis arus (streamlines) dan rasio kecepatan di seluruh titik sepadan tetap sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kecepatan di titik homolog seragam: $V_{1m}/V_{1p} = V_{2m}/V_{2p} = \lambda_V$</li>
    <li>Bentuk geometrik garis arus (streamlines) identik</li>
    <li>Titik separasi dan panjang wake terpetakan menurut rasio $\lambda_L$</li>
    <li>Konsekuensi: rasio percepatan dan waktu ikut konstan di seluruh medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan kinematik berarti jika kita memotret pola asap pada model dan memperbesar fotonya dengan faktor $1/\lambda_L$, garis arus kedua aliran akan bertumpuk sempurna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{V_m}{V_p} = \lambda_V$; $\frac{t_m}{t_p} = \frac{\lambda_L}{\lambda_V}$; $\frac{a_m}{a_p} = \frac{\lambda_V^2}{\lambda_L}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika model skala $1:5$ diuji dengan rasio kecepatan $\lambda_V = 2$, maka rasio waktu adalah $\lambda_t = 0,2 / 2 = 0,1$ (kejadian di model berlangsung 10 kali lebih cepat dari aslinya). Latihan: berapa rasio percepatan $a_m/a_p$ pada kasus tersebut? Jawaban: $2^2 / 0,2 = 20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi PIV (Particle Image Velocimetry) laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10.A dengan Bab 10.C. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kesamaan geometrik otomatis menjamin kesamaan pola garis arus.</p>
</details>
<details>
<summary><h3>C. Kesamaan dinamik (dynamic similitude)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.C: Menjamin rasio seluruh gaya fluida (inersia, viskos, gravitasi, tekanan, kompresi) sama persis. Batas: Tidak membahas koreksi interferensi penyangga model (sting tare).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin rasio seluruh gaya fluida (inersia, viskos, gravitasi, tekanan, kompresi) sama persis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat utama: kesamaan semua bilangan tak berdimensi relevan ($\Pi_{i,m} = \Pi_{i,p}$)</li>
    <li>Implikasi gaya: $F_{\text{inersia},m}/F_{\text{inersia},p} = F_{\text{viskos},m}/F_{\text{viskos},p} = \lambda_F$</li>
    <li>Dari $\Pi_{\text{keluaran},m} = \Pi_{\text{keluaran},p}$, besaran prototipe diprediksi</li>
    <li>Menurunkan rasio gaya: $F_p = F_m (\rho_p/\rho_m)(V_p/V_m)^2(L_p/L_m)^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan dinamik adalah tingkat kesamaan tertinggi; bila tercapai bersama kesamaan geometrik, maka koefisien gaya ($C_D, C_L, C_p, Eu$) yang diukur pada model berlaku tepat sama untuk prototipe.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{F_p}{F_m} = \frac{\rho_p V_p^2 L_p^2}{\rho_m V_m^2 L_m^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya hambat model diukur $F_m = 4,0$ N pada fluida sama dengan $V_p/V_m = 0,5$ dan $L_p/L_m = 10$. Maka gaya prototipe adalah $F_p = 4,0 \times (1) \times (0,5)^2 \times 10^2 = 100$ N. Latihan: bagaimana jika fluida model memiliki rapat massa 2 kali lebih kecil? Jawaban: $F_p$ menjadi 2 kali lebih besar ($200$ N).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi interferensi penyangga model (sting tare).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan penuh pada Bab 11-13. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan gaya model dengan rasio panjang $\lambda_L^{-1}$ saja tanpa menguadratkan kecepatan dan panjang.</p>
</details>
<details>
<summary><h3>D. Kesamaan tak lengkap (incomplete similarity) dan strategi praktis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.D: Mengelola situasi dunia nyata ketika dua atau lebih bilangan tak berdimensi saling bertentangan. Batas: Tidak membahas koreksi efek blokase terowongan angin secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelola situasi dunia nyata ketika dua atau lebih bilangan tak berdimensi saling bertentangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kesamaan lengkap sering mustahil di satu laboratorium</li>
    <li>Strategi 1: samakan bilangan paling dominan (misal $Fr$ untuk kapal, $Re$ untuk pipa)</li>
    <li>Strategi 2: manfaatkan daerah independen-Reynolds</li>
    <li>Strategi 3: gabungkan eksperimen parsial dengan koreksi empiris atau CFD</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Insinyur yang baik tidak menyerah ketika syarat kesamaan sempurna gagal dipenuhi; sebaliknya, mereka mengisolasi efek sekunder dan memperbaikinya lewat koreksi terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan dekomposisi Froude (kapal): $C_{T,p} = C_{W,m}(Fr) + C_{F,p}(Re_p)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji kapal, $Fr$ disamakan persis sehingga koefisien hambatan gelombang ($C_W$) model sama dengan prototipe, lalu koefisien gesek kulit ($C_F$) dihitung ulang memakai rumus pelat datar pada $Re_p$ asli. Latihan: mengapa pendekatan dekomposisi ini jauh lebih akurat daripada sekadar mengalikan gaya total? Jawaban: karena hambatan gelombang dan gesekan memiliki hukum penskalaan yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi efek blokase terowongan angin secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan solusi nyata dari konflik Bab 6.D. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim hasil uji model tanpa menyebut bilangan mana yang tidak terpenuhi.</p>
</details>
<details>
<summary><h3>E. Contoh perhitungan prediksi daya dan torsi dari data model</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.E: Melatih konversi penuh gaya, momen, dan daya dari hasil uji model ke ukuran penuh. Batas: Tidak membahas efisiensi mekanis generator listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih konversi penuh gaya, momen, dan daya dari hasil uji model ke ukuran penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prediksi momen/torsi: $T_p = T_m (\rho_p/\rho_m)(V_p/V_m)^2(L_p/L_m)^3$</li>
    <li>Prediksi daya: $P_p = P_m (\rho_p/\rho_m)(V_p/V_m)^3(L_p/L_m)^2$</li>
    <li>Pemeriksaan dimensi akhir setiap persamaan konversi</li>
    <li>Verifikasi ketidakpastian hasil perkalian skala besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan kecil pada pengukuran gaya model ($\pm 0,1$ N) akan berlipat ratusan atau ribuan kali ketika dikalikan faktor skala panjang dan kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{T_p}{T_m} = \frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^2\left(\frac{L_p}{L_m}\right)^3$; $\frac{P_p}{P_m} = \frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^3\left(\frac{L_p}{L_m}\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model turbin angin berskala $1:10$ ($L_p/L_m = 10$) diuji pada $V_m = V_p = 8$ m/s (udara sama) dan menghasilkan daya $P_m = 50$ W. Prediksi daya prototipe adalah $P_p = 50 \times 1 \times 1^3 \times 10^2 = 5.000$ W ($5$ kW). Latihan: hitung rasio torsi $T_p/T_m$ pada kondisi yang sama! Jawaban: $10^3 = 1000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efisiensi mekanis generator listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan penskalaan sebelum masuk ke Bab 11-12. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pangkat skala daya yang sama dengan skala gaya.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Skala Pengujian Aerodinamika (Terowongan Angin)</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mencakup 5 subbab (A s.d. E) dengan fokus pada Skala Pengujian Aerodinamika (Terowongan Angin): Mengenali komponen utama ruang uji serta batas kecepatan, ukuran model, dan efek blokase hingga Memverifikasi keandalan data sebelum dipakai dalam keputusan desain akhir.</p>
<details>
<summary><h3>A. Arsitektur dan batas operasi terowongan angin subsonik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.A: Mengenali komponen utama ruang uji serta batas kecepatan, ukuran model, dan efek blokase. Batas: Tidak membahas koreksi dinding Maskell secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali komponen utama ruang uji serta batas kecepatan, ukuran model, dan efek blokase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi sirkuit terbuka vs sirkuit tertutup</li>
    <li>Peran honeycomb, layar peredam turbulensi, dan nosel kontraksi</li>
    <li>Rasio blokase (blockage ratio): luas proyeksi model dibagi luas ruang uji $< 5\text{--}7\%$</li>
    <li>Keterbatasan dimensi ruang uji terhadap skala model mobil dan pesawat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terowongan angin menghasilkan aliran udara seragam berkecepatan terkendali sehingga gaya hambat dan angkat pada model dapat diukur dengan neraca gaya akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio blokase: $B = A_{\text{model}} / A_{\text{ruang uji}} \le 0,05$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruang uji $1,0\,\text{m} \times 1,0\,\text{m}$ ($A = 1,0\,\text{m}^2$), luas depan maksimum model yang disarankan adalah $0,05\,\text{m}^2$. Jika luas depan mobil nyata $2,2\,\text{m}^2$, skala model paling besar sekitar $\lambda_L = \sqrt{0,05/2,2} \approx 0,15$ (skala $1:7$). Latihan: mengapa blokase terlalu besar mendistorsi hasil $C_D$? Jawaban: udara terperas di celah dinding sehingga kecepatan lokal dan gaya hambat terukur terlalu tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi dinding Maskell secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kesamaan Reynolds Bab 5.D. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang model besar yang mengisi $25\%$ penampang ruang uji tanpa koreksi blokase.</p>
</details>
<details>
<summary><h3>B. Menyamakan Reynolds dengan menaikkan tekanan atau mengganti fluida</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.B: Mengevaluasi alternatif fisik untuk mencapai $Re_m = Re_p$ tanpa memicu $Ma > 0,3$. Batas: Tidak membahas desain bejana tekan terowongan angin kriogenik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi alternatif fisik untuk mencapai $Re_m = Re_p$ tanpa memicu $Ma > 0,3$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaikkan tekanan udara 10 atm memperbesar $\rho$ 10 kali ($\mu$ hampir tetap)</li>
    <li>Menggunakan fluida air ($\nu$ $15\times$ lebih kecil dari udara)</li>
    <li>Penggunaan nitrogen kriogenik pada terowongan angin pesawat komersial</li>
    <li>Kompromi biaya fasilitas vs ketelitian data $C_D$ dan $C_L$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena viskositas dinamik gas hampir tidak bergantung pada tekanan, memampatkan udara menjadi 5 atm menurunkan viskositas kinematik $\nu$ menjadi seperlima sehingga $Re$ naik 5 kali pada kecepatan $V$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Re = \frac{\rho V L}{\mu}$; pada $T$ konstan, $\rho \propto P \Rightarrow Re \propto P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model pesawat skala $1:5$ diuji pada $V_m = V_p$ di dalam terowongan angin bertekanan $P_m = 5$ atm. Karena $\rho_m/\rho_p = 5$ dan $L_m/L_p = 1/5$, nilai $Re_m = Re_p$ terpenuhi tepat tanpa menaikkan kecepatan maupun bilangan Mach! Latihan: mengapa air juga sering dipakai untuk uji model kapal selam atau mobil kecepatan rendah? Jawaban: karena $\nu_{\text{air}} \approx \nu_{\text{udara}}/15$, sehingga $V_m$ dapat sangat rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain bejana tekan terowongan angin kriogenik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan strategi Bab 5.D dan Bab 10.C. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan tekanan udara menaikkan viskositas dinamik $\mu$ sebanding lurus.</p>
</details>
<details>
<summary><h3>C. Mengukur koefisien hambatan ($C_D$), angkat ($C_L$), dan tekanan ($C_p$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.C: Mengubah data mentah neraca gaya dan manometer menjadi parameter tak berdimensi universal. Batas: Tidak membahas teknik tap tekanan permukaan berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah data mentah neraca gaya dan manometer menjadi parameter tak berdimensi universal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$C_D = F_D / (\frac{1}{2}\rho V^2 A)$ dan $C_L = F_L / (\frac{1}{2}\rho V^2 A)$</li>
    <li>Distribusi koefisien tekanan $C_p(x) = (p(x) - p_\infty) / (\frac{1}{2}\rho V^2)$</li>
    <li>Pengukuran tekanan dinamik $q = \frac{1}{2}\rho V^2$ dengan tabung Pitot-statis</li>
    <li>Koreksi kepadatan udara berdasarkan suhu ruang dan tekanan barometer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan hasil uji dalam bentuk $C_D, C_L,$ dan $C_p$ memastikan data laboratorium dapat langsung dibandingkan dengan hasil CFD, literatur, maupun uji jalan raya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$q = \frac{1}{2}\rho V^2$; $C_D = F_D / (q A)$; $C_L = F_L / (q A)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kecepatan udara $V = 25$ m/s ($\rho = 1,2\,\text{kg/m}^3$), tekanan dinamik adalah $q = 0,5(1,2)(625) = 375$ Pa. Jika model mobil ($A_m = 0,04\,\text{m}^2$) menerima gaya hambat $F_{D,m} = 4,5$ N, maka $C_D = 4,5/(375 \times 0,04) = 0,30$. Latihan: prediksi gaya hambat mobil asli ($A_p = 2,0\,\text{m}^2$) pada $V_p = 30$ m/s! Jawaban: $F_{D,p} = 0,30 \times 0,5(1,2)(900)(2,0) = 324$ N.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik tap tekanan permukaan berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan $Eu$ dan $C_p$ Bab 8.B. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui rapat massa $\rho$ udara pada ruang uji yang bersuhu tinggi ($35\,^\circ$C vs $20\,^\circ$C).</p>
</details>
<details>
<summary><h3>D. Simulasi lapisan batas tanah (moving ground) pada model kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.D: Menjelaskan kesalahan kesamaan kinematik bila lantai terowongan angin diam pada uji mobil. Batas: Tidak membahas aerodinamika aktif sayap mobil balap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kesalahan kesamaan kinematik bila lantai terowongan angin diam pada uji mobil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada jalan nyata, lantai bergerak relatif terhadap mobil dengan kecepatan $V$</li>
    <li>Pada lantai diam, terbentuk lapisan batas buatan yang mengganggu aliran kolong mobil</li>
    <li>Penggunaan sabuk bergerak (rolling road) dan roda berputar</li>
    <li>Efek pada koefisien downforce mobil balap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kendaraan yang jarak kolongnya dekat dengan tanah, kesamaan geometrik saja tidak cukup; kondisi batas kecepatan pada permukaan jalan juga wajib ditiru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat batas benar: $u_{\text{lantai}} = V_{\infty}$ (bergerak searah aliran udara).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model mobil balap Formula berskala $1:2$, celah diffuser belakang ke aspal hanya beberapa sentimeter. Jika diuji di atas lantai diam, lapisan batas tebal menghambat udara kolong sehingga pengukuran downforce meleset jauh. Latihan: mengapa masalah lantai diam tidak penting untuk model pesawat terbang pada ketinggian jelajah? Jawaban: pesawat jauh dari permukaan tanah sehingga tidak ada interaksi lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aerodinamika aktif sayap mobil balap.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesamaan kinematik Bab 10.B. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji model mobil jarak kolong rendah di atas pelat diam tanpa memperhitungkan lapisan batas lantai.</p>
</details>
<details>
<summary><h3>E. Daftar periksa validasi hasil terowongan angin terhadap prototipe</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.E: Memverifikasi keandalan data sebelum dipakai dalam keputusan desain akhir. Batas: Tidak membahas analisis ketidakpastian instrumen ISO GUM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keandalan data sebelum dipakai dalam keputusan desain akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa rasio blokase $B < 5\text{--}7\%$</li>
    <li>Periksa apakah $Re_m$ berada di atas ambang turbulen atau daerah independen</li>
    <li>Periksa $Ma_m < 0,3$ untuk pengujian tak kompresibel</li>
    <li>Lakukan uji pengulangan (repeatability) di minimal 3 tingkat kecepatan $V_m$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji pengulangan pada beberapa kecepatan membuktikan apakah nilai $C_D$ benar-benar sudah datar (independen $Re$) atau masih berubah drastis akibat transisi laminar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji validitas: ukur $C_D$ pada $0,6 V_{\max}, 0,8 V_{\max},$ dan $V_{\max}$; variasi $< 2\%$ menandakan data stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada $V_m = 10$ m/s diperoleh $C_D = 0,48$, pada $20$ m/s menjadi $0,36$, dan pada $30$ m/s menjadi $0,31$, artinya aliran masih dalam daerah transisi dan hasil belum aman diekstrapolasi! Latihan: apa yang harus dilakukan? Jawaban: naikkan kecepatan uji, naikkan tekanan udara, atau gunakan trip wire untuk memicu transisi turbulen terkendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ketidakpastian instrumen ISO GUM.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan terhadap skala hidraulik Bab 12. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil satu titik pengukuran kecepatan saja lalu langsung mengalikan gaya ke skala penuh.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Skala Pengujian Hidraulik dan Saluran Terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mencakup 5 subbab (A s.d. E) dengan fokus pada Skala Pengujian Hidraulik dan Saluran Terbuka: Menentukan skala debit, kedalaman, kecepatan, dan waktu untuk model fisik bendungan hingga Menyediakan acuan cepat seluruh faktor skala ($V, t, Q, F, T, P$) dalam satu tabel ringkas.</p>
<details>
<summary><h3>A. Pemodelan pelimpah bendungan dan bangunan air berbasis Froude</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.A: Menentukan skala debit, kedalaman, kecepatan, dan waktu untuk model fisik bendungan. Batas: Tidak membahas perencanaan struktur beton bendungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan skala debit, kedalaman, kecepatan, dan waktu untuk model fisik bendungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi gaya gravitasi pada aliran meluap di atas mercu pelimpah</li>
    <li>Rumus debit pelimpah tak berdimensi: $Q / (B g^{1/2} H^{3/2}) = C_d$</li>
    <li>Konversi $Q_p = Q_m (L_p/L_m)^{5/2}$ dan $V_p = V_m (L_p/L_m)^{1/2}$</li>
    <li>Pemilihan skala tipikal laboratorium ($1:20$ hingga $1:60$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena biaya konstruksi bendungan sangat besar dan kegagalan hidraulik berisiko bencana, model fisik berbasis kesamaan Froude menjadi standar wajib sebelum pembangunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\lambda_Q = \lambda_L^{5/2}$; $\lambda_V = \lambda_L^{1/2}$; $\lambda_t = \lambda_L^{1/2}$; $\lambda_F = \lambda_L^3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model pelimpah skala $1:25$ ($\lambda_L = 1/25$) mengalirkan debit $Q_m = 0,064\,\text{m}^3/\text{s}$. Debit prototipe yang diwakili adalah $Q_p = 0,064 \times 25^{2,5} = 0,064 \times 3125 = 200\,\text{m}^3/\text{s}$. Latihan: jika kedalaman air di kaki pelimpah model $0,12$ m, berapa kedalaman aslinya? Jawaban: $0,12 \times 25 = 3,0$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan struktur beton bendungan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 6.C. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka rasio panjang $25$ secara terbalik ($25^{-2,5}$) saat menghitung debit prototipe.</p>
</details>
<details>
<summary><h3>B. Model sungai terdistorsi (distorted scale model)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.B: Memahami alasan penggunaan skala vertikal lebih besar daripada skala horizontal pada sungai lebar dan dangkal. Batas: Tidak membahas pemodelan sedimen bergerak (movable-bed models).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alasan penggunaan skala vertikal lebih besar daripada skala horizontal pada sungai lebar dan dangkal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah skala seragam: sungai lebar $1$ km dan dalam $5$ m pada skala $1:500$ hanya berkedalaman $1$ cm!</li>
    <li>Efek tegangan permukaan dan aliran laminar palsu bila kedalaman model terlalu kecil</li>
    <li>Definisi skala horizontal $\lambda_H = L_m/L_p$ dan vertikal $\lambda_V = y_m/y_p$ ($\lambda_V > \lambda_H$)</li>
    <li>Konsekuensi pada debit: $Q_m/Q_p = \lambda_H \lambda_V^{3/2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model sungai atau muara sangat luas, memperbesar skala vertikal (misal horizontal $1:500$, vertikal $1:50$) menjaga agar air tetap cukup dalam untuk bersifat turbulen dan bebas gangguan kapiler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_m/V_p = \lambda_V^{1/2}$; $Q_m/Q_p = (\lambda_H \lambda_V) \lambda_V^{1/2} = \lambda_H \lambda_V^{3/2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model muara memakai skala horizontal $1:400$ ($\lambda_H = 1/400$) dan vertikal $1:25$ ($\lambda_V = 1/25$). Rasio debit adalah $Q_m/Q_p = (1/400)(1/25)^{1,5} = (1/400)(1/125) = 1/50.000$. Latihan: mengapa distorsi ini mengubah kemiringan dinding tepi sungai? Jawaban: lereng menjadi $400/25 = 16$ kali lebih curam, sehingga efek 3D lokal seperti pusaran pilar jembatan kurang akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan sedimen bergerak (movable-bed models).</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi batas tegangan permukaan Bab 8.D. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan skala horizontal $\lambda_H^{5/2}$ pada rumus debit model terdistorsi.</p>
</details>
<details>
<summary><h3>C. Pemodelan tangki tarik kapal (metode Froude + koreksi ITTC)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.C: Menghitung hambatan total kapal ukuran penuh dari data uji model tangki tarik. Batas: Tidak membahas faktor bentuk (form factor $1+k$) atau rugi kekasaran kapal tua secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hambatan total kapal ukuran penuh dari data uji model tangki tarik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan hambatan total: $C_T = C_W(Fr) + C_F(Re)$</li>
    <li>Pengukuran gaya total model $F_{T,m}$ pada kecepatan Froude sepadan</li>
    <li>Pengurangan hambatan gesek model $C_{F,m}$ untuk memperoleh $C_{W,m}$</li>
    <li>Penambahan kembali hambatan gesek prototipe $C_{F,p}$ pada $Re_p$ asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode dekomposisi Froude memungkinkan insinyur perkapalan memprediksi kebutuhan daya mesin kapal sepanjang 200 meter hanya dari model sepanjang 4 meter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$C_{W,p} = C_{W,m} = C_{T,m} - C_{F,m}$; $C_{T,p} = C_{W,p} + C_{F,p}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah model kapal menghasilkan $C_{T,m} = 4,5 \times 10^{-3}$ dan perhitungan pelat datar memberi $C_{F,m} = 3,0 \times 10^{-3}$. Maka koefisien hambatan gelombang adalah $C_W = 1,5 \times 10^{-3}$. Pada skala prototipe, $C_{F,p} = 1,6 \times 10^{-3}$, sehingga $C_{T,p} = 1,5 \times 10^{-3} + 1,6 \times 10^{-3} = 3,1 \times 10^{-3}$. Latihan: mengapa $C_{F,p}$ lebih kecil dari $C_{F,m}$? Jawaban: karena $Re_p$ jauh lebih besar sehingga koefisien gesek kulit mengecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas faktor bentuk (form factor $1+k$) atau rugi kekasaran kapal tua secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan solusi kesamaan tak lengkap Bab 10.D. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan gaya hambat total model langsung dengan $\lambda_L^{-3}$ tanpa mengoreksi perbedaan $C_F$.</p>
</details>
<details>
<summary><h3>D. Menentukan gaya gelombang pada struktur lepas pantai</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.D: Menggabungkan kesamaan Froude dan bilangan Keulegan-Carpenter (pengantar) untuk tiang pancang laut. Batas: Tidak membahas desain fondasi tiang pancang geoteknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan kesamaan Froude dan bilangan Keulegan-Carpenter (pengantar) untuk tiang pancang laut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya gelombang: inersia (percepatan fluida) vs drag (kecepatan fluida)</li>
    <li>Menjaga kesamaan periode gelombang $T_m/T_p = \lambda_L^{1/2}$</li>
    <li>Penggunaan persamaan Morison secara konseptual</li>
    <li>Skala gaya gelombang total: $F_p/F_m = (\rho_p/\rho_m)\lambda_L^{-3}$ (untuk air laut vs air tawar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena laboratorium biasanya menggunakan air tawar ($\rho_m = 1000\,\text{kg/m}^3$) sedangkan prototipe berada di laut ($\rho_p = 1025\,\text{kg/m}^3$), koreksi rasio densitas $1,025$ wajib disertakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{F_p}{F_m} = \frac{1025}{1000} \left(\frac{L_p}{L_m}\right)^3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model anjungan skala $1:40$ diuji dengan air tawar dan menerima gaya puncak gelombang $F_m = 2,0$ N. Prediksi gaya pada anjungan di laut adalah $F_p = 2,0 \times 1,025 \times 40^3 = 131.200$ N ($131,2$ kN). Latihan: jika gelombang laut berperiode $8$ s, berapa periode gelombang di model? Jawaban: $T_m = 8 / \sqrt{40} \approx 1,26$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain fondasi tiang pancang geoteknik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi Froude Bab 6.C. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $1,025$ perbedaan densitas antara air laut dan air tawar.</p>
</details>
<details>
<summary><h3>E. Ringkasan tabel skala perbandingan Reynolds vs Froude vs Mach</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.E: Menyediakan acuan cepat seluruh faktor skala ($V, t, Q, F, T, P$) dalam satu tabel ringkas. Batas: Tidak mencakup kesamaan perpindahan kalor bebas (Grashof/Rayleigh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan acuan cepat seluruh faktor skala ($V, t, Q, F, T, P$) dalam satu tabel ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan Reynolds ($\lambda_\rho = \lambda_\mu = 1$): $\lambda_V = \lambda_L^{-1}$, $\lambda_F = 1$</li>
    <li>Kesamaan Froude ($\lambda_\rho = 1$): $\lambda_V = \lambda_L^{1/2}$, $\lambda_F = \lambda_L^3$</li>
    <li>Kesamaan Mach ($\lambda_T = 1$): $\lambda_V = 1$, $\lambda_F = \lambda_L^2$</li>
    <li>Peringatan: rumus di atas memakai definisi $\lambda_x = x_m/x_p$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fakta mengejutkan namun benar: pada kesamaan Reynolds dengan fluida yang sama, gaya pada model kecil justru <strong>sama besar</strong> dengan gaya pada prototipe ukuran penuh ($\lambda_F = 1$)!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kesamaan $Re$ (fluida sama): $F_m / F_p = (\rho V_m^2 L_m^2)/(\rho V_p^2 L_p^2) = (L_p/L_m)^2 (L_m/L_p)^2 = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah katup pipa skala $1:2$ diuji dengan air pada $Re$ sama sehingga $V_m = 2 V_p$. Gaya hidrodinamik pada piringan katup model bernilai tepat sama dengan prototipe! Latihan: mengapa daya pompa pada model $1:2$ tersebut malah 2 kali lebih besar dari aslinya? Jawaban: karena $P_m/P_p = (F_m V_m)/(F_p V_p) = 1 \times 2 = 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kesamaan perpindahan kalor bebas (Grashof/Rayleigh).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 10-12. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal rasio skala tanpa memeriksa apakah fluida dan suhu model sama dengan prototipe.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Analisis Skala dan Pemeriksaan Orde Besaran (Order of Magnitude)</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mencakup 5 subbab (A s.d. E) dengan fokus pada Analisis Skala dan Pemeriksaan Orde Besaran (Order of Magnitude): Menurunkan bilangan tak berdimensi langsung dari persamaan gerak (persamaan Navier-Stokes) hingga Menunjukkan mengapa normalisasi $p^{\ast} = p/(\rho V^2)$ gagal saat $Re \ll 1$.</p>
<details>
<summary><h3>A. Non-dimensionalisasi persamaan diferensial aliran fluida</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.A: Menurunkan bilangan tak berdimensi langsung dari persamaan gerak (persamaan Navier-Stokes). Batas: Tidak membahas solusi numerik PDE persamaan Navier-Stokes (Buku 12).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bilangan tak berdimensi langsung dari persamaan gerak (persamaan Navier-Stokes).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi variabel: $x^{\ast} = x/L$, $u^{\ast} = u/V$, $t^{\ast} = t V/L$, $p^{\ast} = p/(\rho V^2)$</li>
    <li>Substitusi ke persamaan momentum tak kompresibel</li>
    <li>Munculnya $1/Re$ di depan suku viskos $\nabla^{\ast 2}\mathbf{u}^{\ast}$</li>
    <li>Munculnya $1/Fr^2$ di depan suku gravitasi (bila dimasukkan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selain metode Buckingham Pi, menormalkan persamaan diferensial merupakan cara paling kuat dalam mekanika fluida teoretis karena langsung memperlihatkan suku mana yang boleh dicoret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{\partial \mathbf{u}^{\ast}}{\partial t^{\ast}} + (\mathbf{u}^{\ast} \cdot \nabla^{\ast})\mathbf{u}^{\ast} = -\nabla^{\ast} p^{\ast} + \frac{1}{Re}\nabla^{\ast 2}\mathbf{u}^{\ast}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $Re = 10^6$, maka koefisien di depan suku viskos adalah $10^{-6}$, sehingga di luar lapisan batas tipis suku viskos dapat diabaikan (persamaan Euler!). Latihan: jika $Re = 0,01$, suku mana yang dominan? Jawaban: suku viskos dan tekanan (aliran Stokes).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi numerik PDE persamaan Navier-Stokes (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teorema Buckingham Pi Bab 3. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus suku viskos di dekat dinding padat tempat gradien kecepatan sangat besar ($\nabla^{\ast 2} u^{\ast} \sim Re$).</p>
</details>
<details>
<summary><h3>B. Penjelasan paradoks D'Alembert lewat skala lapisan batas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.B: Mengapa penyederhanaan $1/Re \rightarrow 0$ gagal memprediksi gaya hambat di dekat dinding. Batas: Tidak membahas lapisan batas turbulen penuh (materi utama Buku 09).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengapa penyederhanaan $1/Re \rightarrow 0$ gagal memprediksi gaya hambat di dekat dinding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di dekat permukaan, skala ketebalan berubah dari $L$ menjadi $\delta \ll L$</li>
    <li>Ubah skala normal dinding: $y^{\ast} = y / \delta$</li>
    <li>Keseimbangan inersia dan viskos menuntut $\delta / L \sim 1 / \sqrt{Re}$</li>
    <li>Kaitan langsung ke tebal lapisan batas Blasius $\delta \approx 5 x / \sqrt{Re_x}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis skala membuktikan mengapa bahkan fluida berviskositas sangat kecil seperti udara tetap menciptakan gaya hambat besar melalui lapisan batas tipis di permukaan benda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skala lapisan batas laminar: $\frac{\delta}{L} \sim \frac{1}{\sqrt{Re_L}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara mengalir $V = 10$ m/s melewati pelat sepanjang $L = 1$ m ($\nu = 1,5 \times 10^{-5}\,\text{m}^2/\text{s}$). Nilai $Re_L = 6,67 \times 10^5$ memberi skala $\delta/L \sim 1/\sqrt{6,67 \times 10^5} \approx 0,0012$ (ketebalan beberapa milimeter saja!). Latihan: jika kecepatan udara dinaikkan 4 kali lipat, berapa faktor penipisan lapisan batas laminar? Jawaban: menipis menjadi setengahnya ($1/\sqrt{4} = 0,5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lapisan batas turbulen penuh (materi utama Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan analisis skala beyond Buckingham Pi. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan gaya viskos nol di dinding hanya karena nilai $Re$ global sangat besar.</p>
</details>
<details>
<summary><h3>C. Pemilihan skala karakteristik yang benar pada geometri ramping</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.C: Menghindari kesalahan analisis orde besaran ketika panjang dan lebar benda berbeda drastis. Batas: Tidak membahas persamaan Reynolds bantalan hidrodinamik secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kesalahan analisis orde besaran ketika panjang dan lebar benda berbeda drastis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan skala aksial ($L$) dan radial ($D$) pada pipa panjang ($L \gg D$)</li>
    <li>Penggunaan rasio aspek $\epsilon = D / L \ll 1$</li>
    <li>Penyederhanaan suku difusi aksial $\partial^2 u / \partial x^2 \ll \partial^2 u / \partial r^2$</li>
    <li>Penerapan pada bantalan pelumas tipis (teori lubrikasi Reynolds)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memakai satu panjang tunggal $L$ untuk sumbu panjang sekaligus sumbu tipis akan menyesatkan estimasi besarnya gradien kecepatan dan tegangan geser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada celah pelumas setebal $h$ dan panjang $L$ ($h/L \ll 1$): $\frac{\partial^2 u / \partial x^2}{\partial^2 u / \partial y^2} \sim \left(\frac{h}{L}\right)^2 \ll 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bantalan jurnal dengan celah oli $h = 0,05$ mm dan panjang $L = 50$ mm, rasio $h/L = 10^{-3}$, sehingga difusi aksial satu juta kali lebih kecil ($10^{-6}$) dibanding difusi melintang celah! Latihan: mengapa perkiraan ini membuat persamaan lubrikasi jauh lebih mudah diselesaikan? Jawaban: karena suku $\partial^2 u/\partial x^2$ dapat dicoret dengan ketelitian tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Reynolds bantalan hidrodinamik secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 dengan rumpun Tribologi. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai panjang total poros $L$ sebagai skala ketebalan film pelumas.</p>
</details>
<details>
<summary><h3>D. Menentukan bilangan tak berdimensi dari skala gaya dominan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.D: Membalik cara pandang: mulai dari persamaan fisika menuju gugus tak berdimensi yang muncul otomatis. Batas: Tidak membahas metode perturbasi singular asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membalik cara pandang: mulai dari persamaan fisika menuju gugus tak berdimensi yang muncul otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien tiap suku pada persamaan tak berdimensi adalah bilangan Pi!</li>
    <li>Contoh: $St = L/(V T)$ pada suku percepatan lokal $\partial u^{\ast}/\partial t^{\ast}$</li>
    <li>Contoh: $Re = \rho V L / \mu$ pada suku viskos</li>
    <li>Contoh: $Fr^2 = V^2/(gL)$ pada suku gravitasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menormalisasi persamaan diferensial tidak menyisakan risiko kehilangan variabel relevan seperti yang kadang terjadi saat mendaftar variabel secara manual di Buckingham Pi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koefisien suku $\partial u^{\ast}/\partial t^{\ast}$ adalah $St$; suku tekanan adalah $Eu$; suku viskos adalah $1/Re$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji aliran bergetar periodik dengan frekuensi $f = 2$ Hz, kecepatan $V = 1$ m/s, dan diameter $D = 0,1$ m, nilai $St = 2(0,1)/1 = 0,2$ langsung menandakan suku $\partial u^{\ast}/\partial t^{\ast}$ tidak boleh diabaikan. Latihan: jika $f = 0,01$ Hz, apakah pendekatan kuasi-tunak aman? Jawaban: ya, $St = 0,001 \ll 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode perturbasi singular asimtotik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 3 dan Bab 9. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memilih skala tekanan yang tepat pada aliran Stokes ($\mu V/L$, bukan $\rho V^2$).</p>
</details>
<details>
<summary><h3>E. Skala tekanan alternatif untuk aliran merayap (Stokes)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.E: Menunjukkan mengapa normalisasi $p^{\ast} = p/(\rho V^2)$ gagal saat $Re \ll 1$. Batas: Tidak membahas penurunan lengkap bola Oseen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa normalisasi $p^{\ast} = p/(\rho V^2)$ gagal saat $Re \ll 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat $Re \rightarrow 0$, $\frac{1}{Re}\nabla^{\ast 2}u^{\ast}$ meledak jika tekanan dinormalisasi dengan $\rho V^2$</li>
    <li>Skala tekanan viskos yang benar: $p_{\text{ref}} = \mu V / L$</li>
    <li>Hasil normalisasi: $\nabla^{\ast} p^{\ast} = \nabla^{\ast 2} u^{\ast}$ (bebas dari $\rho$!)</li>
    <li>Alasan gaya hambat Stokes $F_D = 3\pi\mu V D$ tidak bergantung pada densitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui kapan mengganti skala tekanan dari inersia ($\rho V^2$) ke viskos ($\mu V/L$) menjelaskan mengapa gerak bakteri di air dan aliran madu kental tidak dipengaruhi rapat massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aliran Stokes ($Re \ll 1$): $p^{\ast} = \frac{p}{\mu V / L} \Rightarrow Re(\mathbf{u}^{\ast} \cdot \nabla^{\ast})\mathbf{u}^{\ast} = -\nabla^{\ast} p^{\ast} + \nabla^{\ast 2}\mathbf{u}^{\ast}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tetesan kabut air ($D = 20\,\mu\text{m}$) jatuh sangat lambat di udara, $Re \approx 0,016$, sehingga skala gaya hambat adalah $\mu V D$ (linier terhadap $V$), bukan $\rho V^2 D^2$. Latihan: apa yang terjadi jika kecepatan benda dinaikkan 2 kali pada rezim Stokes? Jawaban: gaya hambat naik tepat 2 kali (bukan 4 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan lengkap bola Oseen.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.E dan Bab 5.A. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala tekanan dinamik $\frac{1}{2}\rho V^2$ pada aliran kapiler super lambat.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Mengolah Data Eksperimen Menjadi Korelasi Tak Berdimensi</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mencakup 5 subbab (A s.d. E) dengan fokus pada Mengolah Data Eksperimen Menjadi Korelasi Tak Berdimensi: Mengubah beberapa kurva terpisah dari berbagai ukuran dan fluida menjadi satu kurva tunggal yang rapi hingga Melatih alur utuh dari data pembacaan beda tinggi manometer hingga memperoleh koefisien debit $C_d(Re)$.</p>
<details>
<summary><h3>A. Memplot data uji mentah dalam koordinat tak berdimensi (collapsing data)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.A: Mengubah beberapa kurva terpisah dari berbagai ukuran dan fluida menjadi satu kurva tunggal yang rapi. Batas: Tidak membahas regresi nonlinier multivariat kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah beberapa kurva terpisah dari berbagai ukuran dan fluida menjadi satu kurva tunggal yang rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi pasangan data laboratorium $(Q, \Delta p, D, \rho, \mu)$ menjadi $(Re, f)$ atau $(Re, Eu)$</li>
    <li>Mengapa data yang tersebar saat diplot sebagai $\Delta p$ vs $V$ langsung menyatu sebagai $f$ vs $Re$</li>
    <li>Deteksi cepat data pencilan (outlier) akibat salah ukur instrumen</li>
    <li>Pemilihan skala sumbu linier vs log-log</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda keberhasilan analisis dimensi di laboratorium adalah terjadinya data collapse: semua titik dari tiga ukuran pipa dan dua fluida berbeda jatuh tepat di atas satu garis kurva tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan hukum pangkat: $\Pi_1 = a \Pi_2^b \Leftrightarrow \log(\Pi_1) = \log(a) + b \log(\Pi_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika data uji pipa berdiameter $2$ cm dan $5$ cm diplot sebagai $\Delta p$ vs $Q$, muncul dua kurva terpisah jauh. Setelah diubah menjadi $f$ vs $Re$, keduanya berimpit menjadi satu garis $f = 64/Re$ pada $Re < 2300$. Latihan: berapa kemiringan garis $f = 64/Re$ pada grafik log-log? Jawaban: $b = -1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi nonlinier multivariat kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 1.C pada data eksperimen nyata. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memplot variabel berdimensi mentah untuk mencoba menemukan rumus universal lintas ukuran.</p>
</details>
<details>
<summary><h3>B. Menemukan eksponen hukum pangkat melalui grafik log-log</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.B: Menghitung koefisien $a$ dan eksponen $b$ pada korelasi $\Pi_1 = a \Pi_2^b$ secara langsung. Batas: Tidak membahas uji statistik goodness-of-fit $R^2$ secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koefisien $a$ dan eksponen $b$ pada korelasi $\Pi_1 = a \Pi_2^b$ secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kemiringan: $b = \frac{\log(\Pi_{1,2}/\Pi_{1,1})}{\log(\Pi_{2,2}/\Pi_{2,1})}$</li>
    <li>Menghitung konstanta $a = \Pi_1 / \Pi_2^b$ setelah $b$ diketahui</li>
    <li>Membandingkan nilai $b$ hasil eksperimen dengan teori (misal $b = -1$ laminar, $b = -0,25$ Blasius)</li>
    <li>Memeriksa apakah rentang data benar-benar lurus di grafik log-log</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik log-log mengubah hubungan pangkat yang melengkung menjadi garis lurus sehingga eksponen fisis aliran mudah dibaca langsung dari kemiringan garisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dua titik data $(1000, 0,064)$ dan $(2000, 0,032)$: $b = \log(0,5)/\log(2) = -1$; $a = 0,064 \times 1000 = 64$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data turbulen pipa halus menghasilkan $f = 0,0316$ pada $Re = 10^4$ dan $f = 0,0178$ pada $Re = 10^5$. Kemiringan $b = \log(0,0178/0,0316)/\log(10) = -0,25$, dan $a = 0,0316 \times (10^4)^{0,25} = 0,316$ (tepat rumus Blasius $f = 0,316 Re^{-0,25}$!). Latihan: jika dihitung dengan $\ln$ alih-alih $\log_{10}$, apakah $b$ berubah? Jawaban: tidak, rasio logaritma selalu sama pada basis apa pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji statistik goodness-of-fit $R^2$ secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 ke korelasi Blasius Buku 07. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membaca eksponen dari kemiringan grafik linier biasa alih-alih grafik log-log.</p>
</details>
<details>
<summary><h3>C. Mendeteksi variabel yang hilang dari kegagalan data collapse</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.C: Menggunakan sebaran titik data tak berdimensi sebagai alat diagnosis fisik eksperimen. Batas: Tidak membahas error acak sensor pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sebaran titik data tak berdimensi sebagai alat diagnosis fisik eksperimen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika kurva masih terpisah menurut diameter $D$: curigai kekasaran relatif $\varepsilon/D$ atau tegangan permukaan $We$</li>
    <li>Jika kurva terpisah menurut kecepatan $V$ tinggi: curigai kompresibilitas $Ma$ atau kavitasi $\sigma_c$</li>
    <li>Jika kurva terpisah menurut kedalaman air: curigai gravitasi $Fr$</li>
    <li>Tindakan korektif: tambahkan variabel yang hilang dan ulangi Buckingham Pi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila dua pengujian dengan nilai $\Pi_2$ sama namun menghasilkan $\Pi_1$ yang sangat berbeda, itu adalah petunjuk berharga bahwa ada satu gaya fisik penting yang belum masuk ke daftar variabel awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indikasi: $\Pi_1$ tidak tunggal pada $\Pi_2$ tetap $\Rightarrow$ ada gugus tersembunyi $\Pi_3$ yang berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data hambatan pipa dari pipa plastik halus dan pipa besi tua sama-sama diplot $f$ vs $Re$. Pada $Re < 2300$ keduanya menyatu, tetapi pada $Re > 10^4$ keduanya terpisah tajam! Penyebabnya adalah variabel kekasaran $\varepsilon$ (gugus $\Pi_3 = \varepsilon/D$) yang belum disertakan. Latihan: bila dua uji model terowongan angin berskala sama memberi $C_D$ berbeda pada $Re$ sama saat $V$ sangat tinggi, gugus apa yang mungkin terlewat? Jawaban: bilangan Mach ($Ma$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas error acak sensor pengukuran.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keterbatasan Bab 1.D. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung merata-ratakan dua kurva yang terpisah tanpa mencari parameter ketiga penyebab perpisahan.</p>
</details>
<details>
<summary><h3>D. Menjaga rentang keabsahan (domain of validity) korelasi empiris</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.D: Mencatat batas atas dan bawah bilangan tak berdimensi pada setiap persamaan empiris hasil olah data. Batas: Tidak membahas korelasi Churchill penuh (dibahas di Buku 07).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat batas atas dan bawah bilangan tak berdimensi pada setiap persamaan empiris hasil olah data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap korelasi pangkat hanya berlaku pada rentang $Re, Fr, Ma, \varepsilon/D$ yang diuji</li>
    <li>Bahaya ekstrapolasi jauh di luar batas data (misal memakai rumus Blasius pada $Re = 10^7$)</li>
    <li>Pencantuman ketidakpastian relatif (misal $\pm 5\%$)</li>
    <li>Penerapan standar pelaporan persamaan empiris yang bertanggung jawab</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menulis rumus empiris seperti $f = 0,316 Re^{-0,25}$ tanpa menyebut batas berlakunya ($4000 < Re < 10^5$, pipa halus) adalah praktik rekayasa yang rawan kesalahan besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format baku laporan: $\Pi_1 = a \Pi_2^b$ (berlaku untuk $\Pi_{2,\min} \le \Pi_2 \le \Pi_{2,\max}$, galat $\pm e\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus Blasius $f = 0,316 Re^{-0,25}$ memberi $f = 0,0056$ pada $Re = 10^7$, padahal nilai sebenarnya pada pipa halus (Moody/Colebrook) sekitar $0,0081$ (meleset lebih dari $30\%$!). Latihan: mengapa rumus empiris wajib dilengkapi batas rentang? Jawaban: karena perubahan mekanisme aliran (laminar ke turbulen atau halus ke kasar) mematahkan eksponen lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi Churchill penuh (dibahas di Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas penerapan korelasi di Buku 07. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus hasil fitting lokal seolah-olah hukum alam universal.</p>
</details>
<details>
<summary><h3>E. Contoh mini proyek pengolahan data: orifice meter laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.E: Melatih alur utuh dari data pembacaan beda tinggi manometer hingga memperoleh koefisien debit $C_d(Re)$. Batas: Tidak membahas standar instalasi lengkap ISO 5167.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih alur utuh dari data pembacaan beda tinggi manometer hingga memperoleh koefisien debit $C_d(Re)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data uji: diameter pipa $D$, diameter lubang $d$, debit aktual $Q$, dan beda tekanan $\Delta p$</li>
    <li>Reduksi variabel menjadi $\beta = d/D$, $Re_D$, dan $C_d$</li>
    <li>Perhitungan $C_d = Q / (A_0 \sqrt{2\Delta p / (\rho(1-\beta^4))})$</li>
    <li>Evaluasi apakah $C_d$ sudah datar ($\approx 0,60\text{--}0,62$) di daerah $Re$ tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orifice meter adalah contoh sempurna bagaimana analisis dimensi menjadikan satu nilai $C_d$ berlaku untuk mengukur air, minyak, maupun udara di berbagai pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\beta = \frac{d}{D}$; $C_d = \frac{Q}{(\pi d^2/4)\sqrt{2\Delta p / [\rho(1 - \beta^4)]}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\beta = 0,5$, $d = 0,05$ m ($A_0 = 1,96 \times 10^{-3}\,\text{m}^2$), air $\rho = 1000\,\text{kg/m}^3$, dan $\Delta p = 10$ kPa, kecepatan teoretis adalah $\sqrt{20000/(1000 \cdot 0,9375)} = 4,62$ m/s. Bila $Q$ terukur $5,5 \times 10^{-3}\,\text{m}^3/\text{s}$, maka $C_d = 5,5\times 10^{-3}/(1,96\times 10^{-3} \cdot 4,62) \approx 0,61$. Latihan: mengapa $C_d$ jauh di bawah $1,0$ pada orifice bermata tajam? Jawaban: karena penyempitan arus (vena contracta) dan kerugian gesekan lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar instalasi lengkap ISO 5167.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan olah data Bab 14. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor $(1 - \beta^4)$ pada orifice berdiameter lubang besar ($\beta > 0,4$).</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Aplikasi Terpadu 1: Pompa, Turbin, dan Hukum Afinitas</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mencakup 5 subbab (A s.d. E) dengan fokus pada Aplikasi Terpadu 1: Pompa, Turbin, dan Hukum Afinitas: Mengelompokkan seluruh variabel pompa dan turbin ke dalam empat parameter tak berdimensi baku hingga Menerapkan hukum afinitas gas tak kompresibel untuk kipas ventilasi HVAC.</p>
<details>
<summary><h3>A. Gugus tak berdimensi lengkap turbomesin hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.A: Mengelompokkan seluruh variabel pompa dan turbin ke dalam empat parameter tak berdimensi baku. Batas: Tidak membahas kavitasi NPSHr secara rinci (rumpun Turbomesin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan seluruh variabel pompa dan turbin ke dalam empat parameter tak berdimensi baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien aliran: $C_Q = Q / (N D^3)$</li>
    <li>Koefisien head: $C_H = g H / (N^2 D^2)$</li>
    <li>Koefisien daya: $C_P = P / (\rho N^3 D^5)$</li>
    <li>Efisiensi pompa $\eta = C_Q C_H / C_P$ sebagai fungsi $C_Q, Re, \varepsilon/D$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh keluarga pompa yang serupa secara geometris (misal seri impeller berbeda diameter) dapat dirangkum ke dalam satu peta kurva tak berdimensi tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\eta = \frac{\rho g Q H}{P} = \frac{C_Q C_H}{C_P}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pompa berdiameter $D = 0,20$ m pada $N = 1500$ rpm ($25$ rev/s) memompa $Q = 0,04\,\text{m}^3/\text{s}$ air. Maka $C_Q = 0,04 / (25 \times 0,20^3) = 0,20$. Latihan: pada $C_Q$ yang sama, jika diameter diperbesar menjadi $0,40$ m pada kecepatan putar $N = 25$ rev/s, berapa debitnya? Jawaban: $Q = 0,20(25)(0,40^3) = 0,32\,\text{m}^3/\text{s}$ ($8\times$ lipat!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kavitasi NPSHr secara rinci (rumpun Turbomesin).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Studi 3 Bab 4.C. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah kecepatan putar RPM ke putaran per detik (rev/s atau rad/s) secara konsisten.</p>
</details>
<details>
<summary><h3>B. Kecepatan spesifik ($N_s$) untuk memilih tipe pompa dan turbin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.B: Menggunakan kombinasi gugus tak berdimensi bebas-diameter untuk memilih pompa sentrifugal, aliran campur, atau aksial. Batas: Tidak membahas konversi angka $N_s$ berdimensi gaya Amerika (rpm, gpm, ft).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan kombinasi gugus tak berdimensi bebas-diameter untuk memilih pompa sentrifugal, aliran campur, atau aksial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan diameter $D$ dari $C_Q$ dan $C_H$: $N_s = \frac{\omega Q^{1/2}}{(g H)^{3/4}}$</li>
    <li>Nilai $N_s$ rendah: pompa sentrifugal radial (head tinggi, debit kecil)</li>
    <li>Nilai $N_s$ menengah: pompa aliran campur (mixed flow)</li>
    <li>Nilai $N_s$ tinggi: pompa aksial/propeler (head rendah, debit besar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan spesifik adalah contoh brilian manipulasi gugus Pi (Bab 3.E): dengan membagi $C_Q^{1/2}$ dengan $C_H^{3/4}$, diameter $D$ lenyap sehingga insinyur dapat memilih tipe mesin sebelum tahu ukurannya!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$N_s = \frac{C_Q^{1/2}}{C_H^{3/4}} = \frac{\omega Q^{1/2}}{(g H)^{3/4}}$ (tak berdimensi bila $\omega$ dalam rad/s dan $Q, g, H$ dalam SI).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa beroperasi pada $\omega = 157$ rad/s ($1500$ rpm), $Q = 0,05\,\text{m}^3/\text{s}$, $H = 40$ m. Nilai $gH = 392,4\,\text{m}^2/\text{s}^2$, $(gH)^{3/4} = 88,4$, sehingga $N_s = 157(0,224)/88,4 \approx 0,40$ (sentrifugal radial klasik!). Latihan: apakah pompa dengan $N_s = 3,5$ cocok menggunakan impeller radial? Jawaban: tidak; lebih efisien memakai pompa aksial.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi angka $N_s$ berdimensi gaya Amerika (rpm, gpm, ft).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan manipulasi gugus Bab 3.E pada kasus industri nyata. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai $N_s$ tak berdimensi SI dengan tabel grafik $N_s$ berdimensi satuan US.</p>
</details>
<details>
<summary><h3>C. Pemangkasan diameter impeller (impeller trimming) di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.C: Memprediksi perubahan debit, head, dan daya saat diameter impeller dibubut sedikit lebih kecil. Batas: Tidak membahas kurva NPSH setelah trimming impeller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi perubahan debit, head, dan daya saat diameter impeller dibubut sedikit lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kecepatan putar $N$ tetap dan $D_2/D_1$ mendekati $1$ ($\ge 0,85$)</li>
    <li>Aturan praktis: $Q_2/Q_1 \approx D_2/D_1$ (atau kuadrat untuk variasi tipis), $H_2/H_1 \approx (D_2/D_1)^2$</li>
    <li>Daya turun menurut $(D_2/D_1)^3$ hingga $(D_2/D_1)^5$ tergantung rasio lebar keluar</li>
    <li>Mengapa kesamaan geometrik sedikit terlanggar saat hanya diameter luar dipangkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena lebar jalur impeller ($b_2$) tidak ikut mengecil ketika diameter dibubut, hukum afinitas penuh ($D^3$ dan $D^5$) hanya menjadi batas teoretis dan di lapangan sering dipakai koreksi $D_2/D_1$ dan $(D_2/D_1)^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk skala penuh serupa geometris: $P_2/P_1 = (D_2/D_1)^5$; untuk trimming impeller sama casing: $P_2/P_1 \approx (D_2/D_1)^3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memangkas diameter impeller $10\%$ ($D_2/D_1 = 0,90$) menurunkan head kira-kira menjadi $0,90^2 = 0,81$ ($-19\%$) dan daya pompa sekitar $0,90^3 = 0,729$ ($-27\%$). Latihan: mengapa rumus $P_2/P_1 = (D_2/D_1)^5$ tidak tepat untuk impeller yang hanya dibubut diameter luarnya? Jawaban: karena lebar sudu $b_2$ dan casing tidak ikut diperkecil secara geometrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva NPSH setelah trimming impeller.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan pentingnya batas kesamaan geometrik Bab 10.A. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum afinitas $(D_2/D_1)^5$ mentah-mentah pada impeller yang dipangkas $25\%$.</p>
</details>
<details>
<summary><h3>D. Efek skala efisiensi pompa (model vs prototipe)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.D: Menjelaskan mengapa pompa besar hampir selalu lebih efisien daripada pompa kecil yang sebentuk. Batas: Tidak membahas standar uji penerimaan hidrolik IEC 60193 penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pompa besar hampir selalu lebih efisien daripada pompa kecil yang sebentuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi gesekan viskos dan celah bocor tidak turun secepat pangkat tiga diameter</li>
    <li>Korelasi empiris Moody (1926) untuk skala efisiensi turbin/pompa</li>
    <li>Rumus: $(1 - \eta_p)/(1 - \eta_m) = (D_m/D_p)^{0,2}$ atau pangkat $0,25$</li>
    <li>Contoh kenaikan efisiensi dari model $0,2$ m ke turbin air $4$ m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika model turbin skala kecil di laboratorium memiliki efisiensi $85\%$, turbin raksasa di bendungan aslinya justru bisa mencapai efisiensi di atas $92\%$ karena pengaruh relatif lapisan batas dan celah bocor mengecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{1 - \eta_p}{1 - \eta_m} = \left(\frac{D_m}{D_p}\right)^{0,25}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model turbin berdiameter $D_m = 0,25$ m memiliki efisiensi $\eta_m = 0,84$ ($1 - \eta_m = 0,16$). Untuk turbin asli $D_p = 4,0$ m ($D_m/D_p = 1/16$), maka $1 - \eta_p = 0,16 \times (1/16)^{0,25} = 0,16 \times 0,5 = 0,08$, sehingga $\eta_p = 0,92$ ($92\%$)! Latihan: bagaimana pengaruh kekasaran relatif terhadap efisiensi pompa kecil? Jawaban: kekasaran relatif $\varepsilon/D$ jauh lebih besar pada pompa kecil sehingga menambah rugi gesek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar uji penerimaan hidrolik IEC 60193 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep kesamaan tak lengkap Bab 10.D. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi model kecil tepat sama dengan efisiensi turbin ukuran penuh.</p>
</details>
<details>
<summary><h3>E. Studi kasus pengujian kipas industri (fan laws)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.E: Menerapkan hukum afinitas gas tak kompresibel untuk kipas ventilasi HVAC. Batas: Tidak membahas desain akustik kebisingan sudu kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum afinitas gas tak kompresibel untuk kipas ventilasi HVAC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan udara kipas boleh dianggap tak kompresibel ($\Delta p < 2,5\text{--}3$ kPa)</li>
    <li>Koreksi rapat massa $\rho$ udara pada perubahan suhu atau ketinggian lokasi</li>
    <li>Daya kipas $P \propto \rho N^3 D^5$</li>
    <li>Pengaruh perubahan suhu udara dari $20\,^\circ$C ke $100\,^\circ$C pada beban motor kipas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kipas pengering atau boiler, memompa udara dingin saat start-up membutuhkan daya motor lebih besar daripada saat udara sudah panas karena rapat massa udara dingin jauh lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P_{\text{panas}} / P_{\text{dingin}} = \rho_{\text{panas}} / \rho_{\text{dingin}} = T_{\text{dingin}} / T_{\text{panas}}$ (dalam Kelvin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kipas menyedot udara $20\,^\circ$C ($293$ K) dengan daya $10$ kW. Saat beroperasi normal pada gas buang $200\,^\circ$C ($473$ K), daya yang ditarik turun menjadi $10 \times (293/473) \approx 6,19$ kW. Latihan: mengapa motor kipas gas buang wajib dirancang untuk kondisi udara dingin saat startup? Jawaban: karena saat sistem masih dingin, udara paling rapat dan torsi/daya motor tertinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain akustik kebisingan sudu kipas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 4.C dan Bab 15.A. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu Celsius untuk menghitung rasio densitas gas ideal.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Aplikasi Terpadu 2: Aerodinamika, Aliran Pipa, dan Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mencakup 5 subbab (A s.d. E) dengan fokus pada Aplikasi Terpadu 2: Aerodinamika, Aliran Pipa, dan Pengukuran: Menggabungkan kesamaan geometrik, $Re$, dan $St$ pada pengujian aeroelastik struktur sipil hingga Menunjukkan keseragaman prinsip Buckingham Pi pada perpindahan kalor, mekanika padat, dan proses kimia.</p>
<details>
<summary><h3>A. Skala pengujian jembatan gantung dan menara tinggi terhadap angin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.A: Menggabungkan kesamaan geometrik, $Re$, dan $St$ pada pengujian aeroelastik struktur sipil. Batas: Tidak membahas analisis dinamika struktur elemen hingga (FEA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan kesamaan geometrik, $Re$, dan $St$ pada pengujian aeroelastik struktur sipil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Independensi $Re$ pada penampang tajam geladak jembatan</li>
    <li>Kesamaan Strouhal ($St = f D / V$) untuk memprediksi frekuensi pelepasan vorteks</li>
    <li>Kecepatan tereduksi $V_r = V / (f_n D)$ untuk menguji potensi resonansi flutter</li>
    <li>Pentingnya menjaga rasio massa dan redaman struktur model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tragedi runtuhnya jembatan Tacoma Narrows menjadi pengingat abadi mengapa pengujian model terowongan angin berbasis kesamaan $St$ dan kecepatan tereduksi wajib dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_r = \frac{V}{f_n D}$; syarat kesamaan frekuensi: $\left(\frac{f_n D}{V}\right)_m = \left(\frac{f_n D}{V}\right)_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jembatan asli memiliki $D_p = 4$ m, frekuensi alami $f_{n,p} = 0,2$ Hz, dan diuji terhadap angin $V_p = 40$ m/s ($V_r = 40/(0,2 \cdot 4) = 50$). Pada model $1:20$ ($D_m = 0,2$ m) yang diuji pada $V_m = 10$ m/s, frekuensi alami model harus disetel ke $f_{n,m} = 10/(50 \cdot 0,2) = 1,0$ Hz. Latihan: mengapa nilai $St \approx 0,2$ diwaspadai pada tiang silinder? Jawaban: saat $V_r = 1/St \approx 5$, frekuensi vorteks tepat menyamai frekuensi alami struktur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis dinamika struktur elemen hingga (FEA).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan bilangan Strouhal Bab 9.A. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penskalaan frekuensi alami model saat melakukan uji aeroelastik.</p>
</details>
<details>
<summary><h3>B. Memprediksi kecepatan terminal partikel debu dan tetesan hujan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.B: Menggunakan pasangan gugus $(C_D, Re)$ saat kecepatan $V$ justru menjadi variabel yang dicari. Batas: Tidak membahas sedimentasi partikel non-bulat (faktor kebulatan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pasangan gugus $(C_D, Re)$ saat kecepatan $V$ justru menjadi variabel yang dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah iterasi: $V$ muncul baik di dalam $C_D$ maupun $Re$</li>
    <li>Trik analisis dimensi: bentuk gugus gabungan $C_D Re^2 = \frac{4}{3} \frac{(\rho_p - \rho) g D^3 \rho}{\mu^2}$</li>
    <li>Karena $C_D Re^2$ tidak memuat $V$, nilai $Re$ dapat langsung dicari dari grafik</li>
    <li>Contoh transisi antara hukum Stokes ($Re < 1$) dan Newton ($10^3 < Re < 10^5$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika kecepatan akhir jatuh $V_t$ tidak diketahui, memanipulasi $C_D$ dan $Re$ untuk menghilangkan $V$ merupakan teknik elegan yang melenyapkan proses tebak-uji berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keseimbangan gaya: $F_D = (\rho_p - \rho) g \frac{\pi D^3}{6} \Rightarrow C_D Re^2 = \frac{4}{3} \frac{(\rho_p - \rho) g D^3 \rho}{\mu^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk partikel pasir halus ($D = 0,1$ mm, $\rho_p = 2650\,\text{kg/m}^3$) jatuh di air ($\rho = 1000, \mu = 10^{-3}$), nilai $C_D Re^2 = \frac{4}{3} (1650)(9,81)(10^{-12})(1000)/(10^{-6}) = 21,58$. Dari grafik/korelasi bola, $C_D = 24/Re$ tidak lagi persis karena $Re \approx 0,9$; memakai koreksi Schiller-Naumann memberi $V_t \approx 0,008$ m/s. Latihan: mengapa menggabungkan $C_D$ dan $Re$ menghilangkan iterasi? Jawaban: karena variabel tidak diketahui $V$ saling menghilangkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sedimentasi partikel non-bulat (faktor kebulatan).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan manipulasi gugus Bab 3.E. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan hukum Stokes berlaku untuk tetesan hujan berdiameter $4$ mm.</p>
</details>
<details>
<summary><h3>C. Mengubah variabel debit aliran pipa (tipe soal tanpa $V$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.C: Menjelaskan konsep bilangan Von Kármán ($f Re^2$) untuk mencari debit $Q$ dari jatuh tekanan diketahui. Batas: Tidak membahas jaringan pipa bercabang Hardy-Cross.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep bilangan Von Kármán ($f Re^2$) untuk mencari debit $Q$ dari jatuh tekanan diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah praktis: $\Delta p, L, D, \rho, \mu$ diketahui, tetapi $Q$ dicari</li>
    <li>Kombinasi bebas-kecepatan: $f Re^2 = \frac{2 \rho D^3 \Delta p}{L \mu^2}$</li>
    <li>Hubungan langsung dengan persamaan Colebrook tanpa iterasi kecepatan</li>
    <li>Kaitan erat dengan desain sistem pipa Buku 07</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teknik menghilangkan variabel yang dicari ($V$) dari satu gugus Pi berlaku seragam baik untuk masalah kecepatan terminal bola maupun debit aliran dalam pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f Re^2 = \frac{2 \rho D^3 \Delta p}{L \mu^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diketahui pipa sepanjang $L = 100$ m, $D = 0,05$ m, $\Delta p = 20$ kPa, air $\rho = 1000, \mu = 10^{-3}$. Maka $f Re^2 = 2(1000)(0,05^3)(20000)/(100 \cdot 10^{-6}) = 5 \times 10^7$ (langsung dapat dimasukkan ke rumus eksplisit aliran pipa!). Latihan: jika pipa diperpanjang dua kali dengan $\Delta p$ tetap, bagaimana nilai $f Re^2$? Jawaban: turun menjadi setengahnya ($2,5 \times 10^7$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaringan pipa bercabang Hardy-Cross.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan akhir langsung ke Buku 07. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $Re$ dengan menebak $V$ sembarang tanpa memeriksa konvergensi $f$.</p>
</details>
<details>
<summary><h3>D. Analisis dimensi aliran fluida non-Newtonian (pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.D: Memperluas bilangan Reynolds untuk fluida power-law seperti lumpur, cat, dan adonan polimer. Batas: Tidak membahas reologi viskoelastik penuh (bilangan Deborah/Weissenberg mendalam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas bilangan Reynolds untuk fluida power-law seperti lumpur, cat, dan adonan polimer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model power-law: $\tau = K \dot{\gamma}^n$ ($K$ indeks konsistensi, $n$ indeks perilaku aliran)</li>
    <li>Dimensi $K$: $[M L^{-1} T^{n-2}]$ (bergantung pada eksponen $n$!)</li>
    <li>Bilangan Reynolds tergeneralisasi Metzner-Reed: $Re_{\text{gen}} = \rho V^{2-n} D^n / K$</li>
    <li>Kembali ke Reynolds Newton saat $n = 1$ dan $K = \mu$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan dimensi sangat krusial saat bekerja dengan fluida non-Newtonian karena satuan indeks konsistensi $K$ berubah setiap kali nilai $n$ berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Re_{\text{MR}} = \frac{\rho V^{2-n} D^n}{8^{n-1} K \left(\frac{3n+1}{4n}\right)^n}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $n = 1$ (fluida Newton), $8^{0} = 1$ dan $(4/4)^1 = 1$, sehingga $Re_{\text{MR}} = \rho V D / K = \rho V D / \mu$. Untuk fluida pseudoplastik ($n = 0,5$), $[K] = M L^{-1} T^{-1,5}$ (satuan $\text{Pa}\cdot\text{s}^{0,5}$). Latihan: jika $n = 0,5$ dan $V$ dinaikkan $4$ kali, bagaimana perubahan $Re_{\text{gen}}$? Jawaban: naik menurut $4^{1,5} = 8$ kali!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reologi viskoelastik penuh (bilangan Deborah/Weissenberg mendalam).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep MLT Bab 2 dan Reynolds Bab 5. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $K$ fluida power-law langsung ke rumus $Re = \rho V D / \mu$.</p>
</details>
<details>
<summary><h3>E. Ringkasan transfer metode analisis dimensi ke disiplin teknik lain</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.E: Menunjukkan keseragaman prinsip Buckingham Pi pada perpindahan kalor, mekanika padat, dan proses kimia. Batas: Tidak membahas rincian korelasi perpindahan massa Sherwood/Schmidt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan keseragaman prinsip Buckingham Pi pada perpindahan kalor, mekanika padat, dan proses kimia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konveksi panas: $Nu = f(Re, Pr)$ atau $Nu = f(Gr, Pr)$</li>
    <li>Mekanika padat: angka tak berdimensi tekuk Euler $P L^2 / (E I)$</li>
    <li>Pencampuran tangki kimia: bilangan daya $N_p = P / (\rho N^3 D^5)$</li>
    <li>Alasan metode ini menjadi keterampilan rekayasa lintas bidang sepanjang karier</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Begitu Anda menguasai logika MLT/FLT dan variabel berulang pada fluida, metode yang sama langsung bekerja di bidang perpindahan kalor, struktur, kimia, hingga biomedis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola universal: <code>[Kelompok Keluaran] = f([Rasio Geometri], [Rasio Gaya/Difusi])</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tangki pengaduk kimia, bilangan daya $N_p = P/(\rho N^3 D^5)$ memiliki bentuk tepat sama dengan koefisien daya pompa $C_P$ di Bab 15.A. Latihan: bila diameter impeller pengaduk digandakan pada RPM sama dalam rezim turbulen ($N_p$ konstan), berapa kali daya motor dibutuhkan? Jawaban: $2^5 = 32$ kali lebih besar!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian korelasi perpindahan massa Sherwood/Schmidt.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab terapan sebelum bank soal Bab 17. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap analisis dimensi hanya berguna untuk aliran pipa dan terowongan angin.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Bank Soal dan Latihan Terpadu Analisis Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab 17 mencakup 5 subbab (A s.d. E) dengan fokus pada Bank Soal dan Latihan Terpadu Analisis Dimensi: Menguji ketelitian menulis dimensi fluida dan memeriksa suku persamaan empiris hingga Menentukan koefisien $a$ dan eksponen $b$ dari tiga titik data eksperimen tak berdimensi.</p>
<details>
<summary><h3>A. Latihan pemeriksaan homogenitas dimensi dan konversi MLT/FLT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.A: Menguji ketelitian menulis dimensi fluida dan memeriksa suku persamaan empiris. Batas: Tidak menyertakan konversi dimensi elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketelitian menulis dimensi fluida dan memeriksa suku persamaan empiris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan dimensi $[M, L, T]$ dan $[F, L, T]$ untuk $\rho, \mu, \nu, \sigma, \dot{m}, Q$</li>
    <li>Periksa apakah persamaan $h_f = f \frac{L}{D} \frac{V^2}{2g}$ homogen secara dimensi</li>
    <li>Tentukan dimensi konstanta $C$ pada persamaan debit ambang $Q = C L H^{3/2}$</li>
    <li>Periksa homogenitas argumen $\exp(-t / \tau)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan dimensi dasar adalah filter pertama yang langsung menangkap kesalahan aljabar sebelum perhitungan berlanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk uji: ruas kiri dibagi ruas kanan wajib bernilai $M^0 L^0 T^0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memeriksa $h_f = f (L/D)(V^2/2g)$: $[L/D] = 1$, $[V^2/g] = (L^2 T^{-2})/(L T^{-2}) = [L]$, tepat sama dengan satuan meter head $[h_f] = [L]$! Latihan: tentukan dimensi $[\tau]$ agar argumen $\exp(-t/\tau)$ sah! Jawaban: $[\tau] = [T]$ (satuan detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan konversi dimensi elektromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 1 dan Bab 2. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa percepatan gravitasi $g$ memiliki dimensi $[L T^{-2}]$, bukan tak berdimensi.</p>
</details>
<details>
<summary><h3>B. Latihan lengkap Buckingham Pi 6 variabel (gaya baling-baling)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.B: Menurunkan koefisien daya dorong dan koefisien maju pada baling-baling pesawat/kapal. Batas: Tidak membahas teori elemen bilah (Blade Element Momentum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan koefisien daya dorong dan koefisien maju pada baling-baling pesawat/kapal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel: $T = f(D, V, N, \rho, \mu)$ ($k = 6, r = 3, p = 3$)</li>
    <li>Variabel berulang: $(D, N, \rho)$</li>
    <li>Turunkan $\Pi_1 = T/(\rho N^2 D^4)$ (thrust coefficient $C_T$)</li>
    <li>Turunkan $\Pi_2 = V/(N D)$ (advance ratio $J$) dan $\Pi_3 = \rho N D^2 / \mu$ ($Re$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah baling-baling memperlihatkan betapa rapi tiga gugus tak berdimensi $(C_T, J, Re)$ terbentuk apabila $(D, N, \rho)$ dipilih sebagai variabel berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$C_T = \frac{T}{\rho N^2 D^4} = \phi\left(\frac{V}{N D}, \frac{\rho N D^2}{\mu}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk variabel sisa $V$ dengan berulang $(D, N, \rho)$: $V D^a N^b \rho^c = (L T^{-1}) L^a (T^{-1})^b (M L^{-3})^c = 1 \Rightarrow c=0, b=-1, a=-1 \Rightarrow \Pi_2 = V/(N D)$. Latihan: hitung $C_T$ jika $T = 120$ N, $\rho = 1,2\,\text{kg/m}^3$, $N = 25$ rev/s, dan $D = 0,8$ m! Jawaban: $C_T = 120 / (1,2 \cdot 625 \cdot 0,4096) \approx 0,391$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori elemen bilah (Blade Element Momentum).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 3 dan Bab 4. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satuan kecepatan putar rad/s di satu sisi dan rev/s di sisi lain saat menghitung rasio maju $J$.</p>
</details>
<details>
<summary><h3>C. Latihan kesamaan terowongan angin dan koreksi rapat massa</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.C: Menghitung kecepatan uji, gaya hambat model, dan proyeksi daya mobil prototipe. Batas: Tidak menyertakan koreksi temperatur ruang uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kecepatan uji, gaya hambat model, dan proyeksi daya mobil prototipe.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mobil asli: $V_p = 25$ m/s, $L_p = 4,5$ m, $A_p = 2,2\,\text{m}^2$ di udara ($\rho_p = 1,2, \mu_p = 1,8 \times 10^{-5}$)</li>
    <li>Model skala $1:5$ ($L_m = 0,9$ m) diuji di udara bertekanan $P_m = 2,5$ atm ($\rho_m = 3,0\,\text{kg/m}^3$)</li>
    <li>Hitung $V_m$ agar $Re_m = Re_p$ dan periksa $Ma_m$</li>
    <li>Hitung prediksi gaya $F_{D,p}$ jika $F_{D,m} = 30$ N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal ini menggabungkan dua konsep kunci sekaligus: pemanfaatan udara bertekanan untuk menekan kecepatan uji dan konversi gaya berbasis rasio densitas-kecepatan-panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_m = V_p \frac{\rho_p}{\rho_m} \frac{L_p}{L_m}$; $F_p = F_m \frac{\rho_p V_p^2 L_p^2}{\rho_m V_m^2 L_m^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): $V_m = 25 \times (1,2/3,0) \times 5 = 50$ m/s ($Ma = 50/343 = 0,146 < 0,3$, aman!). Gaya prototipe: $F_{D,p} = 30 \times (1,2/3,0) \times (25/50)^2 \times 5^2 = 30 \times 0,4 \times 0,25 \times 25 = 75$ N. Latihan: berapa daya aerodinamika prototipe ($P_p = F_{D,p} V_p$)? Jawaban: $75 \times 25 = 1875$ W ($1,875$ kW).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan koreksi temperatur ruang uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 5, Bab 10, dan Bab 11. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan perbandingan densitas $\rho_p/\rho_m = 0,4$ saat mengalikan gaya model.</p>
</details>
<details>
<summary><h3>D. Latihan kesamaan Froude pada model pelimpah dan model kapal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.D: Menghitung konversi debit, waktu, gaya gelombang, dan dekomposisi hambatan kapal. Batas: Tidak menyertakan perhitungan koefisien gesek ITTC logaritmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konversi debit, waktu, gaya gelombang, dan dekomposisi hambatan kapal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelimpah skala $1:36$: $Q_m = 0,05\,\text{m}^3/\text{s}$, $t_m = 10$ s</li>
    <li>Hitung $Q_p, t_p,$ dan $V_p/V_m$</li>
    <li>Kapal: $C_{T,m} = 5,0 \times 10^{-3}$, $C_{F,m} = 3,2 \times 10^{-3}$, $C_{F,p} = 1,7 \times 10^{-3}$</li>
    <li>Hitung $C_{T,p}$ menggunakan dekomposisi Froude</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan soal pelimpah (murni Froude) dengan soal kapal (dekomposisi Froude + Reynolds) menegaskan perbedaan kedua metode secara jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_p = Q_m (L_p/L_m)^{2,5}$; $C_{T,p} = (C_{T,m} - C_{F,m}) + C_{F,p}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): $36^{0,5} = 6$ sehingga $V_p/V_m = 6$ dan $t_p = 10 \times 6 = 60$ s. Untuk debit: $36^{2,5} = 7776$, maka $Q_p = 0,05 \times 7776 = 388,8\,\text{m}^3/\text{s}$. Untuk kapal: $C_W = 5,0\times 10^{-3} - 3,2\times 10^{-3} = 1,8\times 10^{-3}$, sehingga $C_{T,p} = 1,8\times 10^{-3} + 1,7\times 10^{-3} = 3,5\times 10^{-3}$. Latihan: hitung $F_p/F_m$ pelimpah jika fluida sama! Jawaban: $36^3 = 46.656$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan perhitungan koefisien gesek ITTC logaritmik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 6 dan Bab 12. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $C_{F,p}$ dari $C_{T,m}$ alih-alih mengurangkan $C_{F,m}$.</p>
</details>
<details>
<summary><h3>E. Latihan pengolahan data log-log untuk mencari korelasi pangkat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.E: Menentukan koefisien $a$ dan eksponen $b$ dari tiga titik data eksperimen tak berdimensi. Batas: Tidak menggunakan regresi kuadrat terkecil statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan koefisien $a$ dan eksponen $b$ dari tiga titik data eksperimen tak berdimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diberikan data: $(\Pi_2, \Pi_1) = (100, 0,64), (400, 0,16), (1600, 0,04)$</li>
    <li>Uji apakah data kolaps pada satu garis lurus di grafik log-log</li>
    <li>Hitung kemiringan $b$ dan konstanta pengali $a$</li>
    <li>Tentukan rentang keabsahan korelasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meniru tahapan akhir analisis data laboratorium: mengubah tabel angka mentah menjadi rumus desain yang siap dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$b = \frac{\log(\Pi_{1,2}/\Pi_{1,1})}{\log(\Pi_{2,2}/\Pi_{2,1})}$; $a = \Pi_1 / \Pi_2^b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): antara titik 1 dan 2, $\Pi_2$ naik $4\times$ sementara $\Pi_1$ turun menjadi $1/4$ ($0,25\times$). Maka $b = \log(0,25)/\log(4) = -1$. Nilai $a = 0,64 \times 100^1 = 64$. Verifikasi titik 3: $64/1600 = 0,04$ (cocok tepat!). Maka $\Pi_1 = 64 \Pi_2^{-1}$ berlaku untuk $100 \le \Pi_2 \le 1600$. Latihan: bolehkah rumus itu dipakai pada $\Pi_2 = 50.000$? Jawaban: tidak tanpa bukti pengujian baru (risiko di luar rentang validitas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan regresi kuadrat terkecil statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 14. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi titik ketiga untuk memastikan grafik benar-benar lurus.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Checklist Akhir Penguasaan dan Glosarium Ringkas</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mencakup 5 subbab (A s.d. E) dengan fokus pada Checklist Akhir Penguasaan dan Glosarium Ringkas: Menjadi panduan cepat satu halaman saat menghadapi masalah pemodelan baru hingga Menunjukkan bagaimana hasil utama Buku 06 langsung menjadi fondasi penuh Buku 07.</p>
<details>
<summary><h3>A. Daftar periksa eksekusi analisis dimensi bebas salah</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.A: Menjadi panduan cepat satu halaman saat menghadapi masalah pemodelan baru. Batas: Tidak menggantikan pembuktian analitis persamaan diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjadi panduan cepat satu halaman saat menghadapi masalah pemodelan baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar seluruh variabel fisik (termasuk $\rho, \mu, g, \sigma, c, \varepsilon$ bila relevan)</li>
    <li>Tulis dimensi dalam satu sistem konsisten (MLT atau FLT)</li>
    <li>Hitung rank matriks $r$ (periksa apakah $r = 3$ atau $< 3$) dan $p = k - r$</li>
    <li>Pilih $r$ variabel berulang independen tanpa memasukkan variabel terikat</li>
    <li>Periksa kembali seluruh gugus $\Pi$ menghasilkan $M^0 L^0 T^0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar kesalahan analisis dimensi terjadi di langkah paling awal (lupa variabel penting atau mencampur MLT dan FLT); daftar periksa ini memangkas hampir semua kesalahan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip akhir: verifikasi setiap gugus $\Pi$ secara mandiri dengan memasukkan dimensi satuan SI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pemeriksaan cepat $We = \rho V^2 L / \sigma$, dalam SI: $(\text{kg/m}^3)(\text{m}^2/\text{s}^2)(\text{m})/(\text{N/m}) = (\text{kg}\cdot\text{m}/\text{s}^2)/\text{N} = \text{N/N} = 1$. Latihan: periksa dimensi $Fr = V/\sqrt{gL}$ dalam satuan SI! Jawaban: $(\text{m/s})/\sqrt{(\text{m/s}^2)(\text{m})} = (\text{m/s})/(\text{m/s}) = 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian analitis persamaan diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1-17. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah verifikasi akhir dimensi setiap gugus $\Pi$.</p>
</details>
<details>
<summary><h3>B. Tabel ringkas rumus 10 bilangan tak berdimensi utama</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.B: Menghimpun definisi, rasio gaya, dan domain pemakaian seluruh bilangan pada Buku 06. Batas: Tidak mencantumkan bilangan Rayleigh, Grashof, atau Biot (rumpun Perpindahan Kalor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghimpun definisi, rasio gaya, dan domain pemakaian seluruh bilangan pada Buku 06.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$Re = \rho V L / \mu$ (inersia/viskos)</li>
    <li>$Fr = V / \sqrt{g L}$ (inersia/gravitasi)</li>
    <li>$Ma = V / c$ (inersia/kompresibilitas)</li>
    <li>$We = \rho V^2 L / \sigma$ (inersia/tegangan permukaan)</li>
    <li>$Eu = \Delta p / (\rho V^2)$, $St = f L / V$, $Pr = \mu c_p / k$, $Kn = \lambda / L$, $Oh = \sqrt{We}/Re$, $Ca = \mu V / \sigma$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu tabel terpadu memudahkan insinyur mengenali bilangan mana yang perlu dibandingkan saat membaca literatur atau laporan pengujian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya acuan utama untuk $Re, Fr, Ma, We, Eu$ semuanya membandingkan gaya fisis terhadap gaya inersia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menguji semprotan mikro berkecepatan tinggi, kombinasi $(We, Re, Oh)$ segera dipilih; untuk gelombang laut dangkal, $(Fr, Re, We)$ menjadi pusat perhatian. Latihan: sebutkan bilangan mana yang murni merupakan sifat fluida tanpa $V$ maupun $L$! Jawaban: bilangan Prandtl ($Pr = \mu c_p / k$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan bilangan Rayleigh, Grashof, atau Biot (rumpun Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4>
  <p>Acuan cepat lintas seluruh Buku 06. Rujukan: White & Xue (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus tanpa mengetahui rasio gaya fisik di baliknya.</p>
</details>
<details>
<summary><h3>C. Daftar periksa perancangan eksperimen model skala</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.C: Memastikan model laboratorium benar-benar mewakili prototipe sebelum membangun perangkat uji. Batas: Tidak membahas penganggaran pengadaan sensor laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan model laboratorium benar-benar mewakili prototipe sebelum membangun perangkat uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan kesamaan geometrik termasuk kekasaran relatif $\varepsilon/D$</li>
    <li>Identifikasi bilangan dominan dan konflik (misal $Fr$ vs $Re$)</li>
    <li>Periksa rasio blokase ruang uji (terowongan angin $< 5\text{--}7\%$) atau kedalaman minimum air ($> 2$ cm)</li>
    <li>Siapkan rencana pengulangan minimal 3 titik kecepatan untuk cek kemandirian $Re$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah gambar desain atau membeli alat sebelum memverifikasi skala model berpotensi menghasilkan data tidak valid yang membuang anggaran laboratorium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat wajib: catat selalu rasio skala $\lambda_L$, fluida model ($\rho_m, \mu_m, T_m$), dan daftar bilangan yang tidak terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum mencetak model kapal $1:50$, periksa kedalaman air dan apakah $Re_m$ cukup tinggi untuk aliran turbulen; jika perlu, perbesar model menjadi $1:25$. Latihan: mengapa mencantumkan suhu fluida $T_m$ wajib di setiap log pengujian? Jawaban: karena viskositas air $\mu$ dapat turun hampir $20\%$ jika suhu naik $10\,^\circ$C!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penganggaran pengadaan sensor laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 10-12. Rujukan: Gerhart dkk. (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun model tanpa menghitung dulu kecepatan atau kedalaman uji yang diperlukan.</p>
</details>
<details>
<summary><h3>D. Glosarium istilah utama analisis dimensi (Indonesia-Inggris)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.D: Menyelaraskan istilah baku antara buku teks berbahasa Inggris dan literatur teknik Indonesia. Batas: Tidak menggantikan kamus besar teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan istilah baku antara buku teks berbahasa Inggris dan literatur teknik Indonesia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensional homogeneity / homogenitas dimensi</li>
    <li>Repeating variables / variabel berulang</li>
    <li>Geometric, kinematic, dynamic similitude / kesamaan geometrik, kinematik, dinamik</li>
    <li>Incomplete similarity / kesamaan tak lengkap</li>
    <li>Blockage ratio / rasio blokase</li>
    <li>Data collapse / penyatuan kurva data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemahaman istilah padanan membantu mahasiswa membaca jurnal internasional dan menyusun laporan teknik dalam Bahasa Indonesia baku yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujukan notasi: $\lambda_L = L_m/L_p$; $C_D = F_D/(\frac{1}{2}\rho V^2 A)$; $D_h = 4A/P_w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: istilah <em>scale distortion</em> merujuk pada pemakaian rasio skala vertikal berbeda dari horizontal pada model sungai ($\lambda_V > \lambda_H$). Latihan: apa padanan Inggris dari <em>kecepatan spesifik</em>? Jawaban: <em>specific speed</em> ($N_s$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kamus besar teknik mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi terminologi menuju Buku 07. Rujukan: Çengel & Cimbala (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan <em>bulk modulus</em> sebagai massa curah padahal artinya modulus kekakuan volume fluida.</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku 07 (Aliran Pipa: Laminar, Transisi, dan Turbulen)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.E: Menunjukkan bagaimana hasil utama Buku 06 langsung menjadi fondasi penuh Buku 07. Batas: Tidak membahas kehilangan minor katup/sambungan (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana hasil utama Buku 06 langsung menjadi fondasi penuh Buku 07.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan Reynolds ($Re_D$) menjadi penentu utama aliran laminar vs turbulen di pipa</li>
    <li>Kekasaran relatif ($\varepsilon/D$) dan faktor gesekan ($f$) membentuk diagram Moody</li>
    <li>Diameter hidraulik ($D_h = 4A/P_w$) memungkinkan teori pipa dipakai untuk saluran persegi dan anulus</li>
    <li>Hukum pangkat log-log memandu pemahaman korelasi Blasius dan Colebrook</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 07 akan mengambil pasangan gugus $(f, Re, \varepsilon/D)$ yang telah kita turunkan di Buku 06 dan membedah tuntas cara menghitung jatuh tekanan, profil kecepatan, serta kehilangan gesekan di dalam pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Transisi langsung: $\frac{\Delta p}{\rho V^2} = \frac{L}{D} \cdot \frac{f(Re, \varepsilon/D)}{2} \longrightarrow$ <strong>Buku 07</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aliran laminar pipa penuh ($Re < 2300$), nilai $f$ tepat $64/Re$ dan sama sekali tidak bergantung pada $\varepsilon/D$. Mengapa? Analisis lengkapnya dibahas di Buku 07! Latihan: tulis rumus jatuh tekanan Darcy-Weisbach dari ingatan! Jawaban: $\Delta p = f \frac{L}{D} \frac{\rho V^2}{2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kehilangan minor katup/sambungan (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 06 dan penghubung ke Buku 07. Rujukan: White & Xue (2021), Bab 5 & 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Masuk ke Buku 07 tanpa menguasai definisi $Re_D$, $D_h$, dan $f$.</p>
</details>
</details>
