<h1>Ruang Keadaan: Controllability, Observability, dan Pole Placement</h1>

<h2>Daftar Bab Buku 75</h2>

<p><strong>Batas Cakupan:</strong> Representasi ruang keadaan: controllable dan observable canonical form; uji controllability dan observability (kriteria Kalman); dekomposisi Kalman pengantar; state transition matrix dan penyelesaian persamaan keadaan; desain regulator dengan pole placement; observer Luenberger dan pemisahan prinsip; estimasi dan estimasi penuh; regulator otonom dan servo (tracking reference) pengantar; keterbatasan pengukuran (sensor minimal). TIDAK membahas kendali optimal LQR dan modern lanjutan (milik Buku 78 (Kontrol Mekatronika dan Robotika)), tidak membahas filter Kalman penuh (di luar cakupan seri ini), dan tidak membahas kendali sistem nonlinier (milik Buku 80 (Kontrol Mekatronika dan Robotika)).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ol>
  <li><strong>Kalman, R. E. (1960)</strong> — <em>On the General Theory of Control Systems</em>. IFAC Proceedings Volumes, 1(1), 491–502. DOI: https://doi.org/10.1016/S1474-6670(17)70094-8</li>
  <li><strong>Luenberger, D. G. (1971)</strong> — <em>An Introduction to Observers</em>. IEEE Transactions on Automatic Control, 16(6), 596–602. DOI: https://doi.org/10.1109/TAC.1971.1099826</li>
  <li><strong>Ogata, K. (2009/2022)</strong> — <em>Modern Control Engineering</em> (5th ed.). Pearson. ISBN-13: 978-0136156734 / 978-0137551064. URL: https://www.pearson.com/en-us/pearsonplus/p/9780137551064</li>
  <li><strong>Åström, K. J., &amp; Murray, R. M. (2021)</strong> — <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press. ISBN-13: 978-0691193984. URL: https://fbswiki.org/wiki/index.php/Feedback_Systems:_An_Introduction_for_Scientists_and_Engineers</li>
  <li><strong>Chen, C.-T. (2013/2020)</strong> — <em>Linear System Theory and Design</em> (4th ed.). Oxford University Press. ISBN-13: 978-0199964543 / e-book 978-0197545942. URL: https://global.oup.com/ushe/product/linear-system-theory-and-design-9780197545942</li>
  <li><strong>Dorf, R. C., &amp; Bishop, R. H. (2022)</strong> — <em>Modern Control Systems</em> (14th ed.). Pearson. ISBN-13: 978-0137307098. URL: https://www.pearson.com/en-us/subject-catalog/p/modern-control-systems/P200000003484/9780137307098</li>
</ol>

<details>
<summary><h2>Bab 1: Fondasi Representasi Ruang Keadaan dan Batas Disiplin</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan konsep keadaan internal (state), struktur matriks sistem linear tak-ubah waktu (LTI), pemodelan sistem mekanis-elektromekanis, konversi terhadap fungsi alih, serta batas disiplin buku terhadap kendali optimal dan nonlinier.</p>

  <details>
  <summary><h3>A. Peta Konsep Kendali Modern Berbasis Ruang Keadaan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan transisi dari pendekatan input-output klasik ke deskripsi internal (A, B, C, D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan analisis frekuensi klasik dan representasi ruang keadaan serta memetakan alur buku dari pemodelan hingga regulator-observer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan fungsi alih untuk kondisi awal tak-nol dan sistem MIMO.</li>
    <li>Konsep keadaan sebagai ringkasan minimal sejarah masa lalu sistem.</li>
    <li>Alur kerja: pemodelan, sifat struktural (controllability/observability), pole placement, dan observer.</li>
    <li>Kedudukan Bab 1–19 dalam rumpun Teori Sistem Kendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor keadaan x(t) ∈ R^n; masukan u(t) ∈ R^m; keluaran y(t) ∈ R^p; matriks dinamika A ∈ R^(n×n), masukan B ∈ R^(n×m), keluaran C ∈ R^(p×n), dan umpan-maju D ∈ R^(p×m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan ruang keadaan LTI kontinu: dx/dt = A x(t) + B u(t) dan y(t) = C x(t) + D u(t). Prosedur identifikasi: (1) tetapkan variabel penyimpan energi; (2) tulis hukum fisika orde satu; (3) susun matriks A, B, C, D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pegas-massa tanpa redaman m·y'' + k·y = u dengan m = 2 kg dan k = 8 N/m, pilih x1 = y dan x2 = y'. Diperoleh x1' = x2 dan x2' = -4 x1 + 0,5 u, sehingga A = [[0, 1], [-4, 0]] dan B = [[0], [0,5]]. Latihan: tuliskan A, B, C jika sensor hanya mengukur kecepatan y'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sistem LTI berdimensi hingga (finite-dimensional); sistem parameter terdistribusi (PDE) tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: kalkulus diferensial dan aljabar linear dasar. Menghubungkan langsung ke Bab 1B (pemilihan variabel keadaan). Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dimensi n sama dengan jumlah sensor atau jumlah aktuator, padahal n ditentukan oleh jumlah elemen penyimpan energi independen.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan Variabel Keadaan pada Sistem Mekanik dan Motor DC</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan sistem fisika nyata (massa-pegas-peredam dan motor DC jangkar) ke bentuk ruang keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan matriks (A, B, C, D) dari persamaan diferensial translasi, rotasi, dan motor DC dengan satuan SI konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel energi kinetik dan potensial pada sistem mekanik (posisi, kecepatan).</li>
    <li>Dinamika arus jangkar dan kecepatan sudut pada motor DC berpenggerak tegangan.</li>
    <li>Pemeriksaan konsistensi dimensi satuan pada setiap entri matriks.</li>
    <li>Pengaruh pilihan koordinat keadaan terhadap bentuk matriks (tidak unik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa m (kg), konstanta pegas k (N/m), peredam c (N·s/m), inersia J (kg·m^2), gesekan b (N·m·s/rad), resistansi R (Ω), induktansi L (H), konstanta torsi/back-EMF K_t = K_e (N·m/A atau V·s/rad).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk motor DC dengan state x = [θ, ω, i]^T dan input u = v_a: dθ/dt = ω; dω/dt = -(b/J)ω + (K_t/J)i; di/dt = -(K_e/L)ω - (R/L)i + (1/L)v_a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika J = 0,01 kg·m^2, b = 0,1 N·m·s/rad, K_t = K_e = 0,01, R = 1 Ω, L = 0,5 H, maka A baris-2 adalah [0, -10, 1] dan baris-3 adalah [0, -0,02, -2], serta B = [0, 0, 2]^T. Latihan: hitung ulang B jika input adalah tegangan yang dikuatkan penguat gain 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan motor linear tanpa saturasi magnetik, backlash gear, maupun dead-zone gesekan statis.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konvensi variabel Bab 1A; menjadi plant uji utama untuk Bab 7, Bab 12, dan Bab 15. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 3 &amp; 9; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan satuan derajat dengan radian saat menuliskan K_e dan posisi sudut θ dalam satu matriks A.</p>
  </details>

  <details>
  <summary><h3>C. Linearisasi Lokal Sistem Nonlinier di Sekitar Titik Kesetimbangan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan penurunan matriks Jacobian (A, B, C, D) agar metode linear dapat dipakai secara lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung titik setimbang dan matriks Jacobian sistem mekanik nonlinier sederhana seperti pendulum terbalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat titik kesetimbangan f(x_e, u_e) = 0.</li>
    <li>Ekspansi deret Taylor orde pertama dan variabel deviasi δx = x - x_e.</li>
    <li>Pembentukan matriks Jacobian A = ∂f/∂x dan B = ∂f/∂u di (x_e, u_e).</li>
    <li>Rentang validitas aproksimasi linear sudut kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi δx = x - x_e, δu = u - u_e; matriks Jacobian A = [∂f_i/∂x_j]|_(x_e,u_e) dan B = [∂f_i/∂u_j]|_(x_e,u_e).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) selesaikan f(x_e, u_e) = 0; (2) turunkan parsial tiap persamaan terhadap semua x_j dan u_k; (3) evaluasi di (x_e, u_e) sehingga d(δx)/dt ≈ A δx + B δu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendulum m·l^2·θ'' + m·g·l·sin(θ) = τ dengan g = 10 m/s^2, l = 1 m, m = 1 kg di titik atas θ_e = π, ω_e = 0, τ_e = 0. Karena cos(π) = -1, diperoleh A = [[0, 1], [10, 0]] dan B = [[0], [1]] (tak stabil, pole ±√10 ≈ ±3,162). Latihan: linearisasi di titik bawah θ_e = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali nonlinier global, sliding mode, maupun feedback linearization (domain Buku 80).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1B untuk plant nyata yang nonlinier; dipakai pada contoh regulator Bab 11–12. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung pole di titik atas menggunakan sin(θ) ≈ θ (tanda negatif) alih-alih evaluasi Jacobian di θ = π yang memberi tanda positif.</p>
  </details>

  <details>
  <summary><h3>D. Konversi dari Ruang Keadaan ke Fungsi Alih dan Sebaliknya</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan deskripsi domain waktu (A, B, C, D) dengan domain Laplace G(s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan G(s) = C(sI - A)^(-1)B + D dan memeriksa kemungkinan pembatalan pole-zero.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi Laplace persamaan ruang keadaan dengan kondisi awal nol.</li>
    <li>Identitas G(s) = C·adj(sI - A)·B / det(sI - A) + D.</li>
    <li>Polinomial karakteristik det(sI - A) sebagai penyebut potensial G(s).</li>
    <li>Fenomena pole-zero cancellation yang menyembunyikan mode tak terkendali/tak teramati.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolvent Φ(s) = (sI - A)^(-1); polinomial karakteristik Δ(s) = det(sI - A); fungsi alih matriks G(s) ∈ C^(p×m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 2, (sI - A)^(-1) = (1/det(sI - A)) · [[s - a22, a12], [a21, s - a11]]. Kalikan C dari kiri dan B dari kanan lalu tambahkan D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[0], [1]], C = [1, 0], D = 0. det(sI - A) = s^2 + 3s + 2. Baris-1 dari adj(sI - A) adalah [s+3, 1], dikali B memberi 1, sehingga G(s) = 1/(s^2 + 3s + 2). Latihan: hitung G(s) jika C = [1, 1] dan periksa pembatalan dengan s + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sistem LTI dengan kondisi awal nol saat membentuk G(s).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar untuk memahami bentuk kanonik di Bab 2–3 serta dekomposisi Kalman di Bab 10. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 2; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap akar det(sI - A) pasti muncul sebagai pole G(s), padahal pembatalan pole-zero dapat menghilangkannya dari G(s).</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan Representasi Input-Output dan Urgensi Deskripsi Internal</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kasus konkret ketika G(s) stabil (BIBO) tetapi mode internal meledak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kestabilan internal (asymptotic stability dari eigen A) dan kestabilan eksternal BIBO dari pole G(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kestabilan internal: seluruh Re(λ_i(A)) &lt; 0.</li>
    <li>Definisi kestabilan BIBO: seluruh pole G(s) (setelah reduksi) di LHP.</li>
    <li>Mengapa pembatalan pole-zero di RHP berbahaya pada implementasi nyata.</li>
    <li>Peran realisasi minimal (simultaneously controllable &amp; observable).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eigenvalue λ_i(A) memenuhi det(λ_i I - A) = 0; BIBO berarti setiap input terbatas menghasilkan output terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) hitung himpunan λ(A); (2) hitung G(s) dan sederhanakan faktor bersama; (3) bandingkan derajat penyebut G(s) dengan n. Jika derajat &lt; n dan mode yang batal punya Re(λ) ≥ 0, sistem BIBO stabil tetapi tidak stabil secara internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = diag(1, -2), B = [0, 1]^T, C = [1, 1], D = 0. Maka G(s) = 1/(s + 2) tampak stabil BIBO, tetapi mode λ = +1 tumbuh seperti e^(t) untuk kondisi awal x1(0) ≠ 0. Latihan: beri syarat pada B dan C agar sistem tersebut stabil internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kriteria kestabilan Lyapunov umum tidak diperdalam karena berfokus pada sistem LTI.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi uji Kalman di Bab 7 dan Bab 9 serta dekomposisi Bab 10. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 5; Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kestabilan mesin hanya dari respons step input-output tanpa memeriksa mode internal yang mungkin memicu kejenuhan aktuator atau kerusakan mekanis.</p>
  </details>

  <details>
  <summary><h3>F. Batas Cakupan Buku terhadap LQR, Filter Kalman, dan Kendali Nonlinier</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan garis batas yang tegas terhadap buku tetangga pada rumpun Teori Sistem Kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi masalah mana yang diselesaikan dengan pole placement/observer Luenberger dan mana yang memerlukan LQR, filter Kalman, atau kendali nonlinier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pemilihan pole langsung (Buku 75) vs minimisasi indeks biaya kuadratik LQR (Buku 78).</li>
    <li>Perbedaan observer Luenberger deterministik (Buku 75) vs filter Kalman stokastik berbasis kovarians Q/R.</li>
    <li>Asumsi linearitas LTI pada Buku 75 vs kendali nonlinier (Buku 80).</li>
    <li>Checklist pemilihan metode kendali sesuai sifat plant.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuadratik J = ∫(x^T Q x + u^T R u)dt hanya dirujuk sebagai pembeda konseptual; tidak dihitung pada Buku 75.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan: (1) apakah model LTI valid di daerah kerja? Jika tidak → Buku 80; (2) apakah noise proses/sensor dominan stokastik dan kovarians diketahui? Jika ya → filter Kalman; (3) apakah prioritas utama optimalitas energi-galat? Jika ya → Buku 78 (LQR); jika penempatan kutub deterministik mencukupi → Buku 75.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perancangan suspensi aktif kendaraan untuk spesifikasi settling time 0,4 s dan overshoot &lt; 10% pada model 2-DOF linear diselesaikan di Buku 75 dengan pole placement dan observer orde penuh. Latihan: klasifikasikan 3 skenario industri ke Buku 75, Buku 78, atau Buku 80.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Riccati aljabar maupun pembaruan kovarians Kalman.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan konsisten dengan daftar pustaka dan buku tetangga Buku 78 &amp; 80. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merancang filter Kalman dengan menebak gain observer Luenberger tanpa model kovarians noise yang sahih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk Kanonik Terkendali (Controllable Canonical Form)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan struktur matriks companion untuk bentuk kanonik terkendali (CCF), prosedur transformasi dari fungsi alih maupun dari ruang keadaan umum terkendali, serta kegunaannya dalam menyederhanakan pole placement.</p>

  <details>
  <summary><h3>A. Struktur Matriks Companion dan Polinomial Karakteristik</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan anatomi matriks companion bawah dan vektor input tunggal pada CCF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca koefisien polinomial karakteristik langsung dari baris terakhir matriks A_c pada CCF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk companion bawah dengan superdiagonal 1.</li>
    <li>Baris terakhir memuat negatif koefisien polinomial karakteristik [-a_n, ..., -a_1].</li>
    <li>Vektor masukan B_c = [0, 0, ..., 1]^T.</li>
    <li>Vektor keluaran C_c memuat koefisien pembilang (b_n - a_n b_0, ...).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ(s) = s^n + a_1 s^(n-1) + ... + a_(n-1) s + a_n; matriks A_c ∈ R^(n×n); B_c ∈ R^(n×1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari G(s) = (b_0 s^n + b_1 s^(n-1) + ... + b_n) / (s^n + a_1 s^(n-1) + ... + a_n), bentuk D = b_0 dan C_c = [b_n - a_n b_0, ..., b_1 - a_1 b_0].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (2s + 5)/(s^2 + 3s + 2) → a_1 = 3, a_2 = 2, b_0 = 0, b_1 = 2, b_2 = 5. Jadi A_c = [[0, 1], [-2, -3]], B_c = [[0], [1]], C_c = [5, 2], D = 0. Latihan: turunkan CCF untuk G(s) = (s^2 + 4s + 1)/(s^2 + 5s + 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kasus SISO proper (derajat pembilang ≤ derajat penyebut).</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari konversi Bab 1D; menjadi landasan Bab 12 (pole placement). Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan suku a_i·b_0 saat fungsi alih bersifat bi-proper (derajat pembilang sama dengan derajat penyebut).</p>
  </details>

  <details>
  <summary><h3>B. Realisasi CCF dari Fungsi Alih dengan Turunan Masukan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan metode variabel antara (dummy variable) untuk menghindari turunan input eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merealisasikan fungsi alih berorde-3 menjadi diagram blok integrator dan matriks CCF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan blok 1/Δ(s) dan blok pembilang N(s).</li>
    <li>Penentuan x_1 sebagai keluaran rantai integrator paling akhir.</li>
    <li>Kaitan x_(i+1) = dx_i/dt hingga persamaan baris terakhir.</li>
    <li>Verifikasi kembali dengan rumus G(s) = C_c(sI - A_c)^(-1)B_c + D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel antara z(t) memenuhi Δ(D) z = u, y = N(D) z dengan operator diferensial D = d/dt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bagi pembilang dan penyebut dengan pangkat s tertinggi; (2) definisikan x_1 = z, x_2 = z', ..., x_n = z^(n-1); (3) susun persamaan x' dan y dalam matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (s + 4)/(s^3 + 6s^2 + 11s + 6) memberi A_c baris-3 = [-6, -11, -6], B_c = [0, 0, 1]^T, C_c = [4, 1, 0]. Cek: pembilang y = 4x_1 + x_2 = z' + 4z. Latihan: gambar rantai 3 integrator dan umpan balik koefisiennya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem MIMO multi-indeks Kronecker.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 2A ke orde lebih tinggi; dipakai lagi pada pembandingan dengan OCF di Bab 3. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan koefisien a_1, ..., a_n dengan urutan terbalik (a_1 di kolom pertama bukan kolom terakhir).</p>
  </details>

  <details>
  <summary><h3>C. Transformasi dari Ruang Keadaan Umum ke CCF</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan matriks transformasi T = C_o · W sehingga x = T z menghasilkan bentuk CCF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung matriks transformasi T dari (A, B) sembarang yang terkendali menuju (A_c, B_c).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu dan cukup eksistensi CCF: rank matriks controllability C_o = n.</li>
    <li>Konstruksi matriks W dari koefisien polinomial karakteristik a_1, ..., a_(n-1).</li>
    <li>Rumus A_c = T^(-1) A T, B_c = T^(-1) B, C_c = C T.</li>
    <li>Mengapa metode ini menyederhanakan perhitungan gain K.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_o = [B, AB, ..., A^(n-1)B]; matriks simetris Toeplitz atas W ∈ R^(n×n) dengan elemen sudut bawah kanan 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 2: W = [[a_1, 1], [1, 0]], sehingga T = C_o W. Inversi T hanya sah jika det(C_o) ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[-1, 0], [1, -2]], B = [[1], [0]]. Δ(s) = s^2 + 3s + 2 (a_1 = 3). C_o = [[1, -1], [0, 1]]. W = [[3, 1], [1, 0]]. T = [[2, 1], [1, 0]]. T^(-1) = [[0, 1], [1, -2]]. Hasil: B_c = T^(-1)B = [[0], [1]], A_c = [[0, 1], [-2, -3]]. Latihan: verifikasi T^(-1) A T.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika sistem tidak sepenuhnya terkendali (det(C_o) = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada pembuktian metode transformasi pole placement Bab 12B. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan perkalian menjadi T^(-1) A T saat seharusnya menggunakan definisi x = T z atau sebaliknya z = T x.</p>
  </details>

  <details>
  <summary><h3>D. Interpretasi Fisik dan Keunggulan Analitik CCF</h3></summary>

  <p><strong>Catatan:</strong> Membahas mengapa CCF jarang sama dengan variabel sensor fisik namun unggul untuk sintesis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai trade-off antara kemudahan sintesis CCF dan keterbacaan fisik state asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>State CCF bersifat matematis abstrak dan tidak selalu dapat diukur langsung.</li>
    <li>Kemudahan penempatan pole dengan pengurangan koefisien baris terakhir: a_i,baru = a_i + k_i.</li>
    <li>Kepekaan numerik koefisien polinomial orde tinggi (ilustrasi Wilkinson).</li>
    <li>Kapan tetap mempertahankan state fisik dibanding transformasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan umpan balik z-koordinat K_c = [α_n - a_n, ..., α_1 - a_1] dengan polinomial target α(s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur kondisi matriks transformasi κ(T) = ||T|| · ||T^(-1)||. Bila κ(T) besar (mis. &gt; 10^4), hindari konversi CCF numerik eksplisit dan gunakan metode numerik Schur/place.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Bab 2C, jika target pole s = -2 ± j2 → α(s) = s^2 + 4s + 8 (α_1 = 4, α_2 = 8). Di koordinat CCF, K_c = [8-2, 4-3] = [6, 1]. Transformasi balik K = K_c T^(-1) = [1, 4]. Latihan: cek eigen dari A - BK.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma numerik QR/Schur (Kautsky-Nichols-Van Dooren) secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju Bab 12A–12C (Ackermann). Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan koordinat CCF sebagai variabel state akhir pada firmware tertanam berpresisi float32 untuk sistem orde &gt; 6.</p>
  </details>

  <details>
  <summary><h3>E. Pengondisian Numerik dan Batas Penerapan CCF</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahaya pembulatan numerik pada polinomial karakteristik orde tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ill-conditioning matriks C_o dan memilih skala waktu atau satuan untuk memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu ill-conditioning: perbedaan skala waktu mode cepat dan lambat (stiffness).</li>
    <li>Dampak pangkat tinggi A^(n-1) B pada kehilangan rank numerik.</li>
    <li>Strategi penskalaan waktu τ = ω_c t dan normalisasi satuan.</li>
    <li>Indikator kapan beralih dari CCF ke perhitungan berbasis eigenvalue.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Angka kondisi κ_2(M) = σ_max(M) / σ_min(M); singular values σ_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit numerik: (1) hitung rasio skala waktu max|λ|/min|λ|; (2) periksa κ(C_o); (3) lakukan penskalaan diagonal D_s^(-1) A D_s sebelum transformasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tinjau A = diag(−1, −1000) dan B = [1, 1]^T (λ_1 = −1 rad/s, λ_2 = −1000 rad/s). Sebelum penskalaan, C_o = [B, AB] = [[1, −1], [1, −1000]] memiliki bilangan kondisi κ_2(C_o) ≈ 1.001,00 dan |det(C_o)| = 999. Dengan penskalaan waktu τ = 100 t (d/dt = 100 d/dτ), diperoleh A_τ = A/100 = diag(−0,01, −10) dan B_τ = B/100 = [0,01, 0,01]^T sehingga C_o,τ = [[0,01, −0,0001], [0,01, −0,1]] memiliki κ_2(C_o,τ) ≈ 10,11 (turun hampir 100 kali lipat). Dengan skala τ = 1.000 t dan penskalaan masukan ū = u/1.000 (B̄ = [1, 1]^T), κ_2 turun lagi menjadi ≈ 2,62. Latihan: hitung κ_2(C_o) dan det(C_o) untuk skala waktu τ = 31,6 t (≈ √1.000 t).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnostik skala dasar, bukan analisis galat mundur (backward error analysis) formal.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan keterbatasan uji Kalman numerik pada Bab 7D. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 4; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sistem tak terkendali hanya karena determinan C_o kecil (mis. 10^-12) akibat perbedaan satuan millimeter vs kilometer.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk Kanonik Teramati (Observable Canonical Form) dan Dualitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bentuk kanonik teramati (OCF) sebagai pasangan dual dari CCF, penurunan transformasi dari sistem umum yang teramati, serta prinsip dualitas Kalman.</p>

  <details>
  <summary><h3>A. Struktur Matriks Observable Canonical Form</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan susunan kolom terakhir pada A_o dan vektor keluaran C_o = [0, ..., 0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis matriks (A_o, B_o, C_o, D) langsung dari koefisien fungsi alih G(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Subdiagonal bernilai 1 dan kolom terakhir memuat [-a_n, ..., -a_1]^T.</li>
    <li>Vektor keluaran C_o = [0, 0, ..., 1].</li>
    <li>Vektor masukan B_o memuat [b_n - a_n b_0, ..., b_1 - a_1 b_0]^T.</li>
    <li>Hubungan transpos langsung: A_o = A_c^T, B_o = C_c^T, C_o = B_c^T.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_o ∈ R^(n×n), B_o ∈ R^(n×1), C_o ∈ R^(1×n); D = b_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 2, G(s) = (b_1 s + b_2)/(s^2 + a_1 s + a_2): A_o = [[0, -a_2], [1, -a_1]], B_o = [[b_2], [b_1]], C_o = [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (2s + 5)/(s^2 + 3s + 2) → A_o = [[0, -2], [1, -3]], B_o = [[5], [2]], C_o = [0, 1], D = 0. Cek: x_2 = y, x_2' = x_1 - 3x_2 + 2u, x_1' = -2x_2 + 5u. Latihan: turunkan OCF untuk G(s) = (3s^2 + 2s + 1)/(s^2 + 4s + 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada fungsi alih SISO proper.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung dari Bab 2A; dipakai dalam sintesis observer Bab 15. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira output y berada di state pertama x_1, padahal pada bentuk kolom terakhir y = x_n.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip Dualitas Kalman antara (A, B) dan (A^T, C^T)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan korespondensi struktural antara controllability dan observability.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah setiap teorema atau rumus pole placement menjadi rumus desain observer melalui dualitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sistem dual: A_d = A^T, B_d = C^T, C_d = B^T.</li>
    <li>Ekuivalensi rank: O_b(A, C)^T = C_o(A^T, C^T).</li>
    <li>Ekuivalensi nilai eigen: eig(A - L C) = eig(A^T - C^T L^T).</li>
    <li>Penghematan alat hitung: satu algoritma pole placement melayani desain K dan L.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks observability O_b = [C; CA; ...; CA^(n-1)]; sistem dual (A^T, C^T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain dual: (1) bentuk A_d = A^T, B_d = C^T; (2) cari K_d sehingga eig(A_d - B_d K_d) = pole observer target; (3) tetapkan L = K_d^T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika A = [[0, 1], [-2, -3]], C = [1, 0], maka A_d = [[0, -2], [1, -3]], B_d = [[1], [0]]. Mencari L agar eig(A - LC) = {-5, -6} (s^2 + 11s + 30) setara mencari K_d agar eig(A_d - B_d K_d) = {-5, -6}. Latihan: buktikan det(sI - (A - LC)) = det(sI - (A^T - C^T L^T)).</p>
  <h4>Batas Cakupan</h4>
  <p>Dualitas hanya berlaku pada sifat struktural linear (bukan noise atau saturasi aktuator fisik).</p>
  <h4>Keterkaitan</h4>
  <p>Landasan langsung bagi Bab 9 (observability) dan Bab 15 (observer Luenberger). Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Luenberger (1971), IEEE TAC 16(6), hlm. 596–602; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mentranspos hasil akhir K_d sehingga dimensi L salah (baris alih-alih kolom).</p>
  </details>

  <details>
  <summary><h3>C. Transformasi dari Ruang Keadaan Umum ke OCF</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan matriks transformasi P = W O_b untuk membawa sistem teramati ke OCF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung matriks transformasi yang memetakan (A, C) umum ke (A_o, C_o).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat eksistensi: rank matriks observability O_b = n.</li>
    <li>Penggunaan matriks W yang sama dengan Bab 2C (dari koefisien polinomial karakteristik).</li>
    <li>Perhitungan A_o = P A P^(-1) dan C_o = C P^(-1).</li>
    <li>Verifikasi bahwa OCF memudahkan penempatan pole observer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>O_b ∈ R^(n×n) (SISO); P = W O_b dengan W simetris koefisien Δ(s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung Δ(s) dan susun W; (2) bentuk O_b dan cek det(O_b) ≠ 0; (3) hitung P = W O_b sehingga z = P x dan A_o = P A P^(-1), C_o = C P^(-1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], C = [1, 0], Δ(s) = s^2 + 3s + 2 (a_1 = 3). O_b = [[1, 0], [0, 1]] = I, W = [[3, 1], [1, 0]]. Maka P = W, P^(-1) = [[0, 1], [1, -3]], dan A_o = P A P^(-1) = [[0, -2], [1, -3]], C_o = C P^(-1) = [0, 1]. Latihan: uji dengan C = [0, 1] pada A yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila sistem sepenuhnya teramati.</p>
  <h4>Keterkaitan</h4>
  <p>Cerminan Bab 2C untuk sistem teramati; dipakai pada desain observer Bab 15B. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus transformasi CCF tanpa melakukan transpos terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan CCF versus OCF untuk Implementasi</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan CCF dan OCF secara berdampingan pada aspek sensor, umpan balik, dan visualisasi sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih realisasi kanonik yang tepat untuk simulasi, desain K, atau desain L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CCF: baris terakhir memuat a_i, B sederhana → ideal untuk K.</li>
    <li>OCF: kolom terakhir memuat a_i, C sederhana → ideal untuk L.</li>
    <li>Keduanya menghasilkan fungsi alih G(s) identik dan nilai eigen sama.</li>
    <li>Perilaku berbeda saat terjadi galat kuantisasi atau kondisi awal tak nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi transfer function: C_c(sI - A_c)^(-1)B_c = C_o(sI - A_o)^(-1)B_o.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: gunakan CCF untuk penurunan simbolik state feedback K; gunakan OCF untuk penurunan simbolik observer gain L; gunakan koordinat fisik untuk antarmuka sensor/aktuator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada G(s) = 1/(s^2 + 3s + 2), baik CCF maupun OCF memiliki eigen {-1, -2}. Pada CCF, K_c langsung menggeser baris-2; pada OCF, L_o langsung menggeser kolom-2. Latihan: tunjukkan entri mana dari A_o yang berubah saat dikurangi L_o C_o.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk kanonik Kalman-Gilbert atau lattice digital filter.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2 dan Bab 3 sebelum masuk ke bentuk diagonal/Jordan di Bab 4. Sumber: Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 3; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengubah realisasi dari CCF ke OCF dapat memperbaiki keterkendalian atau keteramatan sistem.</p>
  </details>

  <details>
  <summary><h3>E. Realisasi Non-Minimal dan Gejala Pembatalan dalam Bentuk Kanonik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan apa yang terjadi saat fungsi alih disusun dari sistem yang memiliki pembatalan pole-zero.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa realisasi CCF dari G(s) tereduksi dapat kehilangan informasi mode tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika G(s) sudah dibatalkan, realisasi CCF memiliki orde r &lt; n (minimal).</li>
    <li>Jika G(s) belum dibatalkan, realisasi CCF bersifat controllable tetapi tidak observable.</li>
    <li>Sebaliknya, realisasi OCF dari G(s) tak tereduksi bersifat observable tetapi tidak controllable.</li>
    <li>Uji cepat dengan memeriksa rank C_o dan O_b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde minimal n_min ≤ n; derajat McMillan untuk SISO sama dengan derajat penyebut setelah reduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat CCF dari G(s) = (s+1)/((s+1)(s+2)); (2) hitung rank O_b. Jika rank O_b &lt; n, terdapat mode yang tak terlihat di keluaran y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (s+1)/(s^2 + 3s + 2). Realisasi CCF memberi A_c = [[0, 1], [-2, -3]], B_c = [[0], [1]], C_c = [1, 1]. Matriks O_b = [[1, 1], [-2, -2]] memiliki det = 0 (rank 1 &lt; 2)! Artinya mode λ = -1 tidak teramati. Latihan: buat OCF untuk G(s) yang sama dan buktikan rank C_o = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis hanya pada SISO; kasus MIMO ditangani secara pengantar pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Pintu masuk langsung menuju Dekomposisi Kalman Bab 10. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 4–5; Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan CCF sebagai jaminan otomatis bahwa sistem sekaligus controllable dan observable.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Bentuk Diagonal, Bentuk Jordan, dan Transformasi Similaritas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan invariansi spektral di bawah transformasi similaritas, dekomposisi eigen (diagonal) untuk nilai eigen berbeda, serta bentuk blok Jordan untuk nilai eigen berulang.</p>

  <details>
  <summary><h3>A. Transformasi Similaritas dan Invarian Sistem</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perubahan basis koordinat state x = P z tanpa mengubah dinamika input-output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat-sifat yang invarian di bawah transformasi similaritas tak-singular P.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi (Ā, B̄, C̄, D̄) = (P^(-1) A P, P^(-1) B, C P, D).</li>
    <li>Invarian: eigenvalue, determinan, trace, polinomial karakteristik, dan G(s).</li>
    <li>Invarian struktural: rank C_o dan rank O_b tidak berubah.</li>
    <li>Koordinat baru hanya mengubah cara internal mempresentasikan energi yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P ∈ R^(n×n) dengan det(P) ≠ 0; kesamaan spektral eig(P^(-1) A P) = eig(A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti singkat G(s): C P (sI - P^(-1)AP)^(-1) P^(-1) B = C P [P^(-1)(sI - A)P]^(-1) P^(-1) B = C(sI - A)^(-1)B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], P = [[1, 1], [-1, -2]] (det P = -1). P^(-1) = [[2, 1], [-1, -1]]. Diperoleh Ā = P^(-1) A P = diag(-1, -2). Periksa: trace(A) = -3 = trace(Ā); det(A) = 2 = det(Ā). Latihan: hitung B̄ dan C̄ jika B = [0, 1]^T dan C = [1, 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi terbatas pada matriks P konstan (sistem LTI).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar matematis untuk Bab 2C, Bab 3C, Bab 5B, dan Bab 10. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 2; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transformasi similaritas mengubah respons step y(t) untuk input u(t) dan kondisi awal yang berkorespondensi.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk Diagonal (Modal Form) untuk Nilai Eigen Berbeda</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan dinamika sistem berorde-n menjadi n persamaan orde-1 yang saling bebas (decoupled).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca langsung mode mana yang terkendali dan teramati dari baris B̄ dan kolom C̄ pada bentuk diagonal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks modal P = [v_1, v_2, ..., v_n] berisi eigenvector kanan.</li>
    <li>Bentuk Ā = diag(λ_1, ..., λ_n) sehingga setiap mode berkembang sebagai e^(λ_i t).</li>
    <li>Uji modal cepat: mode i terkendali iff baris ke-i dari B̄ ≠ 0.</li>
    <li>Uji modal cepat: mode i teramati iff kolom ke-i dari C̄ ≠ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A v_i = λ_i v_i; matriks diagonal Λ = diag(λ_1, ..., λ_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari n eigenvalue berbeda; (2) cari n eigenvector independen; (3) susun P, hitung B̄ = P^(-1) B dan C̄ = C P; (4) periksa entri nol pada B̄ dan C̄.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan Bab 4A dengan B = [0, 1]^T, C = [1, 0]: B̄ = P^(-1)B = [1, -1]^T dan C̄ = CP = [1, 1]. Karena tidak ada nol di B̄ maupun C̄, kedua mode λ = -1 dan λ = -2 sepenuhnya terkendali dan teramati. Latihan: tentukan C baru agar mode λ = -2 tidak teramati.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya langsung berlaku jika A dapat didiagonalisasi (nilai eigen berbeda atau eigenvector lengkap).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan intuitif uji PBH (Bab 8A) dan matriks transisi diagonal (Bab 5B). Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis matriks P dengan eigenvector sebagai baris alih-alih kolom.</p>
  </details>

  <details>
  <summary><h3>C. Bentuk Kanonik Diagonal untuk Nilai Eigen Kompleks Konjugat</h3></summary>

  <p><strong>Catatan:</strong> Menghindari bilangan kompleks dalam simulasi real menggunakan blok 2×2 real-modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah pasangan eigen kompleks σ ± jω menjadi blok real [[σ, ω], [-ω, σ]].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan menghindari aritmetika kompleks pada implementasi kontroler tertanam.</li>
    <li>Konstruksi basis real dari Re(v) dan Im(v).</li>
    <li>Struktur blok rotasi-redaman [[σ, ω], [-ω, σ]].</li>
    <li>Frekuensi osilasi alami dan selubung peluruhan e^(σt).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λ = σ ± jω, eigenvector kompleks v = v_r + j v_i; matriks transformasi real P_r = [v_r, v_i].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari A(v_r + j v_i) = (σ + jω)(v_r + j v_i), samakan bagian real dan imajiner: A v_r = σ v_r - ω v_i dan A v_i = ω v_r + σ v_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-5, -2]] memiliki eigen -1 ± j2 (σ = -1, ω = 2). Untuk λ = -1 + j2, eigenvector v = [1, -1 + j2]^T → v_r = [1, -1]^T, v_i = [0, 2]^T. Maka P_r^(-1) A P_r = [[-1, 2], [-2, -1]]. Latihan: verifikasi perkalian P_r^(-1) A P_r secara manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi orde model (balanced truncation).</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah pemahaman osilasi teredam pada respons bebas Bab 5. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif antara dua entri off-diagonal sehingga blok tidak mencerminkan rotasi kompleks yang benar.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk Jordan untuk Nilai Eigen Berulang (Defective Matrix)</h3></summary>

  <p><strong>Catatan:</strong> Menangani kasus ketika jumlah eigenvector independen kurang dari multiplisitas aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk rantai eigenvector tergeneralisasi dan menuliskan blok Jordan 2×2 atau 3×3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan multiplisitas aljabar (MA) dan multiplisitas geometris (MG).</li>
    <li>Definisi eigenvector tergeneralisasi: (A - λI) v_2 = v_1.</li>
    <li>Struktur blok Jordan dengan superdiagonal 1.</li>
    <li>Konsekuensi suku sekuler t·e^(λt) pada respons waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok Jordan J_k(λ) berukuran k×k dengan diagonal λ dan superdiagonal 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk blok 2×2: (1) cari v_1 ≠ 0 dengan (A - λI) v_1 = 0; (2) selesaikan (A - λI) v_2 = v_1; (3) bentuk P = [v_1, v_2] sehingga P^(-1) A P = [[λ, 1], [0, λ]].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[-2, 1], [0, -2]] sudah dalam bentuk Jordan dengan λ = -2 (MA = 2, MG = 1). Eksponensialnya memuat entri off-diagonal t·e^(-2t). Uji controllability: B = [b_1, b_2]^T terkendali iff b_2 ≠ 0 (entri baris terakhir blok!). Latihan: cari matriks B yang membuat sistem ini tak terkendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas blok Jordan dasar hingga orde 3; pembuktian umum teori matriks Jordan berada di luar fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Dibutuhkan langsung pada Bab 5B (menghitung e^(Jt)) dan uji PBH Bab 8A. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 2; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap sistem dengan nilai eigen berulang otomatis berbentuk blok Jordan nontrivial, padahal matriks diagonal λI tetap memiliki MG = MA.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria Keterkendalian dan Keteramatan pada Bentuk Jordan</h3></summary>

  <p><strong>Catatan:</strong> Menyimpulkan syarat visual cepat untuk multi-blok Jordan yang memiliki eigenvalue sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa controllability dan observability secara langsung dari baris terakhir/kolom pertama tiap blok Jordan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada satu blok Jordan, input harus masuk ke baris terbawah blok (b_last ≠ 0).</li>
    <li>Pada satu blok Jordan, output harus membaca kolom pertama blok (c_first ≠ 0).</li>
    <li>Untuk beberapa blok dengan λ sama, vektor baris terbawah harus bebas linear (untuk MIMO).</li>
    <li>Keunggulan diagnosis cepat dibanding menghitung pangkat matriks besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk q blok Jordan ber-eigenvalue λ sama, diperlukan sedikitnya q input independen untuk controllability.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kelompokkan blok Jordan berdasarkan eigenvalue; (2) periksa baris terakhir tiap blok pada B̄ (tidak boleh nol dan harus independen antar blok se-λ); (3) periksa kolom pertama tiap blok pada C̄.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem SISO (m = 1) dengan A = diag(-3, -3) memiliki dua blok Jordan 1×1 dengan λ sama. Berapa pun B = [b_1, b_2]^T yang dipilih, kedua baris tidak mungkin bebas linear untuk m = 1, sehingga sistem MUSTAHIL terkendali oleh 1 input. Latihan: buktikan dengan menghitung det([B, AB]).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pengecekan struktural sistem LTI.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar intuitif menuju kriteria rank Kalman (Bab 7) dan PBH (Bab 8). Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa entri nol pada baris pertama blok Jordan alih-alih baris terakhir saat menguji controllability.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: State Transition Matrix dan Sifat-Sifatnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas matriks transisi keadaan Φ(t) = e^(At), berbagai metode perhitungannya (deret Taylor, transformasi Laplace, diagonalisasi/Jordan, Cayley-Hamilton), serta sifat aljabarnya.</p>

  <details>
  <summary><h3>A. Definisi Eksponensial Matriks dan Deret Taylor</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan e^(At) secara analitik dan menjelaskan konvergensi mutlaknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung e^(At) secara langsung dari deret pangkat untuk matriks nilpoten maupun matriks diagonal sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret e^(At) = I + At + (At)^2/2! + (At)^3/3! + ...</li>
    <li>Sifat konvergensi seragam untuk semua A ∈ R^(n×n) dan t terhingga.</li>
    <li>Kasus khusus matriks nilpoten (A^k = 0) yang deretnya berhenti.</li>
    <li>Kaitan langsung dengan respons tanpa masukan (zero-input response).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Φ(t) = e^(At) = ∑_(k=0)^∞ (A^k t^k) / k!; Φ(0) = I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunan terhadap waktu: dΦ/dt = A Φ(t) = Φ(t) A dengan syarat awal Φ(0) = I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integrator ganda A = [[0, 1], [0, 0]] bersifat nilpoten (A^2 = 0). Maka e^(At) = I + At = [[1, t], [0, 1]]. Jika x(0) = [0, 2]^T, maka x(t) = [2t, 2]^T. Latihan: hitung e^(At) untuk matriks nilpoten orde-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan deret numerik untuk matriks non-nilpoten besar tidak disarankan langsung karena pembatalan angka (catastrophic cancellation).</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi dari seluruh penyelesaian persamaan keadaan di Bab 6. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira e^(A+B)t selalu sama dengan e^(At) e^(Bt), padahal hanya berlaku jika A dan B saling komutatif (AB = BA).</p>
  </details>

  <details>
  <summary><h3>B. Metode Transformasi Laplace untuk Menghitung Φ(t)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan invers Laplace dari matriks resolvent (sI - A)^(-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan Φ(t) analitik untuk sistem orde-2 dan orde-3 menggunakan Laplace.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi x(t) → X(s) = (sI - A)^(-1) x(0).</li>
    <li>Langkah invers (sI - A)^(-1) melalui kofaktor dan determinan.</li>
    <li>Pecahan parsial untuk setiap entri matriks.</li>
    <li>Pemeriksaan cepat hasil di t = 0 harus sama dengan I.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Φ(t) = L^(-1){(sI - A)^(-1)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bentuk sI - A; (2) hitung det(sI - A) dan adj(sI - A); (3) uraikan pecahan parsial per entri; (4) terapkan invers Laplace; (5) verifikasi Φ(0) = I dan Φ'(0) = A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]]. (sI - A)^(-1) = (1/((s+1)(s+2))) [[s+3, 1], [-2, s]]. Entri (1,1): (s+3)/((s+1)(s+2)) = 2/(s+1) - 1/(s+2) → 2e^(-t) - e^(-2t). Di t = 0 bernilai 1. Latihan: selesaikan 3 entri sisanya dan verifikasi Φ'(0) = A.</p>
  <h4>Batas Cakupan</h4>
  <p>Cocok untuk perhitungan analitik orde kecil (n ≤ 3).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan identitas resolvent Bab 1D; menyiapkan penyelesaian paksa Bab 6A. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mentranspos matriks kofaktor saat membentuk adjugate sehingga entri (1,2) dan (2,1) tertukar.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan Φ(t) Melalui Diagonalisasi dan Blok Jordan</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan bentuk sederhana Bab 4 untuk memperoleh ekspresi tertutup e^(At).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung e^(At) = P e^(Λt) P^(-1) dan bentuk eksponensial blok Jordan 2×2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksponensial matriks diagonal: e^(Λt) = diag(e^(λ_1 t), ..., e^(λ_n t)).</li>
    <li>Eksponensial blok Jordan 2×2: e^(λt) [[1, t], [0, 1]].</li>
    <li>Transformasi balik: Φ(t) = P e^(Jt) P^(-1).</li>
    <li>Makna fisik masing-masing mode dalam matriks transisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J = [[λ, 1], [0, λ]] ⇒ e^(Jt) = [[e^(λt), t e^(λt)], [0, e^(λt)]].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung P dan J (atau Λ); (2) bentuk e^(Jt); (3) kalikan P e^(Jt) P^(-1); (4) cek Φ(0) = I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], P = [[1, 1], [-1, -2]], P^(-1) = [[2, 1], [-1, -1]], Λ = diag(-1, -2). Entri (1,1) dari P diag(e^(-t), e^(-2t)) P^(-1) = 2e^(-t) - e^(-2t), identik dengan Bab 5B! Latihan: hitung e^(Jt) untuk J = [[-1, 1, 0], [0, -1, 1], [0, 0, -1]].</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan perhitungan eigenvector yang akurat; rentan bila matriks hampir defective.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari Bab 4B dan Bab 4D. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 2; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan P^(-1) e^(Λt) P (urutan invers terbalik) sehingga menghasilkan hasil salah.</p>
  </details>

  <details>
  <summary><h3>D. Teorema Cayley-Hamilton untuk Eksponensial Matriks</h3></summary>

  <p><strong>Catatan:</strong> Menghitung e^(At) sebagai polinomial berderajat ≤ n - 1 dalam matriks A tanpa inversi P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien α_0(t), ..., α_(n-1)(t) dengan mencocokkan nilai eigen pada fungsi e^(λt).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema: Δ(A) = 0.</li>
    <li>Reduksi deret tak hingga e^(At) menjadi ∑_(k=0)^(n-1) α_k(t) A^k.</li>
    <li>Sistem persamaan linear untuk nilai eigen berbeda.</li>
    <li>Penggunaan turunan terhadap λ untuk nilai eigen berulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>e^(λ_i t) = α_0(t) + α_1(t) λ_i + ... + α_(n-1)(t) λ_i^(n-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 2 dengan λ_1 ≠ λ_2: selesaikan 2 persamaan e^(λ_1 t) = α_0 + α_1 λ_1 dan e^(λ_2 t) = α_0 + α_1 λ_2, lalu hitung Φ(t) = α_0(t) I + α_1(t) A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: λ_1 = -1, λ_2 = -2. α_1 = (e^(-t) - e^(-2t))/(-1 - (-2)) = e^(-t) - e^(-2t), α_0 = 2e^(-t) - e^(-2t). Untuk A = [[0, 1], [-2, -3]], entri (1,2) langsung = α_1(t) = e^(-t) - e^(-2t). Latihan: terapkan untuk λ_1 = λ_2 = -2 menggunakan turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang efisien untuk perhitungan numerik orde besar dibanding algoritma Padé scaling-and-squaring.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif aljabar murni yang bebas dari pencarian eigenvector. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan persamaan turunan saat terdapat nilai eigen berulang sehingga sistem persamaan kekurangan baris.</p>
  </details>

  <details>
  <summary><h3>E. Sifat Aljabar dan Komputasi Numerik Φ(t)</h3></summary>

  <p><strong>Catatan:</strong> Merangkum identitas fundamental Φ(t) dan catatan algoritma numerik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat semigroup, inversi balik waktu, dan mengetahui alasan penggunaan metode Padé scaling-and-squaring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat identitas Φ(0) = I dan komutatifitas A Φ(t) = Φ(t) A.</li>
    <li>Sifat semigroup Φ(t_1 + t_2) = Φ(t_1) Φ(t_2).</li>
    <li>Sifat keterbalikan Φ^(-1)(t) = Φ(-t) (selalu tak-singular!).</li>
    <li>Catatan numerik: metode Padé + scaling-and-squaring pada MATLAB/SciPy expm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>det(Φ(t)) = e^(trace(A) · t) &gt; 0 untuk semua t ∈ R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran hasil komputasi: verifikasi det(Φ(t)) = e^(trace(A)t) dan Φ(t) Φ(-t) = I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk A = [[0, 1], [-2, -3]], trace(A) = -3, sehingga det(Φ(t)) wajib sama dengan e^(-3t) untuk setiap t. Pada t = 1 s, det(Φ(1)) = e^(-3) ≈ 0,04979. Latihan: periksa determinan dari matriks Φ(t) hasil Bab 5B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan detail orde aproksimasi Padé (Moler &amp; Van Loan).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5 sebelum komputasi diskritisasi ZOH di Bab 6D. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira matriks transisi Φ(t) bisa menjadi singular jika A singular (seperti A = [[0, 1], [0, 0]]). Padahal e^(0) = I selalu invertible.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Penyelesaian Persamaan Keadaan Kontinu dan Diskrit (ZOH)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan solusi lengkap (respons bebas + respons paksa) pada waktu kontinu, mengonversi model kontinu ke waktu diskrit dengan Zero-Order Hold (ZOH), serta menganalisis respons konvolusi.</p>

  <details>
  <summary><h3>A. Solusi Lengkap Persamaan Keadaan Kontinu</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan zero-input response dan zero-state response dalam satu integral konvolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung x(t) dan y(t) untuk input tangga (step) atau impuls pada sistem LTI orde-2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku respons bebas: Φ(t - t_0) x(t_0).</li>
    <li>Suku respons paksa (integral Duhamel/konvolusi): ∫ Φ(t - τ) B u(τ) dτ.</li>
    <li>Respons keluaran: y(t) = C x(t) + D u(t).</li>
    <li>Prinsip superposisi linear untuk memisahkan efek kondisi awal dan input.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x(t) = e^(A(t-t_0)) x(t_0) + ∫_(t_0)^t e^(A(t-τ)) B u(τ) dτ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk u(t) = u_0 konstan (step) dan A invertible, integral tertutup menjadi: ∫_0^t e^(A(t-τ)) dτ B u_0 = A^(-1)(e^(At) - I) B u_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: skalar x' = -2x + 4u, x(0) = 1, u(t) = 1 (step). Solusi: x(t) = e^(-2t)·1 + (-1/2)(e^(-2t) - 1)·4 = 2 - e^(-2t). Di t = 0: x = 1; t → ∞: x = 2. Latihan: selesaikan untuk x' = -2x + 4u dengan input u(t) = e^(-t).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada matriks A, B, C, D tak-ubah waktu (LTI).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Φ(t) Bab 5 secara langsung; dipakai untuk mendiskretkan plant di Bab 6D. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus A^(-1)(e^(At) - I) pada sistem ber-integrator murni ketika det(A) = 0.</p>
  </details>

  <details>
  <summary><h3>B. Respons Impuls dan Respons Undak (Step Response) dalam Ruang Keadaan</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan integral konvolusi dengan matriks respons impuls h(t) = C e^(At) B + D δ(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak matriks penguatan DC (steady-state gain) dan respons transien dari (A, B, C, D).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi h(t) = C e^(At) B untuk t &gt; 0.</li>
    <li>Penguatan DC untuk sistem stabil: G(0) = -C A^(-1) B + D.</li>
    <li>Evaluasi nilai awal y(0^+) = C x(0) + D u(0^+) dan nilai akhir y(∞).</li>
    <li>Identifikasi overshoot dan settling time dari lokasi eigenvalue dominan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>G_dc = lim_(t→∞) y_step(t) = D - C A^(-1) B (bila Re(λ(A)) &lt; 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan seluruh Re(λ(A)) &lt; 0; (2) hitung A^(-1) B; (3) kalikan -C A^(-1) B + D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[0], [1]], C = [1, 0], D = 0. A^(-1) = (1/2)[[-3, -1], [2, 0]]. A^(-1)B = [-0,5, 0]^T. G_dc = -[1, 0][-0,5, 0]^T = 0,5 (sesuai G(0) = 1/2). Latihan: hitung G_dc jika C = [4, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus G_dc tidak berlaku jika A memiliki eigenvalue di sumbu imajiner atau RHP.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan prefilter N untuk tracking reference di Bab 14A. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus pada rumus -C A^(-1) B sehingga arah steady-state terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Representasi Ruang Keadaan Waktu Diskrit</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan persamaan beda (difference equation) x[k+1] = A_d x[k] + B_d u[k].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lintasan keadaan x[k] secara rekursif dan menggunakan bentuk tertutup A_d^k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi cuplik t = k T_s dengan periode sampling T_s.</li>
    <li>Solusi rekursif: x[k] = A_d^k x[0] + ∑_(j=0)^(k-1) A_d^(k-1-j) B_d u[j].</li>
    <li>Syarat kestabilan diskrit: seluruh |λ_i(A_d)| &lt; 1 (di dalam lingkaran satuan).</li>
    <li>Fungsi alih pulsa G(z) = C(zI - A_d)^(-1) B_d + D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_d ∈ R^(n×n), B_d ∈ R^(n×m), indeks k = 0, 1, 2, ...</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Iterasi maju satu langkah: x[k+1] = A_d x[k] + B_d u[k], y[k] = C x[k] + D u[k].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A_d = [[0,5, 0], [0, 0,8]], B_d = [[1], [1]], x[0] = [0, 0]^T, u = [1, 0, 0, ...]. Diperoleh x[1] = [1, 1]^T, x[2] = [0,5, 0,8]^T, x[3] = [0,25, 0,64]^T. Latihan: cek apakah sistem stabil secara asimtotik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas quantization error dan limit cycle aritmetika titik-tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat untuk memahami diskretisasi ZOH Bab 6D dan dampak sampling terhadap controllability (Bab 8D). Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 4; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat kestabilan kontinu Re(λ) &lt; 0 pada matriks diskrit A_d alih-alih syarat lingkaran satuan |λ| &lt; 1.</p>
  </details>

  <details>
  <summary><h3>D. Diskretisasi Zero-Order Hold (ZOH) Tepat</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan pasangan (A_d, B_d) eksak untuk plant kontinu yang dikendalikan mikrokontroler/DAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung A_d = e^(A T_s) dan B_d = ∫_0^(T_s) e^(Aτ) dτ · B secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi input u(t) = u[k] konstan pada k T_s ≤ t &lt; (k+1) T_s.</li>
    <li>Rumus blok eksponensial Van Loan (berguna meski A singular!).</li>
    <li>Hubungan nilai eigen λ_d = e^(λ_c T_s).</li>
    <li>Perbedaan dengan aproksimasi Euler maju I + A T_s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_d = e^(A T_s); B_d = (∫_0^(T_s) e^(Aτ) dτ) B; matriks blok M = [[A, B], [0, 0]].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus Van Loan: hitung e^(M T_s) = [[A_d, B_d], [0, I]]. Keunggulan: bekerja mulus bahkan saat A singular (seperti integrator ganda).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integrator ganda A = [[0, 1], [0, 0]], B = [[0], [1]], T_s = 0,1 s. A_d = [[1, 0,1], [0, 1]]. B_d = ∫_0^(0,1) [τ, 1]^T dτ = [0,005, 0,1]^T. Bandingkan dengan Euler maju yang memberi B_d = [0, 0,1]^T (kehilangan suku posisi!). Latihan: hitung untuk T_s = 0,2 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas First-Order Hold maupun tunda komputasi fraksional (fractional delay).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menganalisis hilangnya controllability akibat sampling di Bab 8D. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan B_d = B·T_s pada T_s yang besar sehingga akurasi model diskrit meleset jauh dari plant nyata.</p>
  </details>

  <details>
  <summary><h3>E. Respons Energi Terbatas dan Intuisi Pengarah Keadaan (Steering)</h3></summary>

  <p><strong>Catatan:</strong> Membangun intuisi bagaimana input u(t) menggerakkan x(0) menuju x_f dalam waktu t_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan masalah steering waktu diskrit sebagai sistem persamaan linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan x[N] - A_d^N x[0] = [B_d, A_d B_d, ..., A_d^(N-1) B_d] · U.</li>
    <li>Hubungan langsung antara keterpecahan persamaan steering dan rank matriks controllability.</li>
    <li>Konsep input deadbeat pada sistem diskrit untuk N = n.</li>
    <li>Pengantar intuisi energi minimum (penjelasan konseptual tanpa LQR penuh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor urutan input U = [u[N-1]^T, ..., u[0]^T]^T ∈ R^(Nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan target x[N] = 0; (2) susun C_o,d U = -A_d^N x[0]; (3) selesaikan U jika rank(C_o,d) = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk integrator ganda diskrit T_s = 1 s: A_d = [[1, 1], [0, 1]], B_d = [0,5, 1]^T. C_o,d = [[0,5, 1,5], [1, 1]] (det = -1 ≠ 0). Untuk x[0] = [1, 0]^T menuju [0, 0]^T dalam 2 langkah, selesaikan C_o,d [u[1], u[0]]^T = [-1, 0]^T → u[0] = -1, u[1] = +1. Latihan: verifikasi x[1] dan x[2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi energi J = ∫ u^T u dt secara umum masuk wilayah kendali optimal (Buku 78).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju definisi formal controllability di Bab 7. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika sistem butuh 2 langkah untuk steering di orde-2, sembarang input acak pasti menghentikan posisi dan kecepatan bersamaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Konsep Controllability dan Kriteria Rank Kalman</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan definisi controllability/reachability, menurunkan kriteria rank Kalman, menafsirkan ruang jangkau (controllable subspace), serta memetakan keterbatasan numeriknya.</p>

  <details>
  <summary><h3>A. Definisi Formal Controllability dan Reachability</h3></summary>

  <p><strong>Catatan:</strong> Membedakan konsep membawa keadaan ke nol (controllability) dan mencapai keadaan target dari nol (reachability).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi formal keduanya dan memahami kapan keduanya ekuivalen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi controllability: ∃ u(t) pada [0, t_1] sehingga x(0) → x(t_1) = 0.</li>
    <li>Definisi reachability: ∃ u(t) pada [0, t_1] sehingga x(0) = 0 → x(t_1) = x_f.</li>
    <li>Pada sistem kontinu LTI, controllability ≡ reachability karena e^(At) selalu invertible.</li>
    <li>Pada sistem diskrit LTI, A_d singular dapat membuat sistem controllable tetapi tidak reachable.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan reachable R(t_1) = { ∫_0^(t_1) e^(A(t_1-τ)) B u(τ) dτ }.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda diskrit: periksa apakah det(A_d) = 0. Jika A_d nilpoten, semua keadaan menuju 0 secara alami (controllable to 0), meski sebagian arah tak dapat dicapai dari 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem diskrit A_d = [[0, 0], [0, 0,5]], B_d = [[0], [1]]. Dari x[0] = [1, 0]^T, dalam 1 langkah x_1[1] = 0 tanpa input (controllable ke 0), tetapi mustahil mencapai x_1 = 1 dari [0, 0]^T (tidak reachable!). Latihan: cek rank([B_d, A_d B_d]).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas controllability sistem linear berubah-waktu (LTV).</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari intuisi steering Bab 6E; menjadi fondasi Bab 7B. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan begitu saja controllability dan reachability pada sistem diskrit yang memiliki eigenvalue nol.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Kriteria Rank Matriks Controllability Kalman</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan syarat perlu dan cukup rank([B, AB, ..., A^(n-1)B]) = n dengan Cayley-Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks C_o ∈ R^(n×nm) dan menyimpulkan keterkendalian penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks controllability C_o = [B, AB, ..., A^(n-1)B].</li>
    <li>Mengapa pangkat A^n ke atas tidak menambah dimensi ruang kolom (Teorema Cayley-Hamilton).</li>
    <li>Syarat perlu dan cukup: rank(C_o) = n.</li>
    <li>Perbedaan bentuk persegi (SISO: det ≠ 0) vs persegi panjang (MIMO: rank baris penuh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_o ∈ R^(n×nm); controllable subspace R = Im(C_o) ⊆ R^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung B, AB, ..., A^(n-1)B; (2) gabungkan secara horizontal; (3) hitung rank melalui eliminasi Gauss atau SVD; (4) jika rank = n, sistem terkendali penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor DC yang disederhanakan A = [[-1, 1], [0, -2]], B = [[0], [1]]. AB = [[1], [-2]]. C_o = [[0, 1], [1, -2]]. det(C_o) = -1 ≠ 0 → rank = 2 (terkendali penuh). Latihan: uji A = [[-1, 0], [0, -2]], B = [[1], [0]].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala batas saturasi aktuator |u(t)| ≤ u_max.</p>
  <h4>Keterkaitan</h4>
  <p>Berlandaskan Cayley-Hamilton (Bab 5D); paralel dengan kriteria observabilitas Bab 9B. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menghitung hanya sampai AB untuk sistem orde-3 (seharusnya sampai A^2 B).</p>
  </details>

  <details>
  <summary><h3>C. Makna Fisik Subruang Terkendali dan Tak Terkendali</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan arti geometris ketika rank(C_o) = r &lt; n pada mekanisme nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan antara keterkendalian penuh (controllable) dan keterstabilan (stabilizable).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi r = rank(C_o) menyatakan banyaknya arah keadaan yang dapat dipengaruhi aktuator.</li>
    <li>Mode di luar Im(C_o) berevolusi bebas tanpa terpengaruh u(t).</li>
    <li>Definisi stabilizability: semua mode tak terkendali sudah stabil (Re(λ) &lt; 0).</li>
    <li>Kasus praktis: pendulum ganda simetris atau tangki paralel identik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r = dim(Im(C_o)) &lt; n; n - r adalah jumlah mode tak terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) jika rank(C_o) &lt; n, bentuk basis ortonormal Im(C_o); (2) periksa eigenvalue mode sisanya; (3) jika seluruhnya di LHP, sistem tetap stabilizable (masih boleh dipakai regulator!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua tangki paralel identik dengan satu pompa pengisi yang terbagi simetris: A = [[-1, 0], [0, -1]], B = [[1], [1]]. C_o = [[1, -1], [1, -1]] (rank 1 &lt; 2). Selisih ketinggian x_1 - x_2 tidak terkendali, tetapi mode tersebut meluruh e^(-t) sehingga sistem STABILIZABLE. Latihan: ubah menjadi dua integrator murni dan nilai ulang stabilizability.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas dekomposisi blok formal 4 subruang (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penting untuk memilih aktuator dan memahami batas pole placement Bab 11. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuang desain kendali saat rank(C_o) &lt; n tanpa memeriksa apakah mode tak terkendali sudah stabil secara alami.</p>
  </details>

  <details>
  <summary><h3>D. Peringatan Numerik: Biner vs Derajat Keterkendalian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kelemahan kriteria rank Kalman murni pada komputasi floating-point.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasio singular value matriks C_o untuk menilai seberapa 'mahal' energi mengendalikan suatu mode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rank adalah sifat ya/tidak, bukan ukuran kemudahan kontrol.</li>
    <li>Kasus nearly uncontrollable: det(C_o) ≈ 10^(-6) membutuhkan usaha kontrol sangat besar.</li>
    <li>Penggunaan Singular Value Decomposition (SVD) dan rasio σ_min / σ_max.</li>
    <li>Bahaya mengandalkan rank(C_o) tanpa toleransi numerik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Angka kondisi κ(C_o) = σ_max(C_o) / σ_min(C_o).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) hitung singular values σ_1 ≥ ... ≥ σ_n dari C_o; (2) periksa σ_n/σ_1. Jika sangat kecil (&lt; 10^(-4)), periksa ulang penempatan aktuator atau normalisasi skala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika B = [1, 0,001]^T pada A = diag(-1, -2), secara aljabar rank = 2 (terkendali), tetapi energi yang diperlukan untuk menggerakkan mode x_2 berlipat 10^6 kali lipat dibanding x_1. Latihan: hitung det(C_o) untuk sistem tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks controllability energi penuh berbasis Gramian sampai Bab 8B.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan diagnostik skala Bab 2E; mengantar langsung ke Bab 8B (Gramian). Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua sistem dengan rank = n memiliki kinerja usaha kontrol yang sama mudahnya.</p>
  </details>

  <details>
  <summary><h3>E. Controllability Keluaran (Output Controllability)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tujuan mengendalikan seluruh vektor state x vs hanya mengendalikan keluaran y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung matriks controllability keluaran dan menyimpulkan keterkendalian y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: ∃ u(t) agar y(t_1) = y_f untuk sembarang target y_f.</li>
    <li>Matriks C_out = [CB, CAB, ..., CA^(n-1)B, D].</li>
    <li>Output controllability bisa terpenuhi meskipun state controllability gagal.</li>
    <li>Peran matriks umpan-maju D pada keterkendalian keluaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_out ∈ R^(p×(n+1)m); syarat perlu dan cukup: rank(C_out) = p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: bentuk [C·C_o, D] dan periksa apakah rank barisnya sama dengan jumlah keluaran p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = diag(-1, -2), B = [1, 0]^T, C = [1, 0], D = 0. State tidak terkendali (rank C_o = 1 &lt; 2), tetapi keluaran y = x_1 sepenuhnya terkendali karena C_out = [1, -1, 0] memiliki rank 1 = p. Latihan: uji jika C = [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Mengendalikan y saja tidak menjamin kestabilan internal state yang tak teramati.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan desain servo/tracking pada Bab 14. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka state controllability gagal otomatis membuat output tidak bisa dikendalikan sama sekali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Uji PBH, Gramian Controllability, dan Pengaruh Sampling</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi kriteria Kalman dengan uji spektral Popov-Belevitch-Hautus (PBH), Gramian energi controllability untuk kontrol energi minimum, serta syarat agar sampling tidak merusak controllability.</p>

  <details>
  <summary><h3>A. Uji PBH (Popov-Belevitch-Hautus) untuk Controllability</h3></summary>

  <p><strong>Catatan:</strong> Menguji setiap eigenvalue secara terpisah menggunakan matriks [λI - A, B].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan tepat mode eigenvalue mana yang tak terkendali menggunakan uji PBH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat PBH: sistem terkendali iff rank([λI - A, B]) = n untuk semua λ ∈ eig(A).</li>
    <li>Bentuk ekuivalen eigenvector kiri: w^T A = λ w^T dan w^T B = 0 ⇒ tak terkendali.</li>
    <li>Keunggulan utama: mengidentifikasi tepat mode mana yang stabilizable atau tidak.</li>
    <li>Keandalan numerik PBH lebih baik daripada pangkat matriks C_o.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks PBH H(λ) = [λI - A, B] ∈ C^(n×(n+m)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari seluruh eigenvalue A; (2) substitusikan masing-masing λ_i ke [λ_i I - A, B]; (3) periksa apakah rank = n; (4) mode gagal adalah mode tak terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[-1, 0], [0, 2]], B = [[1], [0]]. Untuk λ = -1: [[0, 0, 1], [0, -3, 0]] → rank 2 (terkendali). Untuk λ = 2: [[3, 0, 1], [0, 0, 0]] → rank 1 &lt; 2 (mode tak stabil λ = 2 tak terkendali ⇒ tidak stabilizable!). Latihan: ubah B menjadi [1, 1]^T dan uji ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membutuhkan pengecekan pada λ ∈ eig(A), bukan seluruh bidang kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Lebih informatif dibanding Kalman Bab 7B; mengantar ke uji stabilizability. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai λ sembarangan (bukan eigenvalue A) dan mengira rank = n membuktikan sistem terkendali.</p>
  </details>

  <details>
  <summary><h3>B. Gramian Controllability dan Energi Kontrol Minimum</h3></summary>

  <p><strong>Catatan:</strong> Mengukur kemudahan mengendalikan arah state tertentu menggunakan energi ∫ ||u(t)||^2 dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Gramian W_c pada orde kecil dan memahami rumus energi kontrol minimum u*(t).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi W_c(t_1) = ∫_0^(t_1) e^(Aτ) B B^T e^(A^T τ) dτ.</li>
    <li>Sifat simetris positif semidefinit; terkendali iff W_c &gt; 0.</li>
    <li>Untuk sistem stabil, Gramian tak-hingga memenuhi persamaan Lyapunov A W_c + W_c A^T + B B^T = 0.</li>
    <li>Energi minimum: E_min = x_f^T W_c^(-1) x_f.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W_c ∈ R^(n×n); energi sinyal E = ∫_0^(t_1) u(t)^T u(t) dt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah skalar/diagonal: selesaikan persamaan Lyapunov A W_c + W_c A^T = -B B^T untuk mendapatkan W_c tanpa menghitung integral secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem skalar x' = -a x + b u (a &gt; 0). Lyapunov memberi -2a W_c = -b^2 ⇒ W_c = b^2/(2a). Energi minimum untuk mencapai x_f dari 0 adalah E_min = (2a/b^2) x_f^2. Makin cepat meluruh (a besar) atau makin lemah aktuator (b kecil), makin besar energi yang diperlukan! Latihan: hitung W_c untuk A = diag(-1, -4), B = [1, 1]^T.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan optimasi LQR umum (Buku 78).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab keterbatasan uji biner Kalman di Bab 7D dengan ukuran energi kuantitatif. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan Lyapunov A W_c + W_c A^T + B B^T = 0 untuk sistem yang memiliki eigenvalue di RHP atau sumbu imajiner.</p>
  </details>

  <details>
  <summary><h3>C. Keterkendalian Akibat Pembatalan Pole-Zero pada Sistem SISO</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan sudut pandang domain waktu (rank Kalman) dengan domain frekuensi (coprime).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi hilangnya controllability langsung dari akar bersama pembilang dan penyebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika (sI - A)^(-1)B memiliki faktor yang batal dengan polinomial karakteristik, mode tersebut tak terkendali.</li>
    <li>Perbedaan antara pembatalan di aktuator (loss of controllability) dan di sensor (loss of observability).</li>
    <li>Kasus praktis: dua subsistem terhubung seri dengan zero membatalkan pole.</li>
    <li>Catatan keselamatan: pembatalan pada pole tak stabil sangat berbahaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial N(s) dan D(s) coprime jika tidak memiliki akar bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat SISO: periksa faktorisasi G(s) untuk melihat apakah ada akar sama pada sisi masukan dan sistem dinamika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tinjau sistem SISO berdimensi 2 dengan A = diag(−2, −5), B = [0, 1]^T, dan C = [1, 1] yang mewakili gaya pada titik simpul (node) mode pertama λ_1 = −2. Fungsi alihnya mengalami pembatalan pole-zero: G(s) = C(sI − A)^(−1)B = 1/(s + 5) = (s + 2)/[(s + 2)(s + 5)]. Matriks keterkendalian C_o = [B, AB] = [[0, 0], [1, −5]] memiliki det(C_o) = 0 sehingga rank(C_o) = 1 &lt; 2 (mode s = −2 tidak terkendali). Latihan: verifikasi hilangnya rank menggunakan uji PBH [A − λI, B] pada λ = −2 dan λ = −5 serta periksa apakah realisasi G(s) = 1/(s + 5) minimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas coprime factorization matriks MIMO.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran hubungan antara Bab 1D, Bab 3E, dan Bab 7B. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9; Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap pembatalan pole-zero berasal dari kegagalan aktuator padahal bisa juga dari penempatan sensor.</p>
  </details>

  <details>
  <summary><h3>D. Hilangnya Controllability Akibat Sampling (Teorema Kalman-Ho-Narendra)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fenomena patologis ketika sistem kontinu terkendali menjadi tak terkendali setelah diskretisasi ZOH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung periode sampling kritis T_s yang membuat dua eigenvalue kompleks konjugat berimpit di bidang-z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat cukup agar sampling mempertahankan controllability: tidak ada dua eigenvalue berbeda dengan Re(λ_i) = Re(λ_j) dan Im(λ_i - λ_j) = 2πk / T_s (k ≠ 0).</li>
    <li>Makna fisik: sistem berosilasi tepat kelipatan integer siklus per periode cuplik (aliasing!).</li>
    <li>Cara menghindarinya: pilih frekuensi sampling jauh di atas 2× frekuensi alami (aturan praktis ≥ 10×).</li>
    <li>Catatan untuk sistem dengan eigenvalue real: sampling selalu mempertahankan controllability.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi kritis T_s = 2π k / |ω_i - ω_j| dengan k = 1, 2, ...</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung bagian imajiner seluruh eigen kompleks A; (2) untuk pasangan konjugat ±jω, hitung T_kritis = π / ω; (3) pastikan T_s ≠ T_kritis dan T_s ≪ T_kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: osilator harmonis murni A = [[0, 1], [-1, 0]], B = [[0], [1]] memiliki eigen ±j (ω = 1 rad/s). Jika dipilih T_s = π s, maka A_d = -I dan B_d = [2, 0]^T. Matriks C_o,d = [[2, -2], [0, 0]] memiliki rank 1 &lt; 2 (HILANG controllability!). Latihan: cek rank C_o,d pada T_s = π/2 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi sampling seragam (uniform sampling) tanpa jitter.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan diskretisasi ZOH (Bab 6D) langsung dengan teori Kalman (Bab 7B). Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih T_s secara sembarangan untuk sistem beresonansi tajam tanpa memeriksa kondisi aliasing eigenvalue.</p>
  </details>

  <details>
  <summary><h3>E. Pelajaran Penempatan Aktuator pada Sistem Mekanis</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan hasil Bab 7–8 ke keputusan rekayasa pemilihan lokasi dan jumlah aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dua kandidat posisi aktuator berdasarkan matriks C_o dan nilai singular minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis: hindari menempatkan aktuator tepat di simpul getaran (mode shape = 0).</li>
    <li>Pertimbangkan jumlah aktuator q ≥ multiplisitas geometris maksimum.</li>
    <li>Evaluasi menggunakan σ_min(W_c) sebagai indikator efisiensi energi.</li>
    <li>Trade-off biaya aktuator tambahan vs effort kontrol dan ketahanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode shape φ_k(x); torsi/gaya efektif b_k ∝ φ_k(x_act).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain: (1) petakan bentuk ragam mode dominan; (2) tempatkan aktuator di dekat antinode (amplitudo maksimum); (3) hitung σ_min(W_c) untuk membandingkan konfigurasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modelkan dua mode lentur balok kantilever sebagai A = diag(−1, −2) dengan dua kandidat penempatan aktuator: dekat ujung bebas (regangan mode 1 kecil) B_1 = [0,1; 1]^T dan dekat pangkal (regangan maksimum) B_2 = [1; 1]^T. Dari persamaan Lyapunov AW_c + W_cA^T + BB^T = 0 diperoleh W_c1 = [[0,005; 0,0333], [0,0333; 0,25]] dengan σ_min(W_c1) ≈ 5,46×10^(−4), sedangkan W_c2 = [[0,5; 0,3333], [0,3333; 0,25]] dengan σ_min(W_c2) ≈ 1,90×10^(−2). Penempatan B_2 memperbesar σ_min(W_c) sebesar 34,8 kali sehingga kebutuhan energi kontrol pada arah mode terlemah turun drastis. Latihan: hitung perbandingan σ_min(W_c) jika B_3 = [0,5; 1]^T.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip keterkendalian linear, bukan desain mekanis aktuator fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis terapan Bab 7–8; menjadi pasangan desain penempatan sensor di Bab 18. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah satu aktuator baru secara sejajar dengan aktuator lama pada titik yang sama sehingga tidak memperluas ruang kolom B.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Konsep Observability, Constructibility, dan Uji Kalman</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan sisi dual dari controllability: kemampuan merekonstruksi keadaan internal dari rekaman keluaran y(t) menggunakan kriteria rank Kalman, uji PBH, dan Gramian observability.</p>

  <details>
  <summary><h3>A. Definisi Formal Observability dan Constructibility</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kemampuan menentukan keadaan awal x(0) (observability) dan keadaan saat ini x(t_1) (constructibility).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keduanya secara formal serta syarat kapan keduanya ekuivalen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi observability: dari y(t) dan u(t) pada [0, t_1], x(0) dapat ditentukan secara unik.</li>
    <li>Definisi constructibility: menentukan x(t_1) dari riwayat y(t) pada [0, t_1].</li>
    <li>Ekuivalensi penuh pada sistem kontinu LTI karena Φ(t) selalu invertible.</li>
    <li>Pembedaan pada sistem diskrit bila A_d memiliki eigenvalue nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan keluaran bebas: y_zi(t) = C e^(At) x(0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk uji dasar: jika y_zi(t) ≡ 0 pada [0, t_1] selalu memaksa x(0) = 0, maka sistem sepenuhnya teramati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas-massa tanpa redaman dengan m = 1 kg, k = 4 N/m (ω_n = 2 rad/s), keadaan x = [x_1, x_2]^T = [posisi, kecepatan]^T, A = [[0, 1], [−4, 0]], dan sensor posisi y = C x = [1, 0]x = x_1. Respons tanpa masukan (u ≡ 0) adalah y_zi(t) = x_1(0)cos(2t) + [x_2(0)/2]sin(2t). Jika y_zi(t) ≡ 0 untuk semua t ∈ [0, T], maka evaluasi pada t = 0 memberi x_1(0) = 0 dan turunan pada t = 0 memberi y'_zi(0) = x_2(0) = 0; matriks keteramatan O_b = [[1, 0], [0, 1]] ber-rank 2 (penuh), sehingga sistem teramati sempurna. Latihan: ulangi analisis untuk sistem massa murni tanpa pegas (m = 1 kg, k = 0) dengan sensor kecepatan y = x_2 dan tunjukkan mengapa x_1(0) tidak dapat direkonstruksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan keberadaan noise sensor yang mengganggu diferensiasi langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Dual langsung dari Bab 7A. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem yang hanya punya 1 sensor tidak mungkin teramati untuk state berdimensi n &gt; 1.</p>
  </details>

  <details>
  <summary><h3>B. Kriteria Rank Matriks Observability Kalman</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan matriks O_b = [C; CA; ...; CA^(n-1)] dan uji rank = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks O_b untuk sistem SISO maupun MIMO serta menghitung unobservable subspace.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi vertikal O_b ∈ R^(pn×n).</li>
    <li>Ruang tak teramati: null space Ker(O_b).</li>
    <li>Syarat perlu dan cukup: rank(O_b) = n (setara det(O_b) ≠ 0 untuk SISO).</li>
    <li>Konsep detectability: semua mode dalam Ker(O_b) stabil (Re(λ) &lt; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>O_b = [C^T, A^T C^T, ..., (A^T)^(n-1) C^T]^T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung C, CA, ..., CA^(n-1); (2) tumpuk vertikal; (3) periksa rank kolom = n; (4) jika rank &lt; n, cari vektor v ∈ Ker(O_b) untuk memetakan mode tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada motor DC A = [[-1, 1], [0, -2]], jika sensor hanya mengukur arus x_2 (C = [0, 1]), maka CA = [0, -2], sehingga O_b = [[0, 1], [0, -2]] (rank 1 &lt; 2: posisi/kecepatan x_1 tak teramati!). Jika C = [1, 0], maka CA = [-1, 1], O_b = [[1, 0], [-1, 1]] (det = 1, teramati penuh). Latihan: periksa detectability kasus C = [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas observability sistem nonlinier (Lie derivatives).</p>
  <h4>Keterkaitan</h4>
  <p>Dual dari Bab 7B; menjadi syarat wajib perancangan observer Bab 15. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun matriks observability secara horizontal [C, CA, ...] alih-alih vertikal sehingga dimensi salah.</p>
  </details>

  <details>
  <summary><h3>C. Uji PBH untuk Observability dan Detectability</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan matriks [λI - A; C] untuk mengidentifikasi tepat mode eigenvalue yang tak teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji PBH observabilitas dan menyimpulkan sifat detectability.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat PBH: sistem teramati iff rank([λI - A; C]) = n untuk semua λ ∈ eig(A).</li>
    <li>Bentuk eigenvector kanan: A v = λ v dan C v = 0 ⇒ mode λ tak teramati.</li>
    <li>Detectability: setiap eigenvalue yang gagal uji PBH memiliki Re(λ) &lt; 0.</li>
    <li>Keuntungan: menghemat beban komputasi dan akurat secara numerik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks PBH observabilitas M(λ) = [λI - A; C] ∈ C^((n+p)×n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: evaluasi [λ_i I - A; C] untuk setiap eigen λ_i; bila ada rank &lt; n, periksa apakah Re(λ_i) &lt; 0 untuk menilai detectability.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan motor DC dengan C = [0, 1], eigen A adalah -1 dan -2. Untuk λ = -1: [[0, -1], [0, 1], [0, 1]] → rank 1 &lt; 2 (mode λ = -1 tak teramati, namun stabil ⇒ sistem DETECTABLE). Latihan: uji bila A_11 = +1 (tak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya diterapkan pada sistem LTI.</p>
  <h4>Keterkaitan</h4>
  <p>Dual langsung dari Bab 8A; menjadi syarat eksistensi observer asimtotik pada Bab 15. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sistem tidak bisa diberi observer saat rank(O_b) &lt; n, padahal sistem yang detectable tetap bisa distabilisasi.</p>
  </details>

  <details>
  <summary><h3>D. Gramian Observability dan Rekonstruksi Keadaan Awal</h3></summary>

  <p><strong>Catatan:</strong> Mengukur seberapa jelas masing-masing arah x(0) tercermin pada energi sinyal keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung W_o untuk sistem sederhana dan menjelaskan arti arah dengan singular value kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi W_o(t_1) = ∫_0^(t_1) e^(A^T τ) C^T C e^(Aτ) dτ.</li>
    <li>Energi keluaran bebas: ∫ ||y_zi(t)||^2 dt = x(0)^T W_o x(0).</li>
    <li>Persamaan Lyapunov dual untuk sistem stabil: A^T W_o + W_o A + C^T C = 0.</li>
    <li>Penggunaan σ_min(W_o) sebagai indikator kualitas penempatan sensor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W_o ∈ R^(n×n); rekonstruksi x(0) = W_o^(-1) ∫ e^(A^T τ) C^T y_zi(τ) dτ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: untuk sistem stabil, selesaikan A^T W_o + W_o A = -C^T C guna mendapatkan matriks simetris W_o.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem skalar x' = -a x, y = c x (a &gt; 0). Lyapunov memberi -2a W_o = -c^2 ⇒ W_o = c^2/(2a). Makin kuat gain sensor c atau makin lambat peluruhan sinyal (a kecil), makin banyak energi informasi yang terekam sensor! Latihan: hitung W_o untuk A = diag(-1, -5), C = [1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Rekonstruksi integral langsung peka terhadap noise sensor; implementasi praktis memakai observer Luenberger (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Dual dari Gramian controllability Bab 8B. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal yang meluruh sangat cepat mudah diamati karena stabil, padahal energinya cepat hilang dalam noise.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh Sampling dan Sensor terhadap Observability</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana periode sampling keliru dapat membuat dua mode berosilasi tampak sama di mata sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas periode sampling agar osilator teramati tetap observable setelah diskretisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi patologis yang sama: |ω_i - ω_j| · T_s = 2πk.</li>
    <li>Kasus klasik: osilator tercuplik setiap setengah periode menghasilkan y[k] = 0 terus jika mulai dari x_1(0) = 0.</li>
    <li>Strategi praktis: sampling minimal 10× frekuensi tertinggi yang diamati.</li>
    <li>Peran filter anti-aliasing sebelum ADC agar sinyal di atas Nyquist tidak mengacaukan state.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_kritis = π / ω untuk pasangan eigen ±jω.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: hitung eigen dari A_d = e^(A T_s) dan cek rank([C; C A_d; ...; C A_d^(n-1)]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-4, 0]] (ω = 2 rad/s), C = [1, 0]. Pada T_s = π/2 s, A_d = -I, sehingga O_b,d = [[1, 0], [-1, 0]] (rank 1 &lt; 2, kecepatan tidak bisa diamati!). Latihan: buktikan rank = 2 pada T_s = π/4 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas observer multi-rate atau asynchronous sensor fusion.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8D dari sisi pengukuran; menjadi masukan penting bagi Bab 18. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan gain observer digital tanpa memperhatikan bahwa T_s sudah terlalu dekat dengan batas aliasing.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Dekomposisi Kalman Pengantar dan Realisasi Minimal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membagi ruang keadaan LTI menjadi empat subruang kanonik Kalman (co, cō, c̄o, c̄ō) serta menunjukkan mengapa hanya bagian controllable &amp; observable yang muncul pada fungsi alih.</p>

  <details>
  <summary><h3>A. Empat Subruang Kanonik Kalman</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan struktur blok segitiga atas dari (A, B, C) dalam koordinat terdekomposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi blok mana saja yang memengaruhi masukan, keluaran, dan kestabilan internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x_co: terkendali &amp; teramati (muncul di G(s)).</li>
    <li>x_cō: terkendali &amp; tak teramati.</li>
    <li>x_c̄o: tak terkendali &amp; teramati.</li>
    <li>x_c̄ō: tak terkendali &amp; tak teramati.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R^n = X_co ⊕ X_cō ⊕ X_c̄o ⊕ X_c̄ō.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk blok matriks: G(s) = C_co (sI - A_co)^(-1) B_co + D. Tiga subruang lainnya tidak pernah muncul pada G(s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem 4-state diagonal A = diag(-1, -2, -3, -4), B = [1, 1, 0, 0]^T, C = [1, 0, 1, 0] sudah terdekomposisi: x_1 ∈ co, x_2 ∈ cō, x_3 ∈ c̄o, x_4 ∈ c̄ō. Fungsi alihnya semata-mata G(s) = 1/(s+1). Latihan: tentukan stabilizability dan detectability sistem ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Dekomposisi umum numerik (staircase algorithm) hanya diperkenalkan secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 7 (C_o) dan Bab 9 (O_b) dalam satu peta besar. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tiga subruang yang hilang dari G(s) tidak bisa menyebabkan sistem rusak atau jenuh di dunia nyata.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur Transformasi ke Bentuk Terkendali-Tak Terkendali</h3></summary>

  <p><strong>Catatan:</strong> Menyusun matriks transformasi P dari basis kolom C_o ditambah basis komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan dekomposisi 2-blok (controllable vs uncontrollable) untuk sistem orde 2–3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika rank(C_o) = r &lt; n, pilih r kolom bebas linear dari C_o.</li>
    <li>Lengkapi dengan n - r vektor bebas linear untuk membentuk P ∈ R^(n×n).</li>
    <li>Struktur blok segitiga atas: Ā_21 = 0 dan B̄_2 = 0.</li>
    <li>Eigenvalue Ā_22 adalah mode tak terkendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P = [P_c, P_uc] dengan dim(P_c) = r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung C_o dan cari r; (2) susun P; (3) hitung Ā = P^(-1) A P dan B̄ = P^(-1) B; (4) pastikan blok kiri-bawah Ā_21 dan blok bawah B̄_2 bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[1, 1], [0, 2]], B = [[1], [0]]. C_o = [[1, 1], [0, 0]] (rank 1). Pilih P = [[1, 0], [0, 1]] (sudah terpisah!). Ā_11 = 1 (terkendali), Ā_22 = 2 (tak terkendali). Karena 2 &gt; 0, sistem tidak stabilizable. Latihan: uji dengan A = [[1, 0], [1, 2]], B = [[1], [1]].</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada orde kecil untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah pertama dari dekomposisi penuh Kalman 4-blok. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih vektor pelengkap yang ternyata masih bergantung linear pada kolom C_o sehingga P tidak invertible.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Transformasi ke Bentuk Teramati-Tak Teramati</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan prinsip dual menggunakan ruang nol Ker(O_b) untuk memisahkan mode teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan dekomposisi 2-blok (observable vs unobservable) pada sistem orde 2–3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari basis dari null space Ker(O_b) berdimensi n - q.</li>
    <li>Lengkapi menjadi matriks transformasi P = [P_o, P_uo].</li>
    <li>Struktur blok: Ā_12 = 0 dan C̄_2 = 0.</li>
    <li>Eigenvalue Ā_22 adalah mode tak teramati.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>O_b v = 0 ⇒ v ∈ Ker(O_b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung O_b dan rank q; (2) cari basis Ker(O_b) sebagai kolom-kolom terakhir P; (3) hitung Ā = P^(-1) A P dan C̄ = C P.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[-1, 0], [1, -3]], C = [1, 0]. O_b = [[1, 0], [-1, 0]] (rank 1). Basis Ker(O_b) adalah [0, 1]^T. Dengan P = I, sudah terlihat Ā_12 = 0, C̄_2 = 0, dan mode tak teramati adalah λ = -3 (stabil ⇒ detectable!). Latihan: cari P dan Ā bila C = [1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Mengutamakan pemahaman struktur dibanding efisiensi algoritma numerik besar.</p>
  <h4>Keterkaitan</h4>
  <p>Dual dari Bab 10B; melengkapi pemahaman Bab 9B. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan vektor null space di kolom pertama P sehingga nol muncul di blok atas-kiri bukan di kanan.</p>
  </details>

  <details>
  <summary><h3>D. Realisasi Minimal dan Kaitan dengan Fungsi Alih</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa realisasi ruang keadaan dari G(s) bersifat minimal iff controllable &amp; observable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi realisasi tak minimal menjadi realisasi minimal dan memverifikasi kesamaan G(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema realisasi minimal (Kalman): n_min iff rank(C_o) = n dan rank(O_b) = n.</li>
    <li>Semua realisasi minimal untuk G(s) yang sama saling terhubung lewat transformasi similaritas unik.</li>
    <li>Penghapusan mode cō, c̄o, c̄ō tidak mengubah respons input-output nol-awal.</li>
    <li>Peringatan: penghapusan hanya sah jika mode tersebut stabil secara internal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>G(s) = C_co (sI - A_co)^(-1) B_co + D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah reduksi: (1) buang mode tak terkendali (jika stabil); (2) buang mode tak teramati (jika stabil); (3) verifikasi rank C_o dan O_b pada subsistem tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem 3-state diagonal A = diag(-1, -2, -5), B = [1, 1, 0]^T, C = [1, 0, 1] memiliki G(s) = 1/(s+1). Realisasi minimalnya berorde 1: x' = -x + u, y = x. Mode -2 (cō) dan -5 (c̄o) stabil sehingga tidak meledak. Latihan: periksa risiko bila mode c̄o adalah +5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas realisasi minimal MIMO (algoritma Ho-Kalman).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab tuntas teka-teki pembatalan pole-zero Bab 1D &amp; Bab 3E. Sumber: Kalman (1960), IFAC Proc. Vol. 1(1), hlm. 491–502; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 5–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan model ke realisasi minimal tanpa memeriksa stabilitas mode yang dibuang.</p>
  </details>

  <details>
  <summary><h3>E. Peta Integrasi Struktur LTI sebelum Desain Kendali</h3></summary>

  <p><strong>Catatan:</strong> Merangkum keputusan desain dari Bab 1–10 sebagai gerbang sebelum masuk ke sintesis pole placement.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan checklist audit struktural lengkap (A, B, C, D) sebelum menghitung K dan L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerbang 1: kestabilan loop terbuka dan dimensi n.</li>
    <li>Gerbang 2: uji Kalman/PBH controllability (atau stabilizability).</li>
    <li>Gerbang 3: uji Kalman/PBH observability (atau detectability).</li>
    <li>Gerbang 4: angka kondisi numerik dan periode sampling T_s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status kelayakan: layak pole placement penuh iff controllable; layak observer penuh iff observable.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 4 langkah berurutan; bila gagal pada gerbang 2 atau 3, perbaiki arsitektur aktuator/sensor terlebih dahulu sebelum menulis satu baris kode kontroler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada motor DC dengan hanya sensor arus (Bab 9B), gerbang 3 gagal untuk observability penuh, tetapi lulus detectability; artinya hanya kestabilan mode kecepatan alami yang bisa dipertahankan, tidak bisa diatur bebas oleh observer. Latihan: jalankan checklist 4 langkah pada model pendulum terbalik Bab 1C.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan gerbang sintesis untuk sistem LTI; belum mencakup spesifikasi waktu transien.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bagian I (Analisis, Bab 1–10) dan pintu masuk Bagian II (Sintesis, Bab 11–19). Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6–8; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggunakan fungsi place/acker di MATLAB/Python sebelum memeriksa rank controllability dan observability.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Umpan Balik Keadaan Penuh dan Regulator Otonom</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformulasikan hukum kendali u = -Kx untuk regulator otonom, mengaitkan spesifikasi waktu transien (overshoot dan settling time) ke lokasi pole target, serta menyoroti trade-off usaha kontrol.</p>

  <details>
  <summary><h3>A. Struktur Regulator Otonom u = -Kx</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dinamika loop tertutup x' = (A - BK)x untuk mengembalikan sistem dari gangguan x(0) ≠ 0 ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan loop tertutup A_cl = A - BK dan menafsirkan peran setiap entri gain K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum umpan balik negatif proporsional terhadap seluruh state: u(t) = -K x(t).</li>
    <li>Matriks loop tertutup A_cl = A - B K.</li>
    <li>Teorema penempatan kutub: eigenvalue A_cl dapat diletakkan sembarang (pasangan konjugat) iff (A, B) controllable.</li>
    <li>Asumsi sementara: seluruh vektor state x(t) tersedia tanpa noise.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks penguatan umpan balik K ∈ R^(m×n); sistem regulator otonom r(t) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan (A, B) controllable; (2) bentuk A - BK; (3) pilih K agar seluruh Re(λ(A - BK)) &lt; 0 sesuai spesifikasi transien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integrator ganda A = [[0, 1], [0, 0]], B = [[0], [1]], K = [k_1, k_2]. A_cl = [[0, 1], [-k_1, -k_2]] dengan polinomial karakteristik s^2 + k_2 s + k_1. Artinya k_1 bertindak sebagai kekakuan pegas virtual dan k_2 sebagai peredam virtual! Latihan: hitung K untuk k_1 = 9 dan k_2 = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup input referensi r(t) ≠ 0 (dibahas di Bab 14) maupun estimasi state (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari gerbang struktur Bab 10E; menjadi dasar Bab 12 (metode perhitungan K). Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda positif u = +Kx pada rumus A - BK sehingga arah umpan balik justru menjadi tak stabil.</p>
  </details>

  <details>
  <summary><h3>B. Penerjemahan Spesifikasi Waktu ke Lokasi Pole Target</h3></summary>

  <p><strong>Catatan:</strong> Mengubah target %OS, settling time T_s, dan rise time menjadi koordinat bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pasangan pole dominan σ ± jω_d dari spesifikasi desain industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan %OS = 100·exp(-πζ / √(1-ζ^2)).</li>
    <li>Settling time kriteria 2%: T_s ≈ 4 / (ζ ω_n) = 4 / |σ|.</li>
    <li>Frekuensi teredam ω_d = ω_n √(1 - ζ^2).</li>
    <li>Penempatan pole non-dominan minimal 3×–5× lebih jauh ke kiri dibanding |σ|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio redaman ζ ∈ (0, 1), frekuensi alami ω_n (rad/s), σ = -ζ ω_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) dari %OS cari ζ = -ln(%OS/100) / √(π^2 + ln^2(%OS/100)); (2) dari T_s hitung |σ| = 4/T_s; (3) hitung ω_n = |σ|/ζ dan ω_d = ω_n √(1-ζ^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target %OS ≤ 4,32% (ζ = 0,707) dan T_s ≤ 2 s (kriteria 2%). Maka |σ| = 4/2 = 2 rad/s, ω_n = 2/0,707 = 2,828 rad/s, ω_d = 2 rad/s. Pole dominan target: s = -2 ± j2 → s^2 + 4s + 8. Latihan: hitung pole dominan untuk %OS = 16,3% (ζ = 0,5) dan T_s = 1 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus orde-2 bersifat pendekatan; adanya zero dekat sumbu imajiner dapat menaikkan %OS aktual.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada contoh numerik pole placement Bab 12 dan Bab 14. Sumber: Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 5; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menempatkan 1 pole sangat jauh ke kiri menjamin %OS kecil tanpa memeriksa pengaruh pole lainnya atau zero sistem.</p>
  </details>

  <details>
  <summary><h3>C. Trade-Off Kecepatan Respons versus Usaha Kontrol (Actuator Saturation)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan biaya fisik memaksa pole terlalu jauh ke kiri pada bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi puncak sinyal kontrol u_max = ||K x(0)|| terhadap batas fisik aktuator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan magnitudo gain K secara kuadratik/kubik saat |λ_target| diperbesar.</li>
    <li>Risiko saturasi tegangan motor, torsi maksimum, atau laju perubahan katup.</li>
    <li>Dampak pemaksaan pole cepat terhadap amplifikasi noise sensor.</li>
    <li>Strategi praktis: pilih pole terpelan yang masih memenuhi spesifikasi transien.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Usaha kontrol awal u(0) = -K x(0); batas aktuator |u(t)| ≤ u_max.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran: hitung u(0) = -K x(0) untuk gangguan kondisi awal terburuk x_worst. Pastikan |u(0)| ≤ 0,8 u_max agar tersedia margin linier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada integrator ganda (Bab 11A) dengan x(0) = [1, 0]^T dan ζ = 0,707. Jika ω_n = 2 rad/s (s = -1,41 ± j1,41), k_1 = 4 → |u(0)| = 4. Jika dipaksa ω_n = 10 rad/s (5× lebih cepat), k_1 = 100 → |u(0)| = 100 (naik 25×!). Latihan: cek ω_n maksimum jika u_max = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan optimasi bobot Q dan R (domain LQR pada Buku 78).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengingat rekayasa wajib sebelum menerapkan rumus Ackermann Bab 12C. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pole -50 dan -60 secara sembarangan untuk plant mekanik dengan bandwidth alami 2 rad/s sehingga aktuator langsung jenuh.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Mode Tak Terkendali pada Sistem Stabilizable</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perilaku regulator saat rank(C_o) &lt; n tetapi seluruh mode tak terkendali stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa pole tak terkendali tidak berpindah akibat umpan balik K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada dekomposisi Kalman, A_cl memiliki blok A_22 yang identik dengan A_22 loop terbuka.</li>
    <li>Pole tak terkendali tetap diam di posisinya berapa pun gain K yang dipilih.</li>
    <li>Regulator tetap sah selama seluruh pole A_22 memiliki Re(λ) &lt; 0.</li>
    <li>Desain K hanya diterapkan pada subsistem terkendali (A_11, B_1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_cl = [[A_11 - B_1 K_1, A_12 - B_1 K_2], [0, A_22]].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) lakukan dekomposisi Bab 10B; (2) pastikan eig(A_22) di LHP; (3) rancang K_1 untuk (A_11, B_1) dan set K_2 = 0 (atau sesuai kebutuhan kopling).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[-1, 0], [0, -5]], B = [[1], [0]]. Mode -5 tak terkendali namun stabil. Memilih K = [3, 0] memindahkan mode -1 ke -4 tanpa mengganggu -5. Latihan: coba ubah K_2 menjadi 100 dan buktikan eigen tetap {-4, -5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika ada satu saja mode tak terkendali dengan Re(λ) ≥ 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dekomposisi Bab 10B langsung ke sintesis Bab 11A. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memaksa algoritma pole placement memindahkan mode tak terkendali yang justru memicu pembagian nol atau galat numerik.</p>
  </details>

  <details>
  <summary><h3>E. Efek Kondisi Awal dan Redaman Energi dalam Regulator</h3></summary>

  <p><strong>Catatan:</strong> Menilai kinerja regulator melalui kurva penurunan norma ||x(t)|| dan energi sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mensimulasikan respons bebas x(t) = e^((A-BK)t) x(0) secara konseptual dan mengidentifikasi arah pelemahan paling lambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selubung peluruhan ||x(t)|| ≤ M e^(αt) ||x(0)|| dengan α = max Re(λ(A_cl)).</li>
    <li>Peran konstanta non-normalitas M akibat sudut eigenvector (transient growth!).</li>
    <li>Pengaruh pemilihan pole berulang yang terlalu rapat (suku t·e^(λt)).</li>
    <li>Pencegahan transient growth berlebih dengan memisahkan pole secukupnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Absisa spektral α(A_cl) = max_i Re(λ_i(A_cl)) &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: selain memeriksa max Re(λ), periksa juga rasio ||K|| dan κ(V) dari matriks eigenvector A_cl. Jika κ(V) sangat besar, dapat terjadi lonjakan sementara (peaking phenomenon).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menempatkan dua pole tepat di s = -10 (A_cl = [[-10, 1], [0, -10]]) menghasilkan suku t·e^(-10t). Menempatkan sedikit terpisah di {-9, -11} menghilangkan suku sekuler sambil menjaga kecepatan peluruhan serupa. Latihan: hitung nilai puncak t·e^(-10t) dan waktu terjadinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis transient growth berbasis pseudospectra penuh di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum masuk ke algoritma perhitungan K di Bab 12. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa semua pole real negatif menjamin norma ||x(t)|| selalu turun monoton tanpa lonjakan awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pole Placement SISO: Koefisien, Transformasi, dan Ackermann</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah tiga metode klasik perhitungan gain K untuk sistem SISO terkendali penuh: pencocokan koefisien langsung, transformasi CCF, dan rumus tertutup Ackermann.</p>

  <details>
  <summary><h3>A. Metode 1: Pencocokan Koefisien Langsung</h3></summary>

  <p><strong>Catatan:</strong> Menghitung entri K dengan menyamakan det(sI - (A - BK)) terhadap polinomial target α(s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pencocokan koefisien dengan cepat untuk sistem orde 2 dan orde 3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membentuk polinomial karakteristik target α(s) = ∏(s - μ_i).</li>
    <li>Menyusun det(sI - A + BK) sebagai fungsi simbolik k_1, ..., k_n.</li>
    <li>Menyamakan koefisien tiap pangkat s untuk memperoleh sistem persamaan linear dalam K.</li>
    <li>Kelebihan: langsung dalam koordinat fisik tanpa transformasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α(s) = s^n + α_1 s^(n-1) + ... + α_n; K = [k_1, ..., k_n].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ekspansi det(sI - A + BK); (2) samakan koefisien s^(n-1) ... s^0 dengan α(s); (3) selesaikan untuk k_1, ..., k_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[0], [1]], target pole {-4, -5} → α(s) = s^2 + 9s + 20. A - BK = [[0, 1], [-(2+k_1), -(3+k_2)]]. Karakteristiknya s^2 + (3+k_2)s + (2+k_1). Samakan: k_1 = 18, k_2 = 6 → K = [18, 6]. Latihan: hitung K untuk target {-2 ± j2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat cepat untuk n ≤ 3 tetapi rumit secara simbolik untuk n ≥ 4.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari Bab 11A; dibandingkan dengan dua metode berikutnya di Bab 12B–C. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan kesalahan tanda aljabar saat mengekspansi determinan 3×3 simbolik.</p>
  </details>

  <details>
  <summary><h3>B. Metode 2: Transformasi ke Controllable Canonical Form (CCF)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan sifat sederhana CCF untuk memperoleh K pada orde berapa pun secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung K = K_c T^(-1) menggunakan matriks transformasi T = C_o W dari Bab 2C.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung T = C_o W agar sistem berubah menjadi (A_c, B_c).</li>
    <li>Di koordinat CCF, K_c = [α_n - a_n, ..., α_1 - a_1].</li>
    <li>Transformasi balik ke koordinat fisik: K = K_c T^(-1).</li>
    <li>Pembuktian invariansi polinomial karakteristik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K = [α_n - a_n, α_(n-1) - a_(n-1), ..., α_1 - a_1] · (C_o W)^(-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cek det(C_o) ≠ 0; (2) susun W dari Δ(s); (3) hitung T = C_o W; (4) bentuk K_c; (5) hitung K = K_c T^(-1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[0], [1]] sudah CCF sehingga T = I. Untuk target s^2 + 9s + 20: K = [20-2, 9-3] = [18, 6] (sama persis dengan Bab 12A!). Latihan: terapkan metode 2 untuk A = [[1, 2], [0, -1]], B = [[1], [1]] dengan target {-3, -4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang akurat secara numerik bila κ(C_o) besar (lihat peringatan Bab 2E).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung transformasi Bab 2C ke sintesis regulator Bab 11. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan indeks koefisien (α_n - a_n di kolom pertama, α_1 - a_1 di kolom terakhir).</p>
  </details>

  <details>
  <summary><h3>C. Metode 3: Rumus Ackermann</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan ekspresi tertutup satu baris K = [0 ... 0 1] C_o^(-1) α(A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gain K secara akurat menggunakan evaluasi polinomial matriks α(A).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dari Cayley-Hamilton dalam koordinat CCF.</li>
    <li>Evaluasi matriks α(A) = A^n + α_1 A^(n-1) + ... + α_n I.</li>
    <li>Ekstraksi baris terakhir dari invers matriks controllability C_o^(-1).</li>
    <li>Keunikan solusi K untuk sistem SISO terkendali penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K = e_n^T C_o^(-1) α(A) dengan e_n^T = [0, 0, ..., 0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung C_o dan C_o^(-1); (2) hitung α(A) = A^n + α_1 A^(n-1) + ... + α_n I; (3) kalikan baris terakhir C_o^(-1) dengan α(A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[0], [1]], target s^2 + 9s + 20. C_o = [[0, 1], [1, -3]], C_o^(-1) = [[3, 1], [1, 0]], baris terakhir = [1, 0]. A^2 = [[-2, -3], [6, 7]]. α(A) = A^2 + 9A + 20I = [[18, 6], [-12, 0]]. K = [1, 0] α(A) = [18, 6]! Latihan: verifikasi rumus Ackermann untuk A = [[0, 1], [10, 0]], B = [[0], [1]] (pendulum Bab 1C) dengan target {-3, -4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sistem SISO (m = 1); tidak langsung berlaku untuk MIMO.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali melalui dualitas pada desain observer Luenberger Bab 15B. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan α_n dengan matriks identitas I (menambahkan skalar langsung ke matriks).</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan Praktis Tiga Metode dan Algoritma Numerik</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan efisiensi, akurasi numerik, dan jangkauan pemakaian ketiga metode SISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode perhitungan K paling tepat berdasarkan orde sistem n dan ketersediaan perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan koefisien: terbaik untuk perhitungan tangan n = 2–3.</li>
    <li>Transformasi CCF: baik untuk pembuktian teoretis.</li>
    <li>Ackermann: ringkas untuk kode skrip sederhana, namun rentan error untuk n &gt; 8.</li>
    <li>Rekomendasi industri: metode Schur/Kautsky-Nichols-Van Dooren (fungsi place).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas komputasi dasar O(n^3) hingga O(n^4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan: gunakan metode 1 untuk tangan n ≤ 3; Ackermann untuk verifikasi cepat n ≤ 5; fungsi place berbasis Schur untuk n &gt; 5 atau sistem MIMO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model suspensi 4-state atau fleksibel 8-state dengan perbedaan kekakuan 10^4, rumus Ackermann dapat menghasilkan pergeseran pole meleset beberapa persen dibanding metode Schur. Latihan: bandingkan hasil K Ackermann vs pencocokan koefisien pada sistem orde-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan detail algoritma Kautsky-Nichols-Van Dooren.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 12A–C sebelum memperluas ke MIMO di Bab 13. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi acker pada sistem orde tinggi yang ill-conditioned tanpa memverifikasi ulang eig(A - BK).</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi Pasca-Desain Pole Placement</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan protokol wajib pemeriksaan hasil K sebelum simulasi atau implementasi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan 4 pengujian pasca-desain untuk memastikan solusi K valid dan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: hitung ulang eig(A - BK) dan bandingkan selisih terhadap target μ_i.</li>
    <li>Uji 2: evaluasi norma ||K|| dan puncak aktuator u_max.</li>
    <li>Uji 3: uji sensitivitas pole terhadap variasi parameter ±10% pada matriks A.</li>
    <li>Uji 4: periksa respons step dan overshoot aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat spektral e_λ = max_i |λ_i(A - BK) - μ_i|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol: (1) pastikan e_λ &lt; 10^(-6) (numerik); (2) pastikan semua Re(λ) &lt; 0 pada variasi parameter ±10%; (3) pastikan |u(0)| &lt; u_max.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah memperoleh K = [18, 6] (Bab 12A), A_cl = [[0, 1], [-20, -9]]. trace = -9 (jumlah pole = -4 + -5 = -9), det = 20 (hasil kali = (-4)(-5) = 20). Keduanya cocok! Latihan: periksa apakah pole tetap di LHP bila entri A_21 turun 20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji sensitivitas ±10% bersifat pemeriksaan awal, bukan analisis robust H-infinity.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dengan kebiasaan verifikasi insinyur kendali. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memprogram gain K ke mikrokontroler hanya karena script tidak memunculkan error.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pole Placement Pengantar Sistem MIMO</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan perbedaan mendasar antara pole placement SISO (solusi K unik) dan MIMO (derajat kebebasan ekstra pada K), reduksi ke input tunggal efektif, serta konsep eigenstructure assignment.</p>

  <details>
  <summary><h3>A. Ketidakunikan Matriks Gain K pada Sistem MIMO</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa sistem dengan m ≥ 2 input memiliki tak hingga banyak matriks K untuk pole yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah derajat kebebasan (mn - n) pada perancangan matriks K MIMO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah entri K adalah m×n sedangkan jumlah pole target hanya n.</li>
    <li>Kelebihan derajat kebebasan: n(m - 1) parameter bebas.</li>
    <li>Pemanfaatan derajat kebebasan: meminimalkan norma ||K|| atau membentuk eigenvector.</li>
    <li>Bandingkan dengan SISO (m = 1) di mana solusi K selalu unik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K ∈ R^(m×n); derajat kebebasan DoF = n(m - 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dimensi: untuk n = 3 dan m = 2, K memiliki 6 entri untuk mengatur 3 pole → tersisa 3 derajat kebebasan desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[1, 0], [0, 1]] (B = I). Untuk target eigen {-4, -5}, K_1 = [[4, 1], [-2, 2]] menghasilkan A - B K_1 = [[-4, 0], [0, -5]], sedangkan K_2 = [[5, 1], [-2, 1]] menghasilkan A - B K_2 = [[-5, 0], [0, -4]]. Keduanya memberikan pasangan eigenvalue identik {-4, -5}! Latihan: temukan matriks K_3 berbentuk segitiga atas yang juga menghasilkan eigenvalue {-4, -5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tetap pada tingkat pengantar; optimasi norm berbasis LMI berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 12 ke sistem multi-aktuator. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Ackermann SISO secara paksa pada matriks B berukuran n×2.</p>
  </details>

  <details>
  <summary><h3>B. Pendekatan Input Tunggal Efektif (Cyclic Design)</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan desain MIMO ke bentuk SISO dengan mengunci perbandingan input B_eff = B v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih vektor bobot v ∈ R^m dan memeriksa controllability pasangan (A, B v).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih v ∈ R^m sehingga pasangan (A, B v) tetap controllable (bila A cyclic).</li>
    <li>Selesaikan K_eff ∈ R^(1×n) menggunakan metode SISO Bab 12.</li>
    <li>Bentuk gain MIMO penuh: K = v K_eff.</li>
    <li>Kelemahan: tidak memanfaatkan derajat kebebasan ekstra untuk robustness.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>b_eff = B v ∈ R^(n×1); K = v K_eff ∈ R^(m×n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) uji apakah A cyclic (setiap eigenvalue punya MG = 1); (2) pilih v; (3) cek rank C_o(A, B v) = n; (4) hitung K_eff lalu K = v K_eff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[-1, 0], [0, -2]], B = [[1, 0], [0, 1]]. Pilih v = [1, 1]^T → b_eff = [1, 1]^T. C_o(A, b_eff) = [[1, -1], [1, -2]] (det = -1, terkendali!). Target {-3, -4} → K_eff dapat dihitung dengan Ackermann, lalu K = [K_eff; K_eff]. Latihan: hitung K_eff untuk kasus ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Gagal bila A memiliki blok Jordan paralel dengan eigenvalue sama (MG &gt; 1) sehingga (A, B v) tidak pernah terkendali untuk v mana pun.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani metode SISO Bab 12 ke masalah MIMO secara cepat. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih vektor v = [1, 0]^T tanpa memeriksa apakah input kedua justru dibutuhkan untuk mengendalikan mode tertentu.</p>
  </details>

  <details>
  <summary><h3>C. Pengantar Eigenstructure Assignment (Penentuan Eigenvector)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan derajat kebebasan MIMO untuk mengarahkan eigenvector loop tertutup v_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa arah eigenvector menentukan kopling antar variabel keluaran (decoupling).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan (μ_i I - A) v_i = -B w_i dengan w_i = K v_i.</li>
    <li>Setiap eigenvector v_i harus berada di dalam subruang kolom (μ_i I - A)^(-1) B.</li>
    <li>Rekonstruksi K = [w_1, ..., w_n] [v_1, ..., v_n]^(-1).</li>
    <li>Tujuan fisik: meminimalkan interaksi silang antara kanal pitch dan yaw atau x dan y.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>w_i = K v_i ∈ R^m; matriks modal V = [v_1, ..., v_n].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pilih target μ_i; (2) pilih pasangan (v_i, w_i) dari kerangka (μ_i I - A) v_i + B w_i = 0; (3) pastikan V invertible; (4) hitung K = W V^(-1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk A = [[-1, 0], [0, -2]], B = I, jika diinginkan decoupling penuh pada pole {-4, -5}, pilih v_1 = [1, 0]^T dan v_2 = [0, 1]^T. Persamaan memberi w_1 = -[-3, 0]^T = [3, 0]^T dan w_2 = [0, 3]^T, sehingga K = diag(3, 3) → A - BK = diag(-4, -5). Latihan: rancang K agar v_1 = [1, 1]^T.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; kasus eigen kompleks dan proyeksi ortogonal lanjut dibahas di literatur spesialis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas intuisi Bab 4B (modal form) ke sintesis MIMO. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sembarang vektor v_i yang tidak berada dalam subruang yang dapat dicapai oleh (μ_i I - A)^(-1) B.</p>
  </details>

  <details>
  <summary><h3>D. Sensitivitas Eigenvalue dan Bilangan Kondisi Matriks Eigenvector</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemilihan pole MIMO yang baik dapat menurunkan sensitivitas terhadap gangguan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bilangan kondisi κ(V) sebagai ukuran ketahanan (robustness) pole placement.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Bauer-Fike: batas pergeseran eigen |Δλ| ≤ κ(V) · ||ΔA||.</li>
    <li>κ(V) = 1 tercapai bila eigenvector saling ortogonal (matriks normal).</li>
    <li>Algoritma robust pole placement (place) berusaha meminimalkan κ(V).</li>
    <li>Bandingkan sensitivitas pole terhadap variasi massa/gesekan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>κ_2(V) = σ_max(V) / σ_min(V) ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji perbandingan: antara dua matriks K_1 dan K_2 yang memberi pole sama, pilih K dengan κ(V) terkecil dan ||K|| terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ||ΔA|| = 0,1 dan K_1 menghasilkan κ(V) = 20 sedangkan K_2 menghasilkan κ(V) = 2, maka batas pergeseran pole maksimum untuk K_1 adalah ±2,0 (bisa melompat ke RHP!), sementara K_2 hanya ±0,2. Latihan: cek κ(V) untuk kasus decoupling diag(-4, -5) (κ = 1!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis robust μ-synthesis maupun H-infinity.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan audit numerik pasca-desain Bab 12E untuk sistem MIMO. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan dua desain MIMO dari lokasi pole nominal tanpa memeriksa κ(V).</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan Penempatan Pole MIMO dan Pengantar Peran LQR</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan perancangan pole placement manual MIMO tidak lagi praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala ledakan kompleksitas dan memutuskan kapan beralih ke metode optimal LQR (Buku 78).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesulitan memilih secara manual n pole target plus arah eigenvector untuk n ≥ 6.</li>
    <li>Ketidakpastian jaminan margin fasa/penguatan (gain margin) pada pole placement sembarangan.</li>
    <li>Keunggulan konseptual LQR: menukar bobot Q dan R memberi margin stabilitas terjamin.</li>
    <li>Penempatan Buku 75 sebagai fondasi wajib sebelum mempelajari Buku 78.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin fasa &amp; penguatan hanya disebut sebagai kriteria pembeda terhadap LQR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist transisi: bila n &gt; 6 atau m &gt; 3 dan penempatan manual gagal menghasilkan κ(V) &lt; 10 dengan ||K|| wajar, rekomendasikan beralih ke LQR (Buku 78).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kendali sikap satelit 3-sumbu (n = 6, m = 3), memilih 12 derajat kebebasan tambahan secara manual jauh lebih rumit daripada membobot Q dan R pada LQR. Latihan: identifikasi apakah plant 2-DOF Anda cukup dengan pole placement.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus ARE (Algebraic Riccati Equation).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan tegas terhadap Buku 78 sesuai Bab 1F. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pole placement murni untuk sistem multi-input besar yang membutuhkan kompromi energi-akurasi otomatis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Desain Servo dan Tracking Reference Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas regulator otonom (r = 0) menjadi sistem servo yang mengikuti sinyal referensi undak r(t) menggunakan prefilter umpan-maju N dan penambahan aksi integral.</p>

  <details>
  <summary><h3>A. Masalah Galat Keadaan Tunak pada Regulator u = -Kx + r</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa memasukkan r langsung tanpa penskalaan menghasilkan steady-state error.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akhir y(∞) untuk u = -Kx + r dan membuktikan perlunya prefilter N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan loop tertutup: x' = (A - BK)x + Br.</li>
    <li>Penguatan DC tertutup: G_cl(0) = -C(A - BK)^(-1) B + D.</li>
    <li>Bila G_cl(0) ≠ 1, keluaran tunak y(∞) ≠ r.</li>
    <li>Perbedaan regulasi (gangguan ditolak ke nol) dan tracking (keluaran mengikuti referensi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat tunak e_ss = r - y(∞) = (1 - G_cl(0)) r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung A_cl = A - BK; (2) pastikan stabil; (3) hitung G_cl(0) = -C A_cl^(-1) B (jika D = 0); (4) nilai e_ss.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[0], [1]], C = [1, 0], K = [18, 6]. A_cl = [[0, 1], [-20, -9]]. A_cl^(-1) B = [-1/20, 0]^T. G_cl(0) = 1/20 = 0,05! Tanpa prefilter, untuk r = 1, y(∞) hanya mencapai 0,05 (galat 95%!). Latihan: hitung e_ss jika C = [5, 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas referensi step konstan r(t) = r_0.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus G_dc Bab 6B secara langsung pada A_cl Bab 11A. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan r langsung ke penjumlah input dan menganggap gain umpan balik K saja sudah membuat y(∞) = r.</p>
  </details>

  <details>
  <summary><h3>B. Penguatan Umpan-Maju (Prefilter) N = -(C(A - BK)^(-1)B)^(-1)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus skalar/matriks penskala referensi N agar y(∞) = r secara eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung N untuk sistem SISO dan memahami kelemahannya terhadap ketidakpastian parameter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum kontrol: u = -K x + N r.</li>
    <li>Syarat tracking tepat: -C(A - BK)^(-1) B N = I ⇒ N = -(C(A - BK)^(-1) B)^(-1).</li>
    <li>Untuk SISO dengan D = 0, N = 1 / G_cl(0).</li>
    <li>Kelemahan utama: N bergantung pada model (A, B, C) sehingga error parameter menyebabkan e_ss ≠ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skalar prefilter N_r (atau N̄) ∈ R untuk SISO; matriks N ∈ R^(m×p) untuk MIMO persegi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) rancang K untuk A_cl; (2) hitung G_cl(0) = -C A_cl^(-1) B; (3) jika G_cl(0) ≠ 0, tetapkan N = 1 / G_cl(0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan Bab 14A (G_cl(0) = 0,05), diperoleh N = 1 / 0,05 = 20. Dengan u = -18x_1 - 6x_2 + 20r, nilai akhir y(∞) = 1,00 tepat untuk r = 1! Namun jika massa/parameter A_21 meleset +10%, y(∞) akan bergeser dari 1,00. Latihan: hitung pergeseran y(∞) bila A_21 berubah dari -2 ke -4.</p>
  <h4>Batas Cakupan</h4>
  <p>Gagal jika plant memiliki zero di titik asal s = 0 (sehingga G_cl(0) = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Solusi paling sederhana sebelum beralih ke aksi integral Bab 14C. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira prefilter N juga menolak gangguan beban konstan d(t) pada plant (padahal N hanya mengompensasi skala referensi r).</p>
  </details>

  <details>
  <summary><h3>C. Desain Servo dengan Aksi Integral (Integral Action / Augmented System)</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan state integrator z' = r - y untuk menjamin galat tunak nol terhadap variasi parameter maupun gangguan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem diperluas (A_a, B_a) berukuran (n+1)×(n+1) dan merancang gain [K, -K_i].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi state galat terintegrasi: z' = r - C x.</li>
    <li>Matriks diperluas: A_a = [[A, 0], [-C, 0]], B_a = [[B], [0]].</li>
    <li>Hukum kontrol: u = -K x + K_i z (atau -K_a x_a dengan K_a = [K, -K_i]).</li>
    <li>Keunggulan: y(∞) = r tepat meski parameter (A, B) berubah atau ada gangguan beban konstan d.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor state diperluas x_a = [x^T, z]^T ∈ R^(n+1); gain K_a = [K, -K_i].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) susun (A_a, B_a); (2) uji controllability sistem diperluas (syarat tambahan: tidak ada zero transmisi di s = 0); (3) pilih n+1 pole target; (4) hitung K_a dengan metode Bab 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plant orde-1 x' = -2x + u, y = x. A_a = [[-2, 0], [-1, 0]], B_a = [[1], [0]]. C_o,a = [[1, -2], [0, -1]] (det = -1, terkendali!). Target pole {-3, -4} → s^2 + 7s + 12. Dari A_a - B_a K_a = [[-2-k, k_i], [-1, 0]], karakteristik s^2 + (2+k)s + k_i → k = 5, k_i = 12! Latihan: verifikasi y(∞) = r meski ada gangguan konstan d = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjamin galat nol untuk referensi dan gangguan step konstan (bukan ramp).</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip inti servo industri yang kebal terhadap ketidakpastian model Bab 14B. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh tanda minus pada blok -C di matriks A_a atau membalik tanda K_i sehingga integrator justru mendorong sistem ke saturasi.</p>
  </details>

  <details>
  <summary><h3>D. Syarat Keterkendalian Sistem Diperluas untuk Servo Integral</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan penambahan state integrator gagal dikendalikan oleh pole placement.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat matriks blok [[A, B], [-C, 0]] ber-rank n + p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan integrator menambah p mode di titik asal s = 0.</li>
    <li>Menurut uji PBH di λ = 0, sistem diperluas terkendali iff (A, B) controllable dan rank([[A, B], [-C, 0]]) = n + p.</li>
    <li>Secara fisik: plant tidak boleh memiliki zero transmisi di s = 0 (seperti diferensiator murni).</li>
    <li>Pemeriksaan cepat untuk sistem SISO sebelum menghitung K_a.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks uji PBH di titik asal: M_0 = [[A, B], [-C, 0]] ∈ R^((n+p)×(n+m)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan (A, B) controllable; (2) hitung rank(M_0); (3) bila rank &lt; n + p, aksi integral tidak dapat diimplementasikan langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plant dengan diferensiator y = x_2 pada sistem A = [[0, 1], [-2, -3]], B = [[0], [1]], C = [0, 1] (G(s) = s/(s^2+3s+2) punya zero di s = 0!). Baris ke-3 dari M_0 adalah [0, -1, 0], baris ke-1 adalah [0, 1, 0] → bergantung linear (rank 2 &lt; 3)! Sistem tidak dapat dipaksa mengikuti step konstan. Latihan: uji bila C = [1, 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pelacakan referensi step (tipe 1).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari uji PBH Bab 8A pada sistem diperluas Bab 14C. Sumber: Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kontroler integral pada sistem yang secara fisik tidak dapat mempertahankan keluaran DC non-nol.</p>
  </details>

  <details>
  <summary><h3>E. Anti-Windup Pengantar untuk Servo Ber-Integrator</h3></summary>

  <p><strong>Catatan:</strong> Mencegah akumulasi galat integrator berlebih saat aktuator mengalami saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme back-calculation anti-windup secara konseptual dan menuliskan persamaan modifikasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab windup: saat u terpotong pada ±u_max, galat e = r - y tetap besar sehingga z terus membesar.</li>
    <li>Gejala: overshoot sangat tinggi dan pemulihan lambat setelah saturasi berakhir.</li>
    <li>Solusi back-calculation: z' = (r - y) + (1/T_t)(u_sat - u_raw).</li>
    <li>Pemilihan awal konstanta waktu tracking T_t (sekitar 0,2–1× waktu dominan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u_raw = -Kx + K_i z; u_sat = sat(u_raw, ±u_max).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Implementasi diskrit: setiap siklus sampling, hitung u_raw, terapkan saturasi menjadi u_sat, lalu perbarui integrator menggunakan selisih (u_sat - u_raw).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada motor DC bertegangan maksimum 24 V (Bab 1B), jika u_raw meminta 60 V sementara u_sat = 24 V, selisih -36 V segera menarik laju z' turun sehingga integrator tidak membesar liar selama akselerasi. Latihan: sebutkan efek jika T_t dipilih terlalu besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode anti-windup berbasis LMI modern.</p>
  <h4>Keterkaitan</h4>
  <p>Lapisan proteksi praktis wajib untuk servo integral Bab 14C. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 11; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan simulasi linear servo integral tanpa memasukkan blok saturasi aktuator sehingga windup baru terdeteksi di lapangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Observer Luenberger Orde Penuh (Identity Observer)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi observer Luenberger orde penuh untuk mengestimasi seluruh vektor state x̂(t) dari sinyal u(t) dan y(t), dinamika galat estimasi, serta perhitungan gain L melalui dualitas.</p>

  <details>
  <summary><h3>A. Motivasi dan Struktur Persamaan Observer Orde Penuh</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi ketiadaan sensor untuk seluruh state dengan menjalankan model kembar terkoreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan observer Luenberger d(x̂)/dt = A x̂ + B u + L(y - C x̂) dan mengidentifikasi suku inovasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan simulator terbuka d(x̂)/dt = A x̂ + B u (galat awal x(0) - x̂(0) tak pernah terkoreksi bila A lambat/tak stabil).</li>
    <li>Penambahan umpan balik koreksi keluaran L(y - ŷ) dengan ŷ = C x̂.</li>
    <li>Makna fisik y - C x̂ sebagai sinyal inovasi/residu.</li>
    <li>Syarat struktur: matriks (A, B, C) diasumsikan diketahui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi keadaan x̂(t) ∈ R^n; matriks gain observer L ∈ R^(n×p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan lengkap: d(x̂)/dt = (A - L C) x̂ + B u + L y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk model motor DC orde-2 yang disederhanakan (x_1 = θ, x_2 = ω) dengan A = [[0, 1], [0, −2]], B = [0, 1]^T, dan C = [1, 0], pilih gain observer L = [4, 5]^T. Persamaan observer orde penuh menjadi x̂' = (A − LC)x̂ + Bu + Ly dengan matriks dinamika galat eksplisit A − LC = [[−4, 1], [−5, −2]]. Polinomial karakteristiknya det(sI − (A − LC)) = s^2 + 6s + 13 menghasilkan kutub galat λ = −3 ± j2 (terstabilkan dengan waktu penetapan sekitar 1,33 s). Latihan: rancang gain L baru agar kutub galat berada di λ = −5 dan λ = −6, lalu tuliskan matriks (A − LC) secara eksplisit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas observer deterministik Luenberger (bukan filter Kalman stokastik berbasis kovarians).</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari prinsip dualitas Bab 3B dan observability Bab 9B. Sumber: Luenberger (1971), IEEE TAC 16(6), hlm. 596–602; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengestimasi kecepatan dengan turunan numerik langsung Δθ/Δt pada sinyal encoder beresolusi rendah yang bising.</p>
  </details>

  <details>
  <summary><h3>B. Dinamika Galat Estimasi dan Perhitungan Gain L</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan persamaan galat e = x - x̂ sehingga e' = (A - LC) e secara independen dari u(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gain L agar galat estimasi meluruh menuju nol pada laju pole observer target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurangkan persamaan plant dengan persamaan observer → e' = (A - L C) e.</li>
    <li>Input u(t) saling menghapus sepenuhnya dalam dinamika galat!</li>
    <li>Syarat penempatan pole observer sembarang: (A, C) observable.</li>
    <li>Perhitungan L melalui dualitas: (A^T, C^T) → K_d → L = K_d^T (termasuk rumus Ackermann dual).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat estimasi e(t) = x(t) - x̂(t); L = α_obs(A) O_b^(-1) e_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus Ackermann dual (SISO): L = α_obs(A) O_b^(-1) [0, ..., 0, 1]^T dengan α_obs(s) adalah polinomial target observer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], C = [1, 0]. O_b = [[1, 0], [0, 1]] = I. Target pole observer {-8, -10} → α_obs(s) = s^2 + 18s + 80. Dengan A^2 = [[-2, -3], [6, 7]], 18A = [[0, 18], [-36, -54]], dan 80I = [[80, 0], [0, 80]], diperoleh α_obs(A) = A^2 + 18A + 80I = [[78, 15], [-30, 33]]. Mengambil kolom terakhir menghasilkan L = [15, 33]^T. Verifikasi: A - LC = [[-15, 1], [-35, -3]] memiliki trace = -18 (= -8 + -10) dan det = 45 + 35 = 80 (= (-8)(-10)). Latihan: verifikasi hasil L = [15, 33]^T dengan metode pencocokan koefisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi parameter A, B, C tepat sama dengan plant fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari rumus Ackermann Bab 12C melalui dualitas Bab 3B. Sumber: Luenberger (1971), IEEE TAC 16(6), hlm. 596–602; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira input u(t) memengaruhi konvergensi galat estimasi e(t) pada model linear tanpa mismatch.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Pole Observer: Kecepatan versus Sensitivitas Noise</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kompromi mendasar saat meletakkan pole observer relatif terhadap pole regulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rasio kecepatan pole observer (2×–5× lebih cepat dari pole kendali) tanpa memperburuk noise.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan awal klasik: letakkan pole observer 2× sampai 5× lebih cepat dari pole dominan regulator.</li>
    <li>Mengapa terlalu lambat buruk: galat estimasi lambat pulih sehingga transien regulator memburuk.</li>
    <li>Mengapa terlalu cepat buruk: gain L membesar sehingga noise pengukuran y langsung diteruskan ke x̂.</li>
    <li>Kaitannya dengan rasio bandwidth sensor terhadap noise frekuensi tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kecepatan observer ρ = min|Re(λ_obs)| / min|Re(λ_cl)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan penalaan: mulai dengan ρ = 3, periksa respons terhadap noise pengukuran puncak pada simulasi, lalu turunkan ke ρ = 2 jika aktuator bergetar (chattering).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pole regulator dominan adalah -2 ± j2 (|σ| = 2 rad/s), maka pole observer awal yang seimbang berada di kisaran -6 hingga -10 rad/s, bukan -100 rad/s. Latihan: bandingkan norma ||L|| untuk pole {-6, -8} vs {-40, -50} pada plant Bab 15B.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi noise stokastik formal masuk wilayah filter Kalman (di luar cakupan Buku 75).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pendamping langsung dari aturan trade-off regulator Bab 11C. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pole observer 20× lebih cepat demi mengejar konvergensi instan sehingga sinyal kontrol penuh derau frekuensi tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Efek Ketidakpastian Model (Plant-Model Mismatch) pada Observer</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa bias parameter (ΔA, ΔB) memicu galat estimasi tunak tak-nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis suku pengganggu ΔA x + ΔB u dalam persamaan dinamika galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika plant sebenarnya A + ΔA, maka e' = (A - LC) e + ΔA x + ΔB u.</li>
    <li>Observer menjadi sensitif terhadap kesalahan gesekan, inersia, atau offset sensor.</li>
    <li>Peran gain L yang cukup besar untuk menekan efek ΔA x.</li>
    <li>Ide pengantar estimasi gangguan (disturbance observer) secara konseptual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku gangguan model δ_m(t) = ΔA x(t) + ΔB u(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis sensitivitas: jalankan simulasi observer dengan menaikkan/menurunkan parameter A sebesar ±15% sambil menjaga model observer nominal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika redaman mekanik b aktual 20% lebih tinggi dari model observer, kecepatan estimasi ω̂ akan sedikit bias di atas kecepatan aktual selama akselerasi. Latihan: tunjukkan entri matriks mana yang berubah akibat bias konstanta pegas k.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain disturbance observer adaptif penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas ideal Bab 15B dengan realitas implementasi mesin Bab 19. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Luenberger (1971), IEEE TAC 16(6), hlm. 596–602.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kode observer saat terjadi bias estimasi tanpa memvalidasi kecocokan parameter (A, B) plant terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Implementasi Diskrit Observer Luenberger pada Mikrokontroler</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi observer kontinu menjadi algoritma rekursif waktu diskrit (prediction vs current observer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan langkah komputasi observer diskrit x̂[k+1] = A_d x̂[k] + B_d u[k] + L_d(y[k] - C x̂[k]).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian model diskrit ZOH (A_d, B_d) dari Bab 6D.</li>
    <li>Syarat kestabilan galat diskrit: seluruh |λ(A_d - L_d C)| &lt; 1.</li>
    <li>Perbedaan predictor observer (tunda 1 sampel) vs current observer.</li>
    <li>Urutan eksekusi dalam interrupt timer: baca y[k], hitung x̂[k], kirim u[k], prediksi x̂[k+1].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L_d ∈ R^(n×p) untuk sistem diskrit (A_d, C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diskretisasi: (1) diskretkan plant ke (A_d, B_d); (2) petakan pole target s_i ke z_i = e^(s_i T_s); (3) hitung L_d sehingga eig(A_d - L_d C) = {z_i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pole kontinu observer adalah -10 rad/s dan T_s = 0,02 s, maka pole diskrit target adalah z = e^(-0,2) ≈ 0,8187 (di dalam lingkaran satuan!). Latihan: hitung posisi pole diskrit jika T_s = 0,01 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fixed-point scaling detail (milik rumpun Sistem Tertanam).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6D (ZOH) dengan Bab 15B untuk implementasi tertanam. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai gain L kontinu langsung ke persamaan beda diskrit tanpa menghitung ulang dengan (A_d, C).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Observer Luenberger Orde Tereduksi (Reduced-Order Observer)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan observer berorde n - p yang memanfaatkan pengukuran sensor bebas-noise secara langsung sehingga hanya mengestimasi state yang benar-benar tidak terukur.</p>

  <details>
  <summary><h3>A. Motivasi Pengurangan Orde dari n Menjadi n - p</h3></summary>

  <p><strong>Catatan:</strong> Menghindari estimasi ulang variabel yang sudah diukur langsung oleh sensor akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan beban komputasi dan dimensi state antara observer orde penuh dan orde tereduksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika y = C x mengukur p variabel langsung tanpa noise berat, tersisa n - p state tak terukur.</li>
    <li>Orde observer turun menjadi n - p (menghemat memori dan siklus CPU).</li>
    <li>Potensi respons estimasi cepat pada variabel tak terukur.</li>
    <li>Trade-off: lebih rentan terhadap noise sensor karena mengandung turunan implisit y.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde observer tereduksi r = n - p dengan p = rank(C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Partisi vektor keadaan: x = [x_a^T, x_b^T]^T dengan x_a = y ∈ R^p (terukur) dan x_b ∈ R^(n-p) (tidak terukur).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor DC 3-state (θ, ω, i) dengan sensor encoder posisi (θ) dan sensor arus (i). Tersisa hanya 1 state tak terukur (ω) sehingga cukup observer orde-1! Latihan: sebutkan orde observer tereduksi untuk sistem 4-state dengan 2 sensor independen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak cocok jika sinyal sensor y sangat bising tanpa pra-penyaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan langsung dari observer identitas Bab 15A. Sumber: Luenberger (1971), IEEE TAC 16(6), hlm. 596–602; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan observer orde tereduksi untuk menghemat 1 state pada sinyal potensiometer yang sangat berderau sehingga kecepatan estimasi bergetar liar.</p>
  </details>

  <details>
  <summary><h3>B. Partisi Matriks Sistem dan Persamaan Sub-Sistem</h3></summary>

  <p><strong>Catatan:</strong> Memecah (A, B) menjadi blok (A_aa, A_ab, A_ba, A_bb) agar x_b berperan sebagai state virtual yang teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan dinamika x_b dan sinyal pengukuran virtual y_v = y' - A_aa y - B_a u.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan x_a': A_aa x_a + A_ab x_b + B_a u ⇒ A_ab x_b = y' - A_aa y - B_a u.</li>
    <li>Persamaan x_b': A_bb x_b + (A_ba y + B_b u).</li>
    <li>Korespondensi analogi terhadap sistem penuh: A → A_bb, C → A_ab.</li>
    <li>Syarat observabilitas: (A_bb, A_ab) observable iff (A, C) observable.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_bb ∈ R^((n-p)×(n-p)); A_ab ∈ R^(p×(n-p)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah partisi: susun ulang urutan state sehingga y = [I_p, 0] x; baca keempat blok matriks A dan dua blok matriks B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [-2, -3]], B = [[0], [1]], C = [1, 0]. Diperoleh A_aa = 0, A_ab = 1, A_ba = -2, A_bb = -3, B_a = 0, B_b = 1. Perhatikan (A_bb, A_ab) = (-3, 1) pasti observable! Latihan: partisi sistem orde-3 dengan C = [1, 0, 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Bila C tidak berbentuk [I_p, 0], perlu transformasi koordinat awal agar p baris C menjadi [I_p, 0].</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan aljabar menuju penghilangan turunan y' pada Bab 16C. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira matriks A_aa dan B_a ikut diabaikan dalam perhitungan sinyal koreksi.</p>
  </details>

  <details>
  <summary><h3>C. Penghilangan Turunan Keluaran y' dengan Variabel Bantu w</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan variabel bantu w = x̂_b - L_e y agar implementasi bebas dari diferensiasi eksplisit sinyal sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan diferensial variabel w dan merekonstruksi x̂_b = w + L_e y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Subtitusi definisi w = x̂_b - L_e y ke persamaan observer orde tereduksi.</li>
    <li>Suku L_e y' di kedua sisi saling menghapus secara eksak!</li>
    <li>Dinamika galat e_b = x_b - x̂_b memenuhi e_b' = (A_bb - L_e A_ab) e_b.</li>
    <li>Perhitungan gain L_e memakai rumus pole placement orde n - p.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gain observer tereduksi L_e ∈ R^((n-p)×p); variabel bantu w ∈ R^(n-p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan akhir bebas turunan: w' = (A_bb - L_e A_ab) w + (A_bb L_e - L_e A_ab L_e + A_ba - L_e A_aa) y + (B_b - L_e B_a) u; x̂_b = w + L_e y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan Bab 16B (A_bb = -3, A_ab = 1, A_ba = -2, A_aa = 0, B_b = 1, B_a = 0). Ingin pole observer di s = -10: A_bb - L_e A_ab = -3 - L_e = -10 ⇒ L_e = 7. Persamaan akhir: w' = -10w - 72y + u; x̂_2 = w + 7y. Cek: (-3·7 - 7·1·7 - 2) = -21 - 49 - 2 = -72! Latihan: verifikasi galat e_2' = -10 e_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Meskipun bebas turunan eksplisit, suku L_e y tetap menyalurkan noise y secara langsung (proportional feedthrough).</p>
  <h4>Keterkaitan</h4>
  <p>Inti teknis observer orde tereduksi Luenberger (1971). Sumber: Luenberger (1971), IEEE TAC 16(6), hlm. 596–602; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa suku kuadratik -L_e A_ab L_e saat menyubstitusikan x̂_b = w + L_e y ke persamaan w'.</p>
  </details>

  <details>
  <summary><h3>D. Penggabungan Observer Orde Tereduksi dengan State Feedback</h3></summary>

  <p><strong>Catatan:</strong> Menyusun hukum kendali u = -K_a y - K_b x̂_b menggunakan variabel terukur dan estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pole gabungan dari sistem berorde 2n - p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian x_a oleh y langsung dan x_b oleh x̂_b.</li>
    <li>Prinsip pemisahan tetap berlaku: pole gabungan = eig(A - BK) ∪ eig(A_bb - L_e A_ab).</li>
    <li>Bentuk kompensator dinamis orde n - p (lebih hemat dibanding orde n).</li>
    <li>Pemeriksaan awal kondisi awal w(0) = -L_e y(0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor umpan balik terpartisi K = [K_a, K_b].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) rancang K = [K_a, K_b] untuk (A, B); (2) rancang L_e untuk (A_bb, A_ab); (3) susun persamaan u = -K_a y - K_b(w + L_e y) = -(K_a + K_b L_e)y - K_b w.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Bab 16C dengan K = [18, 6], u = -(18 + 6·7)y - 6w = -60y - 6w, dan w' = -10w - 72y + u = -16w - 132y. Kompensator berorde 1 saja! Latihan: hitung fungsi alih kompensator G_c(s) = -U(s)/Y(s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan keperluan filter anti-aliasing sebelum ADC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pendamping Bab 17 (prinsip pemisahan orde penuh). Sumber: Luenberger (1971), IEEE TAC 16(6), hlm. 596–602; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menggabungkan tanda pada K_a + K_b L_e ketika y ikut menggeser input w'.</p>
  </details>

  <details>
  <summary><h3>E. Memilih Antara Observer Orde Penuh dan Orde Tereduksi</h3></summary>

  <p><strong>Catatan:</strong> Memberikan panduan praktis pemilihan arsitektur observer pada sistem mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membenarkan pemilihan observer orde penuh atau tereduksi berdasarkan profil noise dan beban CPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde penuh: memberikan efek penyaringan (low-pass filtering) pada sinyal sensor y yang bising.</li>
    <li>Orde tereduksi: lebih ringan (n - p state) dan tidak meniru pengukuran yang sudah bersih.</li>
    <li>Pada prosesor modern ARM Cortex-M4/M7, selisih CPU orde 2 vs 1 hampir tak terasa.</li>
    <li>Rekomendasi praktis: gunakan orde penuh bila noise pengukuran signifikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan orde kompensator: n (penuh) vs n - p (tereduksi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan: ukur SNR sensor y. Bila SNR tinggi (mis. encoder optik resolusi tinggi) dan memori sangat sempit → orde tereduksi; bila noise sensor terasa → orde penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem kemudi dengan sensor posisi potensiometer analog berderau σ_v = 0,01 rad, tinjau observer orde tereduksi dengan gain koreksi L_e = 7 (estimasi kecepatan z + L_e·y memiliki umpan maju langsung terhadap pengukuran). Derau sensor langsung diteruskan ke estimasi kecepatan sebesar σ_ω̂ ≈ L_e·σ_v = 7 × 0,01 = 0,07 rad/s tanpa penyaringan orde-1 tambahan, dan dengan gain kendali kecepatan k_d = 2 N·m·s/rad memicu riak torsi sesaat ≈ 0,14 N·m. Sebaliknya, observer orde penuh melewatkan derau melalui integrator sehingga menapis komponen frekuensi tinggi di atas frekuensi potong observer. Latihan: jika batas riak torsi maksimum adalah 0,05 N·m dan σ_v = 0,01 rad, tentukan apakah orde tereduksi dengan L_e = 7 memenuhi spesifikasi atau perlu diganti ke observer orde penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan kuantitatif optimal terhadap noise ada pada filter Kalman.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menyiapkan pembahasan menyeluruh prinsip pemisahan di Bab 17. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih observer orde tereduksi hanya karena tampak lebih ringkas tanpa menguji amplifikasi noise sensor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Prinsip Pemisahan dan Kompensator Berbasis Observer</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara matriks mengapa desain K dan L dapat dipisahkan (Separation Principle), menurunkan struktur kompensator keluaran dinamis, serta membahas sensitivitas robustness-nya.</p>

  <details>
  <summary><h3>A. Pembuktian Matriks Prinsip Pemisahan (Separation Principle)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan koordinat [x; e] dengan e = x - x̂ untuk membentuk matriks blok segitiga atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa polinomial karakteristik gabungan berorde 2n sama dengan hasil kali polinomial regulator dan observer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi u = -K x̂ = -K(x - e) ke persamaan plant: x' = (A - BK)x + BK e.</li>
    <li>Persamaan galat tetap independen: e' = (A - LC)e.</li>
    <li>Matriks gabungan: A_gab = [[A - BK, BK], [0, A - LC]].</li>
    <li>Determinan blok segitiga atas: det(sI - A_gab) = det(sI - (A - BK)) · det(sI - (A - LC)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gabungan [x^T, e^T]^T ∈ R^(2n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: karena blok kiri-bawah bernilai nol, nilai eigen sistem gabungan persis merupakan gabungan {λ_reg} ∪ {λ_obs}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika A - BK punya pole {-4, -5} dan A - LC punya pole {-15, -18}, maka sistem tertutup 4-state pasti memiliki pole {-4, -5, -15, -18} tanpa pergeseran sedikit pun (pada model nominal). Latihan: tuliskan matriks A_gab 4×4 secara eksplisit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku eksak pada sistem linear LTI nominal tanpa mismatch atau saturasi aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Teorema sentral kendali ruang keadaan modern. Sumber: Luenberger (1971), IEEE TAC 16(6), hlm. 596–602; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira prinsip pemisahan tetap menjamin stabilitas saat sistem mengalami saturasi aktuator atau ketidakpastian parameter besar.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi Alih Kompensator Berbasis Observer (Output Feedback)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa gabungan regulator + observer sebenarnya adalah kompensator lead-lag dinamis berorde n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan C_c(s) = K(sI - A + BK + LC)^(-1) L dari persamaan ruang keadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi u = -K x̂ ke persamaan observer: x̂' = (A - BK - LC) x̂ + L y.</li>
    <li>Transformasi Laplace untuk menghubungkan Y(s) dengan U(s) = -K X̂(s).</li>
    <li>Kaitan langsung dengan kompensator klasik (bisa berupa lead atau bahkan tak stabil!).</li>
    <li>Pemeriksaan pole internal kompensator eig(A - BK - LC).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_c(s) = K(sI - (A - BK - LC))^(-1) L (dengan umpan balik negatif u = -C_c(s) y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung matriks A_comp = A - BK - LC; (2) evaluasi C_c(s) = K(sI - A_comp)^(-1) L; (3) periksa apakah pole kompensator stabil (strong stabilization).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk motor DC orde-2 (Bab 12A &amp; 15B), K = [18, 6], L = [15, 33]^T. A - BK - LC = [[-15, 1], [-53, -9]]. C_c(s) adalah kompensator orde-2 yang menghubungkan y ke u. Latihan: cek eigen dari A - BK - LC (apakah stabil?).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat strong stabilization Youla-Bongiorno secara teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan sudut pandang ruang keadaan (Buku 75) dengan domain frekuensi klasik. Sumber: Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa stabilitas kompensator sendiri (A - BK - LC bisa tak stabil meski loop tertutup stabil!).</p>
  </details>

  <details>
  <summary><h3>C. Respons Tracking dengan Observer dan Prefilter N</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan referensi N r pada plant dan observer secara konsisten agar galat estimasi tetap nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang sinyal u = -K x̂ + N r dengan benar sehingga prinsip pemisahan tidak terganggu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada u = -K x̂ + N r, observer wajib menerima u yang sama persis (termasuk suku N r!).</li>
    <li>Jika suku N r lupa dimasukkan ke observer, muncul bias galat e' = (A - LC)e + B N r.</li>
    <li>Sinyal galat tetap e' = (A - LC) e saat u diterapkan simetris.</li>
    <li>Keberadaan observer tidak mengubah rumus N = -(C(A - BK)^(-1)B)^(-1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u = -K x̂ + N r; persamaan observer: x̂' = A x̂ + B u + L(y - C x̂).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: pastikan input aktuator yang dikirim ke observer adalah u_aktual (bahkan setelah saturasi, jika terjadi!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika prefilter N = 20 dan r = 1, maka u = -K x̂ + 20. Memasukkan u yang sama ke model observer membuat x̂' = (A - BK - LC)x̂ + L y + 20B sehingga x̂ melacak x tanpa offset. Latihan: hitung galat tunak jika observer keliru menerima u = -K x̂ saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain feedforward untuk referensi sinusoidal atau ramp.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan servo prefilter Bab 14B dengan observer Bab 15A. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan hanya -K x̂ ke blok masukan observer dan melupakan komponen prefilter atau saturasi aktuator.</p>
  </details>

  <details>
  <summary><h3>D. Erosi Margin Stabilitas akibat Observer (Pelajaran Doyle 1978)</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan bahwa gabungan regulator-observer bisa memiliki margin stabilitas jauh lebih kecil daripada regulator murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa margin penguatan dan margin fasa sistem loop terbuka C_c(s) G(s) pasca-gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Regulator full-state feedback biasanya punya margin fasa baik.</li>
    <li>Menambahkan observer memodifikasi fungsi transfer loop terbuka menjadi L(s) = C_c(s) G(s).</li>
    <li>Ketidakpastian gain kecil saja dapat merusak kestabilan bila pole observer salah pilih.</li>
    <li>Pentingnya selalu memeriksa plot Bode/Nyquist loop terbuka pasca-integrasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loop gain L(s) = C_c(s) G(s); margin penguatan GM dan margin fasa PM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi wajib: (1) hitung G(s) dan C_c(s); (2) hitung GM dan PM dari L(s) = C_c(s) G(s); (3) target praktis PM ≥ 45° dan GM ≥ 6 dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dengan pole tak stabil cepat, memindahkan pole observer terlalu dekat dengan pole regulator dapat memangkas PM dari 60° menjadi di bawah 20°. Latihan: jelaskan mengapa simulasi model nominal saja tidak cukup menangkap erosi margin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teknik pemulihan margin penuh LQG/LTR (domain kendali optimal lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Peringatan rekayasa krusial untuk melengkapi pembuktian ideal Bab 17A. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8 &amp; 10; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memverifikasi sistem setelah membuktikan eig(A_gab) = {λ_reg} ∪ {λ_obs} di lingkungan simulasi tanpa noise dan variasi gain.</p>
  </details>

  <details>
  <summary><h3>E. Anti-Windup dan Saturasi pada Arsitektur Regulator-Observer</h3></summary>

  <p><strong>Catatan:</strong> Menjamin observer tetap sinkron dengan plant nyata ketika sinyal kontrol menyentuh batas saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi sambungan umpan balik observer agar menerima u_sat, bukan u_raw.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa observer divergen bila menerima u_raw saat plant hanya menerima u_sat.</li>
    <li>Aturan emas: observer selalu mengambil masukan dari sisi SESUDAH blok saturasi.</li>
    <li>Menggabungkan anti-windup servo (Bab 14E) dengan pengumpanan u_sat ke observer.</li>
    <li>Dampak pemulihan cepat setelah aktuator keluar dari batas saturasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u_sat = sat(u_raw, u_min, u_max); input observer = u_sat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kode kontroler: (1) hitung u_raw = -K x̂ + N r; (2) potong ke u_sat; (3) kirim u_sat ke aktuator fisik DAN ke pembaruan x̂[k+1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lengan robot bermotor torsi maks 10 N·m, saat error awal meminta 25 N·m, memberi 25 N·m ke observer membuat model mengira lengan berakselerasi 2,5× lebih cepat dari kenyataan sehingga x̂ melonjak jauh. Latihan: gambar ulang diagram blok Bab 17C dengan blok saturasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menangani saturasi input sederhana; tidak membahas backlash atau hysteresis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi anti-windup Bab 14E untuk arsitektur observer Bab 17. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 11; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal u sebelum saturasi masuk ke model observer karena menganggap saturasi hanya kejadian sementara.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Keterbatasan Pengukuran, Sensor Minimal, dan Noise</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan teori observability ke persoalan rekayasa praktis: menentukan himpunan sensor minimal, menilai sensitivitas terhadap noise, serta memilih lokasi sensor optimal.</p>

  <details>
  <summary><h3>A. Penentuan Jumlah dan Jenis Sensor Minimal</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan kriteria Kalman/PBH untuk mencari kombinasi sensor paling ekonomis yang tetap membuat sistem observable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi beberapa skenario kombinasi sensor (posisi vs kecepatan vs arus) berdasarkan rank O_b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara matematis, sistem SISO yang controllable sering cukup diamati dengan 1 sensor.</li>
    <li>Mengukur posisi saja biasanya observable (kecepatan muncul dari turunan).</li>
    <li>Mengukur kecepatan saja sering gagal mengamati posisi mutlak (mode λ = 0 tak teramati!).</li>
    <li>Daftar periksa eliminasi sensor berbiaya mahal menggunakan observer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks C_kandidat mewakili himpunan sensor yang diuji; syarat minimal rank(O_b(A, C_kandidat)) = n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftarkan seluruh sensor kandidat; (2) uji kombinasi 1-sensor terlebih dahulu; (3) jika ada mode tak teramati atau tak detectable, naikkan ke 2-sensor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada troli bermassa m tanpa pegas (x_1 = posisi, x_2 = kecepatan), jika hanya dipasang takometer (y = x_2, C = [0, 1]), maka CA = [0, -b/m] → rank O_b = 1 &lt; 2 (posisi tak pernah diketahui dan mode λ = 0 tak stabil/marginal!). Dengan 1 encoder posisi (y = x_1, C = [1, 0]), rank O_b = 2! Latihan: analisis kasus 2-DOF pegas-massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sensor keamanan redundan yang diwajibkan standar fungsional mesin (domain keselamatan mesin).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari Bab 9B &amp; 9C pada arsitektur instrumentasi. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghemat biaya dengan menghapus sensor posisi dan hanya memasang sensor kecepatan untuk tugas pemosisian presisi.</p>
  </details>

  <details>
  <summary><h3>B. Dampak Noise Pengukuran dan Resolusi Kuantisasi ADC</h3></summary>

  <p><strong>Catatan:</strong> Menilai bagaimana ketidaksempurnaan sensor membatasi kecepatan pole observer yang layak dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplifikasi noise statis dari norma gain observer ||L|| dan galat kuantisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat kuantisasi ADC/encoder Δq masuk sebagai sinyal gangguan v(t) pada y.</li>
    <li>Nilai puncak noise yang diteruskan ke laju x̂' sebanding dengan ||L|| · σ_v.</li>
    <li>Trade-off: resolusi sensor rendah memaksa observer lebih lambat agar u tidak bergetar.</li>
    <li>Manfaat menambahkan sensor kecepatan langsung untuk mengurangi ketergantungan pada ||L|| tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi kuantisasi q = FSR / 2^B (ADC B-bit); standar deviasi noise σ_q ≈ q / √12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi cepat: periksa σ_x̂ ≈ ||L|| · σ_q / |λ_obs| atau uji dengan menambahkan noise putih beramplitudo 3σ_q ke sinyal y pada simulasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: encoder 1000 PPR (4000 hitungan/putaran) memiliki resolusi 2π/4000 ≈ 1,57×10^(-3) rad. Jika ||L|| = 36, lonjakan sesaat pada koreksi laju mencapai ~0,056 rad/s^2 per hitungan. Latihan: hitung pengurangan σ_q jika encoder dinaikkan ke 4000 PPR.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis varians minimum stokastik penuh (Kalman filter).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam aspek praktis pemilihan pole observer Bab 15C. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Luenberger (1971), IEEE TAC 16(6), hlm. 596–602.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas observer hanya dari simulasi sensor ideal tanpa menambahkan noise kuantisasi.</p>
  </details>

  <details>
  <summary><h3>C. Penempatan Sensor Optimal Berdasarkan Gramian Observability</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan σ_min(W_o) untuk membandingkan lokasi sensor kandidat pada struktur mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik pasang sensor yang memaksimalkan energi informasi mode paling lemah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari simpul getaran (node) di mana mode shape bernilai nol.</li>
    <li>Evaluasi nilai singular minimum σ_min(W_o) dan determinant det(W_o).</li>
    <li>Perbedaan kriteria lokasi sensor untuk kontrol getaran vs pemantauan posisi DC.</li>
    <li>Integrasi hasil bersama aturan penempatan aktuator Bab 8E.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W_o dari Bab 9D; indeks kualitas J_o = σ_min(W_o).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bangun matriks C_kandidat untuk setiap lokasi sensor; (2) hitung W_o (atau O_b bila ada integrator); (3) pilih lokasi dengan σ_min terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modelkan dua mode lentur balok terjepit-bebas sebagai A = diag(−1, −2) dengan dua kandidat vektor sensor: ujung bebas (C_1 = [1, 0,2]) dan dekat tumpuan (C_2 = [0,05, 0,2]). Dari persamaan Lyapunov A^TW_o + W_oA + C^TC = 0 diperoleh W_o1 = [[0,5; 0,0667], [0,0667; 0,01]] dengan σ_min(W_o1) ≈ 1,09×10^(−3), sedangkan W_o2 = [[0,00125; 0,00333], [0,00333; 0,01]] dengan σ_min(W_o2) ≈ 1,25×10^(−4). Penempatan sensor C_1 menghasilkan σ_min(W_o) 8,74 kali lebih besar daripada C_2 sehingga estimasi mode pertama jauh lebih tahan derau. Latihan: hitung nilai σ_min(W_o) jika sensor dipindah ke posisi tengah dengan C_3 = [0,4, 0,2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kombinatorial sensor untuk jaringan skala sangat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung dari Bab 8E (penempatan aktuator). Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor di dekat pusat rotasi atau simpul getar hanya karena pemasangan mekanisnya lebih mudah.</p>
  </details>

  <details>
  <summary><h3>D. Dampak Tunda Pengukuran (Measurement Delay) dan Bias Sensor</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis gangguan nyata akibat latensi komunikasi sensor dan offset DC yang tidak dikalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala bias x̂ akibat offset sensor dan menuliskan model augmentasi sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Offset DC konstan b_y pada sensor posisi langsung diterjemahkan menjadi kesalahan titik setimbang.</li>
    <li>Tunda waktu τ_d mengurangi margin fasa efektif observer-regulator.</li>
    <li>Strategi mitigasi: kalibrasi titik nol (zeroing) saat startup dan pastikan T_s ≫ τ_d (atau kompensasi model).</li>
    <li>Deteksi dini kerusakan sensor menggunakan ambang residu |y - C x̂|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model sensor nyata: y_m(t) = C x(t - τ_d) + b_y + v(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji residu diagnostik: pada operasi normal, rata-rata waktu |y - C x̂| berada di sekitar 3σ_v. Lonjakan persisten menandakan bias sensor atau kerusakan mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor sudut memiliki offset +2°, regulator servo akan menjaga posisi fisik aktual di -2° dari target tanpa memunculkan alarm pada galat y - r. Latihan: rancang ambang alarm sederhana dari sinyal residu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isolasi kesalahan (FDI) multi-sensor tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori residu Bab 15A ke keandalan operasi lapangan. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan gain observer L untuk 'memperbaiki' offset sensor DC, padahal observer justru akan memercayai sensor yang salah.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan Pengukuran pada Sistem Berbatas Redundansi</h3></summary>

  <p><strong>Catatan:</strong> Menilai risiko keandalan ketika satu-satunya sensor minimal mengalami kegagalan (loss of signal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang respons fail-safe dasar saat residu sensor melonjak tak wajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsekuensi single-point-of-failure pada arsitektur 1-sensor minimal.</li>
    <li>Perbedaan antara sensor minimal teoritis (controlability/observability) dan redundansi keselamatan.</li>
    <li>Mekanisme watchdog: mendeteksi nilai beku (stuck-at) atau out-of-range pada y[k].</li>
    <li>Tindakan aman: beralih ke mode open-loop aman atau pematian terkendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kewajaran sinyal y_min ≤ y[k] ≤ y_max dan batas laju |Δy| ≤ Δy_max.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist watchdog: (1) periksa rentang fisik y; (2) periksa laju perubahan maksimum fisik; (3) periksa residu |y - C x̂| terhadap ambang; (4) aktifkan prosedur fail-safe bila melanggar selama k siklus beruntun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem penggerak motor dengan periode cuplik T_s = 1 ms, tetapkan ambang residu ε = 0,05 rad dan batas konsekutif N = 3 siklus (waktu deteksi 3T_s = 3 ms). Jika pada saat kabel encoder terputus estimasi model internal menunjukkan x̂_1 = 0,5 rad sementara pembacaan sensor jatuh ke y = 0 rad, residu |r[k]| = |y[k] − C x̂[k]| = |0 − 0,5| = 0,5 rad &gt; 0,05 rad (10 kali ambang). Setelah 3 siklus berturut-turut memenuhi |r[k]| &gt; 0,05 rad, pengawas (watchdog) memutus perintah torsi dan mengaktifkan mode fail-safe pada t = 3 ms. Latihan: tulis pseudokode 3 baris untuk menghitung residu r[k], memperbarui pencacah k_fail, dan memicu bendera fail_safe saat k_fail ≥ 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas instrumentasi kendali; bukan perancangan SIL/PL keselamatan fungsional penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup analitis Bab 18 sebelum sintesis studi kasus menyeluruh Bab 19. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 8; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengurangan sensor ke jumlah minimal matematis selalu merupakan pilihan terbaik untuk mesin produksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Studi Kasus Mekanikal dan Daftar Periksa Desain</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alur kerja Buku 75 (pemodelan, uji Kalman/PBH, pole placement, prefilter/integral, observer, dan verifikasi) pada studi kasus terpadu sistem mekanikal.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Pemodelan dan Uji Struktural Pendulum Terbalik di Kereta</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan langkah Bab 1–10 secara utuh pada sistem tak stabil klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan model terlinearisasi, memeriksa controllability/observability, dan memutuskan arsitektur sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>State x = [p, p', θ, θ']^T dan gaya u pada kereta.</li>
    <li>Uji controllability penuh oleh 1 aktuator gaya kereta (rank C_o = 4).</li>
    <li>Perbandingan sensor posisi kereta (observable penuh!) vs sensor sudut saja (posisi p tak teramati!).</li>
    <li>Implikasi fisik terhadap keterbatasan sensor minimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa kereta M, massa bandul m, panjang lengan l, gravitasi g.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) linearisasi di θ = 0 (atas); (2) bentuk A, B, C_p = [1, 0, 0, 0] dan C_θ = [0, 0, 1, 0]; (3) evaluasi rank C_o dan rank O_b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (m = 0,2 kg, M = 1 kg, l = 0,5 m, g = 10 m/s^2, tanpa gesekan): persamaan terlinearisasi di θ = 0 menghasilkan A baris-2 = [0, 0, -2, 0] dan baris-4 = [0, 0, 24, 0] (dengan A_12 = 1 dan A_34 = 1), serta B = [0, 1, 0, -2]^T. Nilai eigen terbuka adalah λ = {0, 0, -4,899, +4,899} rad/s (±√24), dengan rank(C_o) = 4 (terkendali penuh). Uji observabilitas menunjukkan C_p = [1, 0, 0, 0] memberi rank(O_b) = 4 (teramati penuh), sedangkan C_θ = [0, 0, 1, 0] hanya memberi rank(O_b) = 2 (mode λ = 0 posisi kereta tidak teramati). Latihan: verifikasi apakah kombinasi dua sensor [p, θ] meningkatkan σ_min(W_o).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan sudut deviasi kecil |θ| &lt; 15°; swing-up nonlinier masuk wilayah Buku 80.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 1C, Bab 7B, Bab 8A, dan Bab 9B. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6–8; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menstabilkan posisi dan sudut kereta hanya dengan sensor sudut θ lalu heran mengapa kereta menabrak ujung rel.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 1 (Lanjutan): Desain Regulator dan Observer Pendulum Terbalik</h3></summary>

  <p><strong>Catatan:</strong> Melengkapi sintesis Bab 11–17 pada pendulum terbalik dengan satu sensor atau dua sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pole target regulator dan observer yang realistis serta memverifikasi gaya dorong puncak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan 4 pole regulator dominan berdasarkan waktu pulih dan batas gaya motor kereta.</li>
    <li>Perhitungan K menggunakan metode numerik/place.</li>
    <li>Pemilihan 4 pole observer 3× lebih cepat dari pole dominan.</li>
    <li>Pemeriksaan margin stabilitas gabungan L(s) = C_c(s) G(s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gain K ∈ R^(1×4); matriks gain observer L ∈ R^(4×p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan target pole regulator; (2) hitung K dan cek gaya puncak u(0) untuk θ(0) = 5°; (3) rancang L; (4) uji respons tertutup 8-state (4 plant + 4 observer).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kereta bermotor maksimum 20 N, menempatkan pole regulator di kisaran -2 hingga -4 rad/s menjaga gaya awal jauh di bawah batas saturasi dibanding pole -10 rad/s. Latihan: hitung ulang jika panjang pendulum diperpendek setengahnya (dinamika lebih cepat).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada stabilisasi vertikal; bukan lintasan optimal energi (Buku 78).</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 11, Bab 12, Bab 15, dan Bab 17. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7–8; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan saturasi gaya motor kereta pada simulasi awal sehingga di prototipe fisik bandul langsung jatuh.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 2: Kontrol Kecepatan &amp; Posisi Motor DC Berbasis Observer</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan servo tracking (prefilter vs integral) dan perbandingan observer orde penuh vs tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun sistem kendali motor DC lengkap dari pemodelan hingga implementasi diskrit ZOH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model 3-state (θ, ω, i) dari Bab 1B dengan hanya sensor encoder posisi θ.</li>
    <li>Perancangan servo dengan aksi integral untuk menolak gangguan torsi beban konstan.</li>
    <li>Perbandingan observer orde penuh (3-state) vs tereduksi (2-state).</li>
    <li>Diskretisasi ZOH pada T_s = 1 ms atau 2 ms.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plant motor DC (J, b, K_t, K_e, R, L); batas tegangan ±24 V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cek rank C_o = 3 dan O_b = 3; (2) bentuk sistem diperluas orde-4 untuk servo integral; (3) hitung K_a; (4) diskretkan observer dengan T_s = 2 ms.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T_s = 2 ms (500 Hz), jika pole observer tercepat berada di -50 rad/s, nilai pole diskrit z = e^(-0,1) ≈ 0,905 (nyaman di dalam lingkaran satuan dengan ≥ 10× margin sampling). Latihan: uji apa yang terjadi jika T_s diperbesar ke 50 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan efek backlash gear atau gesekan Coulomb nonlinier.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 1B, Bab 6D, Bab 14C, Bab 15E, dan Bab 16. Sumber: Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan tuning pole arus dan pole mekanis dengan rasio terlalu dekat sehingga memicu overshoot arus.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 3: Suspensi Aktif 1/4 Kendaraan (Pengantar)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan penerapan pole placement pada sistem mekanis 2-DOF (4-state) yang beresonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meredam osilasi massa bodi dan roda secara bersamaan menggunakan model 4-state.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>State: defleksi suspensi, kecepatan bodi, defleksi ban, kecepatan roda.</li>
    <li>Pemilihan sensor minimal (akselerometer bodi vs sensor defleksi suspensi).</li>
    <li>Kompromi kecepatan peluruhan getaran terhadap batas gaya aktuator.</li>
    <li>Pemeriksaan angka kondisi κ(C_o) akibat perbedaan kekakuan ban vs suspensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa sprung m_s, unsprung m_u, pegas k_s, peredam c_s, kekakuan ban k_t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) susun A, B, C berukuran 4-state; (2) periksa perbedaan magnitudo eigen (mode bodi ~1–2 Hz vs roda ~10–15 Hz); (3) pilih pole target yang menghormati pemisahan skala waktu alami.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (m_s = 250 kg, m_u = 40 kg, k_s = 16.000 N/m, c_s = 1.000 N·s/m, k_t = 160.000 N/m): vektor state x = [z_s - z_u, z_s', z_u - z_r, z_u']^T dengan input gaya aktif F_a memberi B = [0, 0,004, 0, -0,025]^T dan nilai eigen terbuka sekitar -1,68 ± j7,51 rad/s (mode bodi ≈ 1,2 Hz) serta -12,82 ± j64,45 rad/s (mode roda ≈ 10,3 Hz). Secara aljabar rank(C_o) = 4, namun angka kondisi matriks Kalman mencapai κ(C_o) ≈ 5.89e+06 akibat selisih skala waktu roda terhadap bodi dan besarnya kekakuan ban. Oleh sebab itu, perancangan wajib memakai algoritma Schur (place) atau penskalaan waktu, bukan Ackermann manual! Latihan: evaluasi apakah sensor akselerometer bodi saja dapat mengamati seluruh 4 state.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada model linear 1/4 kendaraan; desain optimal kenyamanan-handling masuk Buku 78 (LQR).</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 2E, Bab 7D, Bab 12D, dan Bab 18C. Sumber: Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11; Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Ackermann orde-4 langsung pada satuan SI campuran tanpa memverifikasi eig(A - BK).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Alur Kerja End-to-End dan Daftar Periksa Validasi</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan SOP 10 langkah yang dapat dipakai ulang pembaca pada proyek kendali ruang keadaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit kelengkapan desain kendali ruang keadaan miliknya sebelum masuk tahap pengujian perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1–3: pemodelan/linearisasi, konversi satuan SI, dan pemeriksaan stabilitas terbuka.</li>
    <li>Langkah 4–6: uji Kalman/PBH, dekomposisi/realisasi minimal, dan penilaian κ(C_o)/κ(O_b).</li>
    <li>Langkah 7–8: penempatan pole regulator (K), servo prefilter/integral, dan anti-windup.</li>
    <li>Langkah 9–10: perancangan observer (L), uji margin GM/PM, uji mismatch/noise, dan diskretisasi ZOH.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa verifikasi 10 gerbang desain (Go/No-Go).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap gerbang memiliki bukti kuantitatif: rank, determinan/SVD, nilai eigen, GM/PM, u_max, dan respons simulasi berderau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek servo tidak boleh dinyatakan 'siap uji fisik' sebelum melewati gerbang 10 (uji simulasi diskrit dengan saturasi, noise 3σ_q, dan variasi parameter ±10%). Latihan: isi 10 gerbang ini untuk tugas proyek motor DC Bab 19C.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar periksa berfokus pada verifikasi teori kendali ruang keadaan, bukan sertifikasi keselamatan mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman seluruh perjalanan Buku 75 (Bab 1–18). Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 6–8; Ogata (2009/2022), Modern Control Engineering (ed. 5), Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati uji margin stabilitas dan uji noise lalu langsung memprogram prototipe fisik.</p>
  </details>

  <details>
  <summary><h3>F. Jembatan Menuju Topik Lanjutan: LQR, Filter Kalman, dan Kendali Nonlinier</h3></summary>

  <p><strong>Catatan:</strong> Memetakan langkah belajar pembaca setelah menuntaskan ruang keadaan linear deterministik Buku 75.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan prasyarat yang telah dikuasai dan memilih buku lanjutan yang tepat di rumpun Teori Sistem Kendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari pole placement (Buku 75) ke optimasi energi-galat LQR/Riccati (Buku 78).</li>
    <li>Dari observer Luenberger deterministik (Buku 75) ke filter Kalman stokastik berbasis kovarians Q/R.</li>
    <li>Dari linearisasi lokal (Buku 75) ke kendali nonlinier global/Lyapunov/sliding mode (Buku 80).</li>
    <li>Peta jalur pembelajaran lanjutan untuk insinyur kontrol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat tuntas: controllability, observability, pole placement, Luenberger observer, separation principle.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan arah lanjutan berdasarkan tantangan plant nyata: (a) banyak input/output sulit dituning → LQR; (b) sinyal penuh noise stokastik → Kalman Filter; (c) daerah kerja sangat lebar &amp; nonlinier → Kendali Nonlinier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah mampu menstabilkan pendulum terbalik secara lokal (Bab 19B), langkah alami berikutnya adalah mempelajari swing-up nonlinier (Buku 80) atau mengoptimalkan konsumsi energi kereta dengan LQR (Buku 78). Latihan: pilih satu proyek pribadi dan tentukan buku lanjutan paling relevan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan jalur belajar tanpa membahas penurunan teknis materi buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 75 yang mengunci konsistensi seri Teori Sistem Kendali. Sumber: Åström &amp; Murray (2021), Feedback Systems (ed. 2), Bab 7–8; Chen (2013/2020), Linear System Theory and Design (ed. 4), Bab 7; Dorf &amp; Bishop (2022), Modern Control Systems (ed. 14), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari LQR atau filter Kalman tanpa benar-benar menguasai arti controllability, observability, dan prinsip pemisahan terlebih dahulu.</p>
  </details>

</details>
